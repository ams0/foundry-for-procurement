# Foundry for Procurement

> A workshop-format repository of **pro-code agentic AI use cases for procurement**, built on **Azure AI Foundry** — Agent Service, Document Intelligence, and MCP-connected SAP / Ariba.

This repository walks procurement, IT and developer teams through:

1. **What Microsoft Foundry is** and where it fits next to Copilot Studio and Agent Builder.
2. **A catalog of ten procurement use cases** mapped to the right Microsoft tool — buy, extend, or build.
3. **Two pro-code use cases** built out end-to-end as interactive workshops, with agent specs you can paste straight into Foundry Agent Service.

The content is generic. Bring your own ERP data (SAP S/4, Oracle, etc.), your own contracts, and your own suppliers — the agents and the architecture are reusable.

---

## What's in this repo

```text
foundry-for-procurement/
├── README.md                                  ← you are here
├── slides/
│   └── foundry-procurement-use-cases.pptx     ← two ready-to-present slides
├── docs/
│   ├── foundry-primer.md                      ← what Foundry is, what it does, when to use it
│   ├── use-cases-catalog.md                   ← all 10 procurement use cases + tool mapping
│   ├── decision-tree.md                       ← Copilot Studio vs Agent Builder vs Foundry
│   └── mcp-and-sap.md                         ← how agents reach SAP / Ariba via MCP
├── use-cases/
│   ├── 01-contract-compliance/                ← pro-code, multi-agent
│   │   ├── README.md
│   │   ├── workshop.md
│   │   ├── architecture.md
│   │   ├── agents/                            ← Purpose / Guidelines / Skills specs
│   │   └── sample-data/                       ← contract, PO, invoice samples
│   └── 02-order-confirmation/                 ← pro-code, multi-agent + IDP
│       ├── README.md
│       ├── workshop.md
│       ├── architecture.md
│       ├── agents/
│       └── sample-data/                       ← OC (PDF & EDI), PO samples
└── scripts/
    └── build_slides.py                        ← regenerates the deck
```

---

## The 10 procurement use cases

A short version — see [`docs/use-cases-catalog.md`](docs/use-cases-catalog.md) for the long form with solution sketches.

| # | Use case | Recommended Microsoft tool |
|---|---|---|
| 01 | Supplier Communications Automation | Copilot Studio + SAP connector |
| 02 | Policy & Compliance Copilot | Agent Builder MVP → Copilot Studio |
| 03 | Spend Classification & Spend Cube | **Foundry** |
| 04 | Sourcing Event Automation | **Foundry** |
| **05** | **Contract Compliance & Leakage Detection** | **Foundry (built out in this repo)** |
| 06 | Invoice Exception Prediction | **Foundry** |
| 07 | Master Data Validation & Auto-Correction | Copilot Studio MVP → Foundry |
| **08** | **Order Confirmation Processing** | **Foundry (built out in this repo)** |
| 09 | NDA Agent | TBD (Purview-augmented) |
| 10 | Test Analyst | Agent Builder MVP → Foundry / Copilot Studio / GitHub |

## Why these two were chosen for the pro-code workshop

Of the six use cases mapped to Foundry, two are the most clearly **pro-code** — they need multi-agent orchestration, Document Intelligence on heterogeneous inputs, and ML matching that Copilot Studio cannot carry on its own.

| # | Use case | Why pro-code, why Foundry |
|---|---|---|
| **01** | **Contract Compliance & Leakage Detection** | Multi-agent: contract metadata extractor + PO/invoice matcher + leakage detector + recommendation agent. Industry benchmarks show >40% audit cost reduction and 1–1.5% leakage recovery on audited spend. |
| **02** | **Automated Order Confirmation Processing** | IDP on heterogeneous OC formats (PDF / EDI / email) + ML tolerance matching + GenAI exception summarizer + buyer routing. Pure multi-modal agentic workflow. |

---

## How to use this repo

1. **Read the primer first.** [`docs/foundry-primer.md`](docs/foundry-primer.md) covers what Foundry is, what it gives you out of the box, what you have to build, and how to choose between Foundry / Copilot Studio / Agent Builder.
2. **Walk the catalog.** [`docs/use-cases-catalog.md`](docs/use-cases-catalog.md) lays out all ten use cases with a short solution sketch each.
3. **Pick a use case to build.** The two under `use-cases/` are workshop-ready. Each has:
   - a **README** with Challenge / Solution / Benefits framing
   - an **architecture** doc showing agent topology and data plane
   - a **workshop** doc with decide-build-validate cycles
   - **agent specs** in Purpose / Guidelines / Skills format — paste straight into Foundry Agent Service
   - **sample data** to dry-run without a live tenant
4. **Bring your own data.** Replace the samples with your contracts, POs, OCs, and supplier identifiers.

---

## Prerequisites for the hands-on

- An **Azure AI Foundry** project in an Azure subscription where you can deploy GPT-class models.
- **Azure AI Document Intelligence** resource (custom extraction models for OC / contract layouts).
- **MCP server** or REST connectors against your ERP (e.g., SAP S/4HANA) and source-to-pay platform (e.g., SAP Ariba), read-only for the workshop.
- Optional: **Microsoft Fabric** for the spend lake; **Azure AI Search** for grounding.

The workshop content also runs **offline as a tabletop exercise** — you do not need a live Foundry tenant to walk the design, only to *deploy* it.

---

## Regenerating the slides

```bash
pip install python-pptx
python3 scripts/build_slides.py
```

Output lands in `slides/foundry-procurement-use-cases.pptx`.

---

## License

MIT. See [`LICENSE`](LICENSE).
