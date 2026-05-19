# Foundry primer for procurement teams

> Short read for category managers, buyers, and procurement-IT who will sit next to engineers building the use cases in this repo.

## What is Azure AI Foundry?

**Foundry** is Microsoft's unified developer platform for building, evaluating, and operating AI agents and applications. It is the **pro-code** end of the spectrum the workshop laid out:

| Spectrum end | Surface | Who builds |
|---|---|---|
| Out of the box | Microsoft 365 Copilot + Agent Builder | Users |
| Composable, low-code | Copilot Studio + Microsoft 365 Copilot | Makers |
| **Composable, pro-code** | **Azure AI Foundry** | **Developers** |

In Microsoft's blueprint for an agentic enterprise — Personal Productivity, Business Productivity, Extensibility, Customizability — Foundry sits in the **Extensibility** column. The two use cases in this repo sit there.

## What Foundry gives you

| Capability | What it means in plain language |
|---|---|
| **Agent Service** | A managed runtime for agents (LLM + instructions + tools). You bring the prompt and the tool definitions; Foundry handles orchestration, memory, and tracing. |
| **Model catalog** | Azure OpenAI models + frontier open-weight models. Same SDK, swap with a flag. |
| **Document Intelligence** | Trainable models that pull structured data out of PDFs / forms / contracts. The non-negotiable for both use cases. |
| **AI Search** | The grounding layer. RAG over contracts, policies, master data. |
| **Evaluations** | A test harness for agents — golden sets, regression tracking. Critical for compliance use cases. |
| **Tracing & observability** | Every agent call logged, replayable, exportable to Fabric. Audit-grade. |
| **Responsible AI** | Content safety filters, prompt-shield, groundedness checks built in. |

## When you reach for Foundry vs. Copilot Studio

Use Microsoft's Cloud Adoption Framework AI-agent decision tree (also summarized in [`decision-tree.md`](decision-tree.md)). The short version:

| Question | Yes → tool |
|---|---|
| Static knowledge retrieval only? | RAG app on Foundry (no agent needed) |
| SaaS agents (M365, GitHub, Security…) meet the need? | Use those, don't build |
| Conversational with light flow, single team owns it? | **Copilot Studio** |
| Multi-modal, multi-agent, custom ML, high-throughput? | **Foundry Agent Service** |

The two use cases in this repo answer **yes** to the last row.

## What Foundry does *not* give you for free

- A conversational front-end for buyers — put **Copilot Studio** or a Teams card in front.
- Connectors to SAP and Ariba — wire those via **MCP servers** or Copilot Connectors (see [`mcp-and-sap.md`](mcp-and-sap.md)).
- Domain models trained on your contracts — **you** must train Document Intelligence on labeled samples.
- A KPI dashboard — build it in **Fabric / Power BI** on top of Foundry's tracing exports.

## Anchor numbers (Microsoft Work Trend Index, 2025)

- **82%** of leaders say 2025 is a pivotal year to rethink strategy and operations.
- **80%** expect agents to be integrated into their AI strategy within 12–18 months.
- Many enterprises are planning **hundreds of agents** over the next 12–24 months.

The two use cases in this repo are the kind that consume that agent budget meaningfully.
