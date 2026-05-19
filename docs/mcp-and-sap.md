# MCP and SAP — how the agents talk to S/4 and Ariba

> Both use cases live or die on the integration. This page maps out the data plane.

## MCP in one paragraph

**MCP (Model Context Protocol)** is an open protocol for letting agents call tools over a stable interface. Instead of every agent having a bespoke SAP SDK wired into it, an **MCP server** exposes named tools (`get_po`, `get_pir`, `confirm_oc`, …) and any compliant agent — Foundry, Copilot Studio, Claude, anything — can call them. It is the agentic equivalent of an OpenAPI gateway.

The master deck shows MCP as one of the **Open Protocols** in the Microsoft ecosystem-for-agentic-AI slide, alongside OpenAPI and A2A.

## Three integration patterns for SAP + Ariba

### Pattern 1 — MCP server (recommended for both use cases)

```
Foundry agent  ──tool call──►  MCP server  ──REST / OData / BAPI──►  SAP S/4 / Ariba
```

- Stable named tools the agents can compose.
- One auth boundary, one rate-limit boundary, one audit point.
- Easiest to evolve — change SAP wiring without touching agents.
- Requires you to **build / host** the MCP server (or use a vendor's).

### Pattern 2 — Copilot Connectors

```
Foundry / Copilot Studio  ──connector──►  Connector runtime  ──►  SAP / Ariba
```

- Pre-built connectors for SAP, Ariba, Workday, Salesforce, etc.
- Lower lift if a connector covers what you need.
- Less flexible than MCP when you need custom verbs.

### Pattern 3 — Direct API call from a tool

```
Foundry agent  ──http tool──►  S/4 OData / Ariba API
```

- Fine for spike / prototype.
- Don't ship to production — no shared auth, no shared audit, every agent reinvents the wheel.

## Recommended tool surface for the two use cases

| Tool name | Endpoint behind it | Used by |
|---|---|---|
| `sap.s4.get_po(po_number)` | OData `POHeader / POItem` | both use cases |
| `sap.s4.get_pir(supplier_id, sku)` | OData `PurchasingInfoRecord` | Contract Match agent |
| `sap.s4.get_invoice_line(invoice_id, line_id)` | OData `InvoiceItem` | Leakage Detector |
| `sap.s4.aggregate_volume(supplier_id, sku, window)` | Fabric materialized view | Leakage Detector |
| `sap.s4.confirm_oc(po_line, oc_line)` | BAPI `BAPI_PO_CHANGE` (scoped) | Routing Agent (OC) |
| `ariba.contracts.get(contract_id)` | Ariba SCC API | Contract Extractor, Match Agent |
| `ariba.contracts.lookup(supplier_id, category)` | Ariba search API | Recommendation Agent |
| `ariba.po.update_status(po_line, status)` | Ariba PO Collaboration API | Routing Agent (OC) |

## Auth model

- **Entra ID** workload identity per Foundry project.
- MCP server trusts that workload identity, exchanges for an SAP/Ariba service-principal token.
- Write-back tools (`confirm_oc`, `update_status`) gated by a separate **scope** — they only carry that scope when the orchestrator decides to write.

## Write-back gating

Both use cases need write-back eventually, but **not on day one**:

| Phase | Write-back | Notes |
|---|---|---|
| Pilot (weeks 1–4) | OFF — propose-only | Build trust, gather override data |
| Soft launch (weeks 5–12) | ON for AUTO_ACCEPT only | Routing Agent owns the decision |
| Full | ON, with severity-based limits | High-severity always goes to human |

## Audit & observability

- Foundry tracing emits one span per agent call → exported to **Application Insights**.
- Application Insights → **Fabric** → Power BI dashboards.
- Every write-back tagged with `trace_id` so the audit team can replay the exact decision chain.
