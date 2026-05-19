# Workshop — Automated Order Confirmation Processing

> Interactive, hands-on build of a four-agent OC processing system on **Azure AI Foundry**.
> Plan ~90 minutes for the full walk-through; 30 minutes if you only do the tabletop design.

---

## How to use this workshop

Each section is a **decide + build + validate** cycle:

- 🧭 **Decide** — design question to answer first
- 🛠️ **Build** — what to configure in Foundry / Document Intelligence / MCP
- ✅ **Validate** — how to know it works

---

## 0 — Set the scene (10 min)

Skim [`README.md`](README.md) and [`architecture.md`](architecture.md). Align on:

- 🧭 *Which inbound channels do your suppliers actually use?* Rank: PDF / EDI / email / portal. Pick the top 2 to start.
- 🧭 *What is "in tolerance"?* Quantity ±X%, price ±€Y, delivery date ±N days. These are the **knobs** the rest of the workshop tunes.
- 🧭 *Who resolves an exception?* (buyer? category? planner? AP?) — one decision-maker per exception type.

> Park the tolerance band — it's the most important business decision in this build.

---

## 1 — Extraction agent (25 min)

OCs arrive in heterogeneous formats. The extraction agent normalizes them into a strict shape.

### 🧭 Decide

1. Which **two** supplier OC formats are highest volume? Build for those first.
2. Will EDI come through a real EDI gateway, or as raw text in an email body? (Affects which tool you call.)
3. What is your **minimum required** shape per OC line?
   - PO ref, line ref, SKU, qty, unit price, currency, promised delivery date

### 🛠️ Build

1. In **Azure AI Document Intelligence**, create one custom extraction model **per supplier OC family** (start with two).
   - Upload 5–10 sample OCs per family
   - Label PO ref, line table, qty, price, dates
   - Train; aim for confidence > 0.85
2. For EDI 855 (Purchase Order Acknowledgement), use a small **deterministic parser** — don't burn LLM tokens on something that's already structured.
3. In **Foundry Agent Service**, create the **Extraction Agent**. Spec in [`agents/extraction_agent.md`](agents/extraction_agent.md).
4. Wire tool calls:
   - `document_intelligence.analyze(uri, model_id_for_supplier)`
   - `edi.parse(payload)` for 855 messages
   - `email.extract_attachments(message_id)` for inbox-driven flows

### ✅ Validate

Drop 5 OCs of each format on the agent. The structured output must:
- match every PO line referenced in the OC,
- include a per-field confidence,
- flag — not invent — anything missing.

---

## 2 — Matching agent (20 min)

This agent compares each OC line against the corresponding PO line and produces typed mismatches.

### 🧭 Decide

1. What is the **tolerance ladder** per dimension?
   - quantity: e.g., ≤ 5% under-confirm = OK, > 5% = mismatch
   - unit price: ≤ €0.01 = OK; ≤ 2% = soft mismatch; > 2% = hard mismatch
   - delivery date: ≤ 3 business days late = OK; > 3 = mismatch
2. Is the tolerance **per supplier** (some are stricter), **per category**, or **global**? Start global; refine later.

### 🛠️ Build

1. Encode tolerances as a config the agent calls — **not** as prompt instructions. Tolerances change; the prompt should not.
2. Spec the agent in [`agents/matching_agent.md`](agents/matching_agent.md).
3. Tool calls:
   - `sap.s4.get_po(po_number)` — canonical PO
   - `tolerance.evaluate(po_line, oc_line, config)` — typed mismatch output
   - `ml.classify(historical_features)` — predict accept/reject from historical decisions
4. Output: one or more typed mismatches per line, plus an overall `proposed_action` of `AUTO_ACCEPT` / `REVIEW` / `REJECT`.

### ✅ Validate

Run 50 historical OCs (with known buyer decisions). The agent's `proposed_action` should match the historical decision at least **80% of the time**. Failed cases become training data.

---

## 3 — Exception agent (15 min)

Wraps the mismatches in a one-screen summary a buyer can act on.

### 🧭 Decide

1. What does the buyer want to see first — the **financial impact**, the **OTIF impact**, or the **suggested action**?
2. Should the summary include a **draft message to the supplier**? Default: yes, in English; localized later.

### 🛠️ Build

1. Spec in [`agents/exception_agent.md`](agents/exception_agent.md).
2. The agent must:
   - rank mismatches by business impact,
   - quantify cash impact in EUR,
   - quantify OTIF impact in days,
   - draft a short supplier message,
   - link back to the original PO line in S/4 and the original OC document in storage.
3. Keep the card under 80 words.

### ✅ Validate

Buyers should be able to make a decision **without opening any other system** for the top 80% of common mismatch types.

---

## 4 — Routing agent (10 min)

Decides who deals with what.

### 🧭 Decide

1. Routing table — *which mismatch type goes to which role?*
   - price mismatch → buyer
   - date mismatch → planner
   - quantity mismatch → buyer (with cc planner if > 10%)
   - description mismatch → category manager
2. Auto-accept cutoff: at what confidence and tolerance does the system commit without human review? (Suggested start: tolerance bands AND ml-classifier confidence > 0.9 AND no high-severity mismatch.)

### 🛠️ Build

1. Spec in [`agents/routing_agent.md`](agents/routing_agent.md).
2. Tool calls:
   - `sap.s4.confirm_oc(po_line, oc_line)` — only on AUTO_ACCEPT, gated by environment flag
   - `teams.send_card(channel, card)` — to push to the right resolver's Teams channel
   - `ariba.po.update_status(po_line, status)` — write-back

### ✅ Validate

End-to-end: from inbound OC to either auto-accepted OC in S/4 **or** a Teams card on the right resolver's desk. Trace each step in Foundry tracing.

---

## 5 — Orchestration (10 min)

In Foundry, wire the four agents into a sequence behind a single orchestrator:

```
inbound OC  →  Extraction  →  Matching  →  Exception  →  Routing
```

The orchestrator owns:
- per-OC tracing for audit,
- retries (Document Intelligence is the most likely failure point),
- back-pressure (don't auto-accept during the first 30 days; require human review).

### ✅ Validate

A 100-OC batch should complete in < 10 minutes wall-clock with end-to-end traces visible in Foundry.

---

## 6 — Go beyond the workshop

- **Per-supplier learning**: every buyer override becomes a labeled example for the matching ML.
- **Promised vs actual delivery**: extend the matching agent to read inbound ASNs and detect drift between OC and ASN.
- **Multi-currency**: normalize to your reporting currency in the matching layer.
- **Risk signals**: route OCs from at-risk suppliers (financial / OTD history) to a tighter tolerance.

---

## Deliverables out of the workshop

- [ ] Two trained Document Intelligence models (one per high-volume supplier OC format)
- [ ] One EDI 855 parser wired into the agent
- [ ] Four Foundry agents configured (extraction, matching, exception, routing)
- [ ] One orchestrator agent + Foundry tracing on every step
- [ ] A buyer-facing Teams card template
- [ ] Tolerance config externalized (Fabric table or App Config)
- [ ] An evaluation set of ≥50 historical OCs with known buyer decisions
