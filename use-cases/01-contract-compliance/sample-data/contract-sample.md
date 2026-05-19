# Sample contract (illustrative — workshop only)

> Use this to dry-run the **Contract Extractor** agent without a real PDF.
> The fields here map 1:1 to the output schema in [`../agents/contract_extractor.md`](../agents/contract_extractor.md).

---

**Contract reference:** C-2025-088
**Effective:** 2025-01-01 → 2027-12-31
**Buyer:** Buyer Co. Holding B.V.
**Supplier:** ACME B.V. (supplier id 100045)
**Currency:** EUR
**Incoterms:** DAP — Amsterdam DC
**Payment terms:** Net 60

## Section 4 — Line items & pricing

### 4.1 Polyethylene wrap, 12K rolls

- SKU: `WRAP-PE-12K`
- UoM: EA

| Volume tier (units / year) | Unit price (EUR) |
|---|---|
| 0 – 9,999 | 3.50 |
| 10,000 – 49,999 | 3.20 |
| 50,000+ | 2.95 |

### 4.2 Cardboard inner trays, mixed sizes

- SKU: `TRAY-CB-MIX`
- UoM: EA

| Volume tier | Unit price (EUR) |
|---|---|
| 0 – 199,999 | 0.18 |
| 200,000+ | 0.16 |

## Section 7 — Rebates

- 1.5% annual rebate on supplier-wide spend if total volume across all SKUs exceeds **200,000 EA / year**.

## Section 11 — Non-standard terms

None.
