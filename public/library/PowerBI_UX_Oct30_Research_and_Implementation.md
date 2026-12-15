# Power BI UX Toolbox — October 30, 2026 source review and implementation

## Verified this run

- **New current Power BI challenge:** Kerry Kolosko, *2026 Week 43: Visualising Lottery Patterns*, published **October 28, 2026**. Primary source: https://www.workout-wednesday.com/2026-week-43-power-bi-visualising-lottery-patterns/. Its requirements specify a complete grey-dot domain by draw, colored observed values, a concatenated ordered observation panel, and a sequential-adjacency panel, using Deneb.
- **Caveat on source availability:** On October 30 the source page's **Solution File** link led to *2026 Week 42: Overlay Information With Bookmarks*, not the Week 43 Deneb solution. We have **not** downloaded or reused a Week 43 PBIX. Our attached claim-flow spec, synthetic data and demo are independently authored variations based on the described grammar, not a copy of the final creator design.
- **Native UX implementation:** Bas Dohmen's **October 26** *List slicer with dropdown option in Power BI*, https://datatraining.io/blog/list-slicer-with-dropdown-option-in-power-bi, documents image URL per item, independent dropdown drawer dimensions, selected-first behavior, exclusion pills and preview limitations. We strengthened existing TIP-052 and added a separate reusable TIP-064 for image/dropdown composition.
- **No false novelty:** October native Gantt, enhanced hierarchy axes and new slicer selection semantics were already indexed in our October 25/28 runs; these are not counted as new patterns here.

## Catalog delta

| Dimension | Before | After | Change |
|---|---:|---:|---|
| Distinct visual patterns | 82 | **83** | PBI-UX-083 |
| Reusable technique atoms | 60 | **64** | PBI-TIP-061…064 |
| Creators and specialist teams | 46 | **46** | Kerry and Bas were already on watchlist |

## New pattern: case lifecycle / stage sequence fingerprint

A newly distinct grammar compared with PBI-UX-036 (distribution barcode): **three aligned views over the same case cohort**, each addressing a different business question. The Domain panel shows stage membership; Trace shows actual event order; the Review rail marks backward changes.

### Field contract

Synthetic CSV fields: `Panel`, `CaseID`, `Slot`, `StageNo`, `StageLabel`, `StageGroup`, `Present`, `Backward`, `DisplayGroup`. Use **one event stream grain per case** and deterministic order (EventTimestamp + EventID). The sample contains 18 cases × (10 domain + 8 trace + 8 flag) = 468 rows, of which flag rows are conditional markers. The rows are fictional; no customer, patient, claim or financial data is present.

### Comparative implementation decision

| Option | Strength | Limitation | Prefer when |
|---|---|---|---|
| **Native Matrix** | Selection, formatting, familiar data table and totals | Does not preserve chronological event sequence or mark alignment in one canvas; needs separate trace table | Ordinary RCM action queue, many users, strict audit/export needs |
| **Deneb** | Three aligned raster views, dense geometry and expressive conditions | Data-row limits, specs to maintain, detail interactions and accessibility must be verified | Analyst-facing process diagnostics after filter to a manageable cohort |
| **HTML/SVG** | Rich branded composition | Native marks often cannot cross-filter as users expect; HTML visual licensing/security and export differ | Presentation-only executive illustration, not editable action queue |

**Project use 1 — RCM:** determine whether expected stages were observed and review unusual loops, while allowing documented reversals, corrections and partial denials. Never infer a missing required stage from absence without a stage applicability rule.

**Project use 2 — Fabric:** compare 5–10 QA gate stages for many load batches, flag retry/reconciliation loops; filter by workspace, pipeline and run date before rendering.

**Project use 3 — ERP upgrades:** show ordered deployment gates and rollback points for changes and migrations; use a Gantt instead when timing/duration is the question.

### Native slicer application

Prefer the native dropdown for high-cardinality payer/client selectors. Set selected-first, expose `Not(...)` exclusions, and use approved inline/logo images only where they improve recognition. Beware remote image loading in Embedded, user privacy and the fact this remains **preview**.

## Reproduction assets

1. `PowerBI_Deneb_Claim_Sequence_Fingerprint_Starter.json` — original Vega-Lite `hconcat` starter for Deneb; binds the CSV fields above.
2. `PowerBI_RCM_Claim_Sequence_Synthetic.csv` — fictional long-format panel rows.
3. `PowerBI_UX_Oct30_Compare_Demo.html` — browser-only visual comparison of Native Matrix-like and Deneb-like layouts, plus backwards-only filter; **not a Power BI visual**.
4. Updated HTML/JSON/CSV master catalog and the ZIP bundle.

## Acceptance tests before production approval

- Import synthetic data to a Power BI semantic model, bind each CSV column, confirm Vega-Lite spec works in Deneb 2 and Power BI Desktop.
- Check exact row alignment, complete categorical domain, color legend meaning, flag conditional logic and tested accessibility/keyboard navigation.
- Test Service and Embedded export, tooltips, RLS/filter behavior, high-contrast and zoom; assess mark counts with 100/1,000/10,000 cases to choose max cohort size.
- Use actual source-specific RCM workflow rules to define applicable stages, priority and allowable regressions; never mark automated technical heuristics as denial/compliance errors without business validation.
- Obtain source/asset license if adapting creator's PBIX/spec directly. The included code was built independently from public task requirements.

**Validation completed:** JSON and CSV parsing, counts, cross-field consistency, duplicate IDs, HTML/JS syntax checks (interactive browser rendering not verified). **Not completed:** any Power BI Desktop, Service or Embedded execution. External Week 43 reference PBIX was not available at its purported link on October 30.
