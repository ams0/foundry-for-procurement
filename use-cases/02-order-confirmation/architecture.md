# Architecture — Automated Order Confirmation Processing

## Agent topology

```
   inbound OC channels
   ┌───────────┬─────────────┬──────────────┐
   │ Email     │ EDI 855     │ Ariba portal │
   └─────┬─────┴──────┬──────┴──────┬───────┘
         │            │             │
         ▼            ▼             ▼
        ┌──────────────────────────────────┐
        │      Extraction Agent            │
        │  (Foundry + Document Intel)      │
        └────────────────┬─────────────────┘
                         ▼
        ┌──────────────────────────────────┐
        │      Matching Agent              │
        │  tolerances + ML accept/reject   │
        └────────────────┬─────────────────┘
                         ▼
        ┌──────────────────────────────────┐
        │      Exception Agent             │
        │  GenAI summary + draft response  │
        └────────────────┬─────────────────┘
                         ▼
        ┌──────────────────────────────────┐
        │      Routing Agent               │
        │  auto-accept / Teams card / SAP  │
        └────────────────┬─────────────────┘
                         ▼
                  S/4 + Ariba + Teams
```

## Data plane

| System | Role | Access |
|---|---|---|
| **SAP S/4 (MM)** | POs (ME22N/ME23N), OC tables, ASN | MCP / connector, read + scoped write-back on `confirm_oc` |
| **SAP Ariba PO Collaboration** | supplier-facing portal OCs | connector, read + write |
| **Email inbox** (shared mailbox) | PDF OCs | Graph / shared mailbox connector, read-only |
| **EDI gateway** | EDI 855 messages | direct subscriber |
| **Document Intelligence** | per-supplier custom OC extraction | private endpoint |
| **Microsoft Fabric** | tolerance config, ML training data, KPI dashboard | OneLake |
| **Azure Storage** | original OC documents, audit retention | secure container |

## Why Foundry, not Copilot Studio

| Capability | Copilot Studio | Foundry Agent Service |
|---|:---:|:---:|
| Document Intelligence custom models | ❌ | ✅ |
| EDI parsing inside the agent | ⚠️ via connector only | ✅ |
| ML classifier (accept/reject) in-flow | ❌ | ✅ |
| Per-agent tracing for audit | ⚠️ | ✅ |
| High-throughput batch (1000s OCs / day) | ❌ | ✅ |
| Conversational front-end for buyers | ✅ | ⚠️ |

**Decision: Foundry runs the pipeline; a Teams card / Copilot Studio surface fronts the buyer interactions.**

## Sequence — auto-accept path

```
OC arrives in shared mailbox
  → Extraction → 3 PO lines extracted at confidence 0.94
  → Matching   → all 3 within tolerance (qty Δ 0%, price Δ €0, date Δ +1 day)
  → Exception  → no exception
  → Routing    → AUTO_ACCEPT
               → sap.s4.confirm_oc on each line
               → ariba.po.update_status = CONFIRMED
               → Foundry trace closed, audit log written
```

## Sequence — exception path

```
OC arrives, EDI 855
  → Extraction → 5 lines extracted deterministically
  → Matching   → 1 mismatch: line 3 price € drift > 2%
  → Exception  → "Line 3, €1,840 over PO; supplier proposes 3.95 vs 3.80 contract"
  → Routing    → route to buyer Maria via Teams card
              → write OC to S/4 in HELD state
              → buyer accepts / amends in Teams → write-back fires
```

## Security & governance

- **Identity**: Entra ID per agent; write-back permissions scoped strictly.
- **Auto-accept gating**: first 30 days = always REVIEW (no write-back). Lift gate when ML accuracy validated.
- **PII / supplier data**: stays in tenant; Foundry-hosted models, no third-party model leakage.
- **Audit**: full chain — original OC document → Foundry trace → S/4 write-back — retained 7 years.
