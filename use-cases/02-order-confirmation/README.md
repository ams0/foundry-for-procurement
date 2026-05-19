# Use case 02 — Automated Order Confirmation Processing

> Use case catalog ref: **UC 08**
> Tool mapping: **Azure AI Foundry** (pro-code, multi-agent, IDP-heavy)
> Maturity: designed pattern — strong fit for any enterprise with high OC volume

## Challenge

A high volume of supplier Order Confirmations (OC) arrive as PDF, EDI and email. Mismatches in price, quantity, delivery date and item description go undetected — or get caught too late to act before goods leave the supplier.

- Manual reading & reconciliation of OCs against POs at scale
- Mismatches in price, quantity, delivery date go undetected
- Late detection = missed window to act before delivery
- Inconsistent formats per supplier / category (PDF, EDI, email)

## Solution — pro-code, on Azure AI Foundry

A small **multi-agent system** on **Foundry Agent Service**, plus **Azure AI Document Intelligence** for IDP:

1. **Extraction Agent** — extracts structured data from inbound OCs (PDF / EDI / email), mapping to the corresponding PO lines. Per-supplier custom layouts in Document Intelligence.
2. **Matching Agent** — detects mismatches across price, quantity, delivery date, and description. Scores each mismatch by business impact. Uses rule-based tolerance bands + ML on historical accept/reject decisions.
3. **Exception Agent** — produces a GenAI **exception summary**: what's wrong, the cash/OTIF impact, and a suggested supplier response.
4. **Routing Agent** — auto-accepts confirmations within tolerance; routes exceptions to the right resolver (buyer / planner / category manager).

Data crosses the boundary via **MCP** servers / Copilot Connectors against **S/4 MM (ME22N / ME23N / OC tables)**, **Ariba PO Collaboration**, and the **supplier email/EDI inbound** channel.

## Benefits

- OC processing **hours saved end-to-end** (manual reading + reconciliation)
- **Mismatch detection rate ↑** — every OC is checked, not just spot-checked
- **% auto-accepted within tolerance** climbs as the ML model learns
- **Late delivery visibility lead time** extends — catch delays before goods leave the dock

## KPIs to track from day one

| KPI | Baseline | Target |
|---|---|---|
| Manual hours per OC | (today) | -70% |
| Mismatch detection rate | manual sampling | 100% of OCs |
| % auto-accepted within tolerance | 0 | 60% → 80% |
| Late delivery lead time (days warning) | (today) | +N days |

## What's in this folder

- [`workshop.md`](workshop.md) — step-by-step interactive build
- [`architecture.md`](architecture.md) — agent topology + data flow
- [`agents/`](agents/) — per-agent Purpose / Guidelines / Skills specs
- [`sample-data/`](sample-data/) — illustrative OC (PDF & EDI text) + PO
