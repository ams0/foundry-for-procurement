# Procurement AI use case catalog

Ten patterns that show up in almost every enterprise procurement function, each mapped to the right Microsoft tool. Use this page to triage: where to **buy** (out-of-box agents), where to **extend** (Copilot Studio / Agent Builder), where to **build** (Foundry).

> Indicative effort levels:
> 🟢 *quick win* — days, low-code
> 🟡 *moderate* — weeks, hybrid low-code + connectors
> 🔴 *pro-code* — weeks to months, multi-agent, Foundry

---

## 01 — Supplier Communications Automation 🟢🟡

**Problem.** Buyers and AP spend hours on repetitive supplier exchanges: payment status, missing goods receipts, dispute follow-up.

**Solution.** A **Copilot Studio** agent fronted in shared mailboxes and the supplier portal. The agent drafts responses grounded in ERP transaction data (invoice status, payment run, GR). Guardrail: only auto-send when data is high-confidence; otherwise queue a draft for the human.

**Tool.** Copilot Studio + ERP connector (SAP, Oracle, etc.).
**KPIs.** Inbox volume, response SLA, dispute resolution time.

---

## 02 — Policy & Compliance Copilot 🟢🟡

**Problem.** Users don't know procurement policy. Audits require evidence hunting.

**Solution.** Start with an **Agent Builder** MVP: a RAG agent over policies, work instructions, and templates. When the question gets transactional ("what should I do for *this* PR?"), graduate to **Copilot Studio** with connectors to PR/PO/invoice screens. The agent answers "what should I do?" and auto-compiles audit evidence packs (approvals, contracts, bids, justifications) for SoX readiness.

**Tool.** Agent Builder MVP → Copilot Studio.
**KPIs.** Policy exceptions, audit findings, time to produce evidence.

---

## 03 — Spend Classification & Spend Cube Automation 🔴

**Problem.** Spend analytics is only as good as classification, and free-text is messy.

**Solution.** A **Foundry** pipeline that auto-classifies suppliers and line items into the category taxonomy using embeddings + a supervised classifier trained on curated labels. Normalizes vendor names (entity resolution). Continuously learns from category-manager corrections. Surfaces tail-spend consolidation opportunities.

**Tool.** Azure AI Foundry + Microsoft Fabric for the spend lake.
**KPIs.** Classification accuracy, tail-spend %, consolidation savings pipeline.

---

## 04 — Sourcing Event Automation 🔴

**Problem.** Sourcing teams are overloaded; many requests, slow throughput.

**Solution.** A **Foundry** multi-agent system that (a) clusters similar requirements to bundle demand, (b) recommends supplier shortlists from past awards / performance / risk, (c) auto-drafts RFx content and evaluation criteria. Human-in-the-loop validation gates every recommendation to keep bias under control.

**Tool.** Azure AI Foundry.
**KPIs.** Sourcing throughput, time-to-RFx, bundling value, award quality.

---

## 05 — Contract Compliance & Leakage Detection 🔴 — *built out in this repo*

**Problem.** Spend leaks off-contract or at the wrong price/terms. Manual spot-checks miss 98%+ of contract value flows.

**Solution.** Four-agent Foundry system: contract extractor (Document Intelligence) + matcher (embeddings + rules) + leakage detector + recommendation agent. Grounded on Ariba / S/4 PIRs / POs / invoices via MCP.

> 👉 Full workshop: [`use-cases/01-contract-compliance/`](../use-cases/01-contract-compliance/)

**Tool.** Azure AI Foundry.
**KPIs.** On-contract %, price compliance %, leakage € recovered, audit cycle time.

---

## 06 — Invoice Exception Prediction & Auto-Resolution 🔴

**Problem.** High volume of blocked invoices due to price / qty / tax / GR mismatch.

**Solution.** A **Foundry** supervised model trained on historical MIRO blocks / Ariba exceptions predicts which invoices will block before posting. A GenAI agent then recommends a resolution path (request GR, propose tolerance, identify the PO line to correct) and auto-triages to the right resolver.

**Tool.** Azure AI Foundry.
**KPIs.** Blocked-invoice %, average unblock time, late-payment %, discount capture.

---

## 07 — Master Data Validation & Auto-Correction 🟡🔴

**Problem.** Incomplete or inconsistent master data (missing UoM, inactive suppliers, misaligned tax codes) makes purchase orders fail or create downstream compliance issues.

**Solution.** Start as a **Copilot Studio** MVP that flags master-data anomalies before order creation. Graduate to **Foundry** for the full scope: rule-based hard constraints + an anomaly-detection model learning from clean vs. flagged history. Auto-corrects low-risk issues (capitalization, trailing spaces, known mappings); routes high-risk to the responsible data steward.

**Tool.** Copilot Studio MVP → Azure AI Foundry (full scope).
**KPIs.** Master-data completeness %, order-failure rate, time-to-correct.

---

## 08 — Automated Order Confirmation Processing 🔴 — *built out in this repo*

**Problem.** High volume of supplier Order Confirmations in PDF / EDI / email. Mismatches in price, quantity, and delivery date go undetected — or get caught too late to act.

**Solution.** Four-agent Foundry system: extraction (Document Intelligence per supplier OC format) + matching (rules + ML on historical decisions) + GenAI exception summary + buyer routing. Auto-accept within tolerance; route exceptions via MCP to S/4 and to the buyer's Teams.

> 👉 Full workshop: [`use-cases/02-order-confirmation/`](../use-cases/02-order-confirmation/)

**Tool.** Azure AI Foundry.
**KPIs.** OC processing hours, mismatch detection rate, % auto-accepted, late-delivery lead time.

---

## 09 — NDA Agent 🟡

**Problem.** NDA review is a bottleneck for new supplier onboarding.

**Solution.** An agent that reviews inbound NDAs against the company's standard clauses, flags risky deviations, suggests redlines, and routes to legal only when needed. The dominant capability here is **data labelling** and clause classification — **Microsoft Purview** can help with sensitive-data scanning. The conversational layer can be Copilot Studio.

**Tool.** TBD — Purview + Copilot Studio is the common pattern; Foundry if you train custom clause classifiers.
**KPIs.** NDA cycle time, legal-team escalations, supplier onboarding lead time.

---

## 10 — Test Analyst (for procurement-system implementations) 🟡🔴

**Problem.** During ERP / source-to-pay implementations, the test team burns weeks writing and maintaining test scripts for integrated business processes (e.g., Ariba PR → S/4 PO → GR → IR).

**Solution.** An agent that ingests structured documents (functional design documents) plus natural language (Teams demo transcripts) and generates **QTest-ready** scripts. It also audits existing scripts for repeated steps, incomplete logic, and integration-check gaps. Start as a **GitHub Copilot / Agent Builder MVP**; graduate to **Copilot Studio** or **Foundry** for orchestration across more sources.

**Tool.** Agent Builder MVP → Copilot Studio / Foundry / GitHub Copilot.
**KPIs.** Script generation hours, defect-leak rate, integration-defect detection.

---

## How to read this catalog

- **Three 🔴 pro-code rows belong in Foundry.** Two are built out here (05, 08); the others (03, 04, 06) follow the same multi-agent pattern.
- **The 🟢🟡 rows are not "lesser" use cases** — they are the right entry point for most teams. Buying out-of-box or extending with low-code wins you 60–70% of the value in a fraction of the time.
- **Master Data (07) and Test Analyst (10) span tiers.** They start small in low-code and grow up into Foundry as scope expands. That's a feature, not a bug.

See [`decision-tree.md`](decision-tree.md) for the formal decision flow.
