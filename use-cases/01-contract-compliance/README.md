# Use case 01 — Contract Compliance & Leakage Detection

> Use case catalog ref: **UC 05**
> Tool mapping: **Azure AI Foundry** (pro-code, multi-agent)
> Maturity: industry-proven (multiple delivered customer references in CPG and energy)

## Challenge

Enterprises manage thousands of supplier contracts across regions and business units. Spend happens off-contract, at non-contracted prices, or under non-standard terms — and the leakage is invisible until audit.

- Spend leaks off-contract or at the wrong price / terms
- Price variance vs. contracted pricing ladders goes undetected
- Non-standard terms hide inside free-text POs and invoices
- Manual spot-checks miss 98%+ of contract value flows

## Solution — pro-code, on Azure AI Foundry

A small **multi-agent system** running on **Foundry Agent Service**, fronted optionally by a Copilot Studio chat surface for category managers. The agents:

1. **Contract Extractor** — pulls SKUs, pricing ladders, incoterms, payment terms, volume tiers from PDF contracts using **Azure AI Document Intelligence** (custom layout model).
2. **Match Agent** — joins each PO/invoice line to the right contract using **embeddings + business rules**.
3. **Leakage Detector** — flags off-contract spend, price drift, non-standard term usage, missing rebates / discounts.
4. **Recommendation Agent** — proposes a fix: *"switch to contract X"*, *"apply price condition Y"*, *"raise rebate claim Z"*.

Data is grounded on **Ariba Contracts**, **S/4 purchasing info records (PIRs)**, **POs**, and **invoices**, exposed to the agents via **MCP** servers / Copilot Connectors.

## Benefits

- **>40% audit cost reduction** (industry benchmark on delivered programs)
- **Automated audit on 100% of contracts** instead of manual spot checks
- **Leakage identification of 1–1.5% of total spend audited**
- **Increased compliance** and stronger on-contract %

## KPIs to track from day one

| KPI | Baseline | Target |
|---|---|---|
| On-contract spend % | (today) | +X pp in 6 months |
| Price compliance % | (today) | +Y pp |
| Leakage € recovered | 0 | 1–1.5% of audited spend |
| Audit cycle time | (today) | -40% |

## What's in this folder

- [`workshop.md`](workshop.md) — step-by-step interactive build
- [`architecture.md`](architecture.md) — agent topology + data flow
- [`agents/`](agents/) — per-agent Purpose / Guidelines / Skills specs
- [`sample-data/`](sample-data/) — illustrative contract, PO, invoice
