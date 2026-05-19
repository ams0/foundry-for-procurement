# Workshop — Contract Compliance & Leakage Detection

> Interactive, hands-on build of a four-agent system on **Azure AI Foundry**.
> Plan ~90 minutes for the full walk-through; 30 minutes if you only do the tabletop design.

---

## How to use this workshop

Each section is a small **decision + build** cycle. You will see:

- 🧭 **Decide** — a design question you must answer before moving on
- 🛠️ **Build** — what to configure in Foundry / Document Intelligence / MCP
- ✅ **Validate** — how to know the step worked

Work alone or as a breakout of 2–3 people. Capture answers in a shared doc.

---

## 0 — Set the scene (10 min)

Skim [`README.md`](README.md) and [`architecture.md`](architecture.md). Make sure everyone in the group agrees on:

- 🧭 *What does "leakage" mean for your organization today?* (off-contract spend? price drift? missed rebates? all three?)
- 🧭 *Who is the human-in-the-loop?* (category manager? compliance? AP?)
- 🧭 *Read-only or write-back?* (workshop = read-only. Production = write-back to Ariba.)

> Park the answers — they become the **system prompt** for the orchestrator.

---

## 1 — Contract Extractor agent (20 min)

The first agent turns PDF contracts into a structured record the rest of the system can reason about.

### 🧭 Decide

1. Which contract template families exist at your organization? (master, framework, SOW, NDA…) Pick **one** to start.
2. What is the **minimum** structured shape you need per contract?
   - supplier id, contract id, validity period
   - SKU / category coverage
   - pricing ladder (tier → unit price)
   - payment terms, incoterms
   - rebate / discount clauses

### 🛠️ Build

1. In **Azure AI Document Intelligence**, create a **custom extraction model**:
   - Upload 5–10 sample contracts of the chosen family
   - Label the fields from your minimum shape
   - Train; aim for confidence > 0.85 on validation
2. In **Foundry Agent Service**, create the **Contract Extractor** agent. Use the spec in [`agents/contract_extractor.md`](agents/contract_extractor.md).
3. Wire the agent to call:
   - `document_intelligence.analyze` — your trained model
   - `ariba.contracts.get` — to enrich with metadata

### ✅ Validate

Drop a sample contract on the agent. Output should be a JSON object matching your shape, with a confidence per field. If a field is below threshold, the agent should **ask for clarification** rather than guess.

---

## 2 — Match agent (20 min)

This agent answers: *"For this PO/invoice line, which contract — if any — should govern it?"*

### 🧭 Decide

1. What is your **strongest match signal**?
   - exact SKU match (deterministic — 100% trust)
   - supplier + category + price band (probabilistic — needs threshold)
   - free-text item description (embeddings — needs a fallback)
2. What is the **no-match policy**? (route to off-contract bucket? page a buyer?)

### 🛠️ Build

1. Pre-compute **embeddings** for the catalog of contract line items (use the embeddings model exposed by your Foundry project).
2. In Foundry, create the **Match** agent. Spec in [`agents/match_agent.md`](agents/match_agent.md).
3. Tool calls:
   - `embeddings.search` — top-k candidate contract lines
   - `rules.evaluate` — deterministic post-filter (supplier id, plant, validity date)
   - `sap.s4.get_pir` — pull the purchasing info record for cross-check
4. Return a tuple: `(contract_id, line_id, confidence, match_type)`.

### ✅ Validate

Throw 20 historical PO lines at it where you *know* the right contract. Compute precision / recall. Target P > 0.90 at R > 0.80 to start; iterate the rules layer.

---

## 3 — Leakage Detector agent (15 min)

Given a matched line, decide: *is this leakage, and what kind?*

### 🧭 Decide

1. Which leakage categories do you care about right now?
   - off-contract: matched no contract but should have
   - price drift: matched, but unit price > contracted price
   - tier miss: volume should have triggered a lower tier
   - missing rebate / discount
   - non-standard term in PO header
2. What is the **materiality threshold**? (don't flag below €X — capture the noise floor.)

### 🛠️ Build

1. Encode each leakage rule as a small function the agent can call.
2. Spec in [`agents/leakage_detector.md`](agents/leakage_detector.md).
3. Output schema:

   ```json
   {
     "po_line_id": "…",
     "leakage_type": "PRICE_DRIFT",
     "severity": "HIGH",
     "amount_eur": 12450.0,
     "evidence": ["contract X line 14 unit price 3.20", "po unit price 3.85"]
   }
   ```

### ✅ Validate

Run on a month of historical POs. Reconcile total flagged leakage against any known audit findings — they should agree directionally.

---

## 4 — Recommendation agent (10 min)

The leakage detector tells you *what's wrong*. The recommendation agent tells you *what to do*.

### 🧭 Decide

1. Who acts on the recommendation? (category manager queue? auto-PR-correction?)
2. Should the recommendation include a **draft email to the supplier**? A **draft credit note**? Both?

### 🛠️ Build

1. Spec in [`agents/recommendation_agent.md`](agents/recommendation_agent.md).
2. Tool calls:
   - LLM (no retrieval needed if leakage object is rich enough)
   - `ariba.contracts.lookup` — pull the suggested alternative contract
   - `outlook.draft_email` — optional, for supplier communication

### ✅ Validate

For each leakage object from step 3, the recommendation should:
- name a specific contract / line as the fix (or admit "no covering contract — needs new sourcing event"),
- include a **quantified financial impact**,
- be readable in under 30 seconds by a category manager.

---

## 5 — Orchestration (10 min)

The four agents need a conductor. In Foundry Agent Service you have two choices:

| Pattern | When to use |
|---|---|
| **Sequential agent chain** | High-confidence linear flow: extract → match → detect → recommend. Easier to debug. |
| **Orchestrator agent** | Heterogeneous inputs (sometimes you start with an invoice, sometimes a PO). More flexible, harder to test. |

### 🧭 Decide

Pick **one** to start. The default recommendation is **sequential** for the first iteration — the failure modes are easier to attribute.

### 🛠️ Build

1. In Foundry, create an **Orchestrator** agent whose only job is to call the four above in order.
2. Add a **memory** layer so cross-line aggregation works (e.g., "total leakage on supplier S last quarter").
3. Front it with a **Copilot Studio** chat surface so category managers can ask: *"show me all leakage on supplier S over €10k this month"*.

### ✅ Validate

End-to-end on a 100-line sample. Time-to-recommendation should be under **30 seconds per line**. Total leakage flagged should match the manual audit baseline within ±10%.

---

## 6 — Go beyond the workshop

- **Write-back**: gate carefully — start by writing recommendations to a queue, not directly to Ariba.
- **Continuous learning**: capture every category-manager override as a labeled example; feed back into the match agent's rules.
- **Coverage expansion**: once one contract family works, add the next. Aim for >80% of contract value covered in 6 months.
- **Evaluations**: build a Foundry Evaluation set — golden leakage cases — and run nightly to detect regressions.

---

## Deliverables out of the workshop

- [ ] A trained Document Intelligence model for one contract family
- [ ] Four Foundry agents configured (extractor, match, detector, recommendation)
- [ ] One orchestrator agent
- [ ] A Copilot Studio chat surface in front of the orchestrator
- [ ] An evaluation set of ≥20 golden cases
- [ ] A draft KPI dashboard (Power BI on Fabric) tracking leakage € and on-contract %
