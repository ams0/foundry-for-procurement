# Sample OC (PDF format) — illustrative

> Use this to dry-run the **Extraction Agent** for the PDF channel.
> In a real workshop, replace with an actual ACME OC PDF.

---

```
═══════════════════════════════════════════════════════════════════
                     ACME B.V.
              Order Confirmation
═══════════════════════════════════════════════════════════════════

OC reference:        OC-2026-04-19-ACME-091
Date:                2026-04-09
Customer:            Buyer Co. Holding B.V.
PO number:           4500000123

───────────────────────────────────────────────────────────────────
Line │ SKU              │ Description           │ Qty    │ Unit € │ Delivery
───────────────────────────────────────────────────────────────────
 10  │ WRAP-PE-12K      │ PE wrap 12K rolls     │ 12000  │ 3.85   │ 2026-04-13
 20  │ TRAY-CB-MIX      │ Cardboard inner tray  │ 220000 │ 0.18   │ 2026-04-15
 30  │ LABEL-MULTI-EU   │ EU multi-lang labels  │ 50000  │ 0.04   │ 2026-04-12
───────────────────────────────────────────────────────────────────

Payment terms:       Net 45 days
Incoterms:           DAP Amsterdam DC

Authorized by:       J. de Boer, Sales Director, ACME B.V.
═══════════════════════════════════════════════════════════════════
```

## Expected mismatches when fed through the pipeline

| Line | Dimension | Expected severity |
|---|---|---|
| 10 | unit_price (3.85 vs 3.20 contract @ tier 2) | HIGH |
| 20 | delivery_date (+3 days vs PO 2026-04-12) | LOW |
| 30 | none (OFF_CONTRACT for compliance, but matches PO) | none |

Payment terms (45 vs 60 PO) would be a `NON_STANDARD_TERMS` finding for the contract-compliance use case, **not** the OC pipeline.
