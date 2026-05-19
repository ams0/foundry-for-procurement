# Architecture — Contract Compliance & Leakage Detection

## Agent topology

```
                           ┌─────────────────────────────┐
                           │   Copilot Studio chat UI    │  (optional)
                           │   "Show leakage on S last Q"│
                           └──────────────┬──────────────┘
                                          │
                                          ▼
                         ┌────────────────────────────────┐
                         │      Orchestrator agent        │
                         │     (Foundry Agent Service)    │
                         └────────┬───────────────────────┘
                                  │
        ┌─────────────────────────┼───────────────────────────────┐
        ▼                         ▼                               ▼
┌─────────────────┐    ┌─────────────────────┐    ┌──────────────────────┐
│  Contract       │    │  Match agent        │    │  Leakage Detector    │
│  Extractor      │───►│  embeddings+rules   │───►│  rule fns + LLM      │
│  (Doc Intel)    │    │  top-k → filter     │    │  per-line severity   │
└─────────────────┘    └─────────────────────┘    └──────────┬───────────┘
                                                             │
                                                             ▼
                                                  ┌──────────────────────┐
                                                  │  Recommendation      │
                                                  │  agent (LLM)         │
                                                  │  + draft comms       │
                                                  └──────────────────────┘
```

## Data plane

| System | Role | Access |
|---|---|---|
| **Ariba Contracts** | source of truth for contract metadata | MCP server / Copilot connector, read-only |
| **SAP S/4 (MM)** | PIRs, POs, GR, invoices | MCP server / Copilot connector, read-only |
| **Microsoft Fabric** | spend lake, historical leakage, golden cases | OneLake direct |
| **Azure AI Search** | grounding index over contract PDFs + extracted JSON | secure index, RBAC |
| **Document Intelligence** | custom extraction model per contract family | private endpoint |

## Why Foundry, not Copilot Studio

| Capability | Copilot Studio | Foundry Agent Service |
|---|:---:|:---:|
| Conversational front-end | ✅ first-class | ⚠️ via integration |
| Multi-agent orchestration | ⚠️ basic | ✅ first-class |
| Custom Document Intelligence model | ❌ | ✅ |
| Embeddings + rules + LLM in one workflow | ❌ | ✅ |
| Per-tool latency & cost control | ⚠️ limited | ✅ |
| Eval harness (golden sets, regressions) | ❌ | ✅ |

**Decision: Foundry for the agents; Copilot Studio is a thin UX in front, not the runtime.**

## Security & governance

- **Identity**: Entra ID, agents run as a system identity scoped per environment.
- **Data**: contracts and invoices stay in tenant; no data exfil to base model providers (Foundry-hosted models).
- **Audit**: every agent call logged via Foundry tracing → Fabric → Purview.
- **Compliance**: aligned to SoX evidence collection (the Policy & Compliance Copilot use case 02 in the deck consumes the same audit log).

## Sequence — happy path

```
buyer asks: "is PO 4500000123 line 10 on-contract?"
  → Orchestrator
  → Match agent → contract C-2025-088 line 14, conf 0.93
  → Leakage Detector → PRICE_DRIFT, €12,450, HIGH
  → Recommendation → "issue credit note request; switch future POs to C-2025-088 tier 2"
  → Orchestrator → returns structured response + Copilot Studio renders card
```

## Sequence — no-match path

```
invoice line, no contract candidate above threshold
  → Match agent → returns NO_MATCH
  → Leakage Detector → OFF_CONTRACT, severity = supplier-spend-band
  → Recommendation → "initiate sourcing event for this category — supplier has €X uncovered annual spend"
```
