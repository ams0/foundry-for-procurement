# Decision tree — Copilot Studio vs Agent Builder vs Foundry

> A short companion to the master deck's *AI Agent decision tree* slide (Microsoft Cloud Adoption Framework).
> Use it to defend tool choice for any new procurement use case.

```
                  ┌────────────────────────────────────────┐
                  │  Is the task structured & predictable, │
                  │  no LLM needed?                        │
                  └──────────────┬─────────────────────────┘
                                 │
                          yes ───┴─── no
                          │           │
                          ▼           ▼
              ┌──────────────┐   ┌──────────────────────────────┐
              │ Use code +   │   │ Is it static knowledge       │
              │ Fabric / ML  │   │ retrieval only?              │
              │ (no agent)   │   └────────────┬─────────────────┘
              └──────────────┘                │
                                       yes ───┴─── no
                                       │           │
                                       ▼           ▼
                            ┌──────────────┐   ┌──────────────────────────────┐
                            │ RAG app on   │   │ Does a SaaS / out-of-box     │
                            │ Foundry      │   │ agent already meet the need? │
                            └──────────────┘   └────────────┬─────────────────┘
                                                            │
                                                   yes ─────┴───── no
                                                   │               │
                                                   ▼               ▼
                                       ┌──────────────────┐  ┌────────────────────────────┐
                                       │ Use M365 Copilot │  │ Conversational, single team │
                                       │ / GitHub Copilot │  │ owns it, modest data       │
                                       │ / etc.           │  │ integration?               │
                                       └──────────────────┘  └────────┬───────────────────┘
                                                                      │
                                                              yes ────┴──── no
                                                              │            │
                                                              ▼            ▼
                                                   ┌──────────────┐   ┌──────────────────────┐
                                                   │ Agent Builder│   │ Multi-agent,         │
                                                   │ or Copilot   │   │ multi-modal,         │
                                                   │ Studio       │   │ custom ML,           │
                                                   └──────────────┘   │ high throughput?     │
                                                                      └──────┬───────────────┘
                                                                             │
                                                                             ▼
                                                                  ┌──────────────────────┐
                                                                  │  Azure AI Foundry    │
                                                                  │  Agent Service       │
                                                                  └──────────────────────┘
```

## Where the 10 deck use cases land

| # | Use case | Choice | Why |
|---|---|---|---|
| 01 | Supplier Communications Automation | Copilot Studio + SAP connector | Conversational, modest integration |
| 02 | Policy & Compliance Copilot | Agent Builder MVP → Copilot Studio | RAG + step-by-step, can start no-code |
| 03 | Spend Classification & Spend Cube | **Foundry** | Custom ML, embeddings, throughput |
| 04 | Sourcing Event Automation | **Foundry** | Clustering + supplier recommendation ML |
| **05** | **Contract Compliance & Leakage Detection** | **Foundry (this repo)** | Multi-agent + Doc Intelligence + ML |
| 06 | Invoice Exception Prediction | **Foundry** | Supervised ML on historical exceptions |
| 07 | Master Data Validation | Copilot Studio MVP → Foundry | Hybrid rules + ML, scales out of low-code |
| **08** | **Order Confirmation Processing** | **Foundry (this repo)** | IDP + ML + multi-agent |
| 09 | NDA Agent | TBD (Purview-augmented) | Data labelling component dominates |
| 10 | Test Analyst | Agent Builder MVP → Foundry / Copilot Studio / GitHub | Starts as RAG, grows into multi-agent |

The two **bolded** rows are the strongest pro-code candidates, hence this repo.
