# Power BI Visual UX Toolbox — November 8, 2026

## Verified developments versus older discoveries

This review adds **two previously uncataloged design patterns** but does **not** assert that the designs were first published this week. It also adds a **newly published November 5, 2026 authoring QA toolkit** as a separate tooling/technique record, rather than inflating the count of visual patterns. From 91 patterns / 81 technique atoms / 50 creators on November 6, the catalog now has **93 patterns / 85 atoms / 50 creators**.

### Creator and tool discovery

* **Cristóbal Salcedo** — `vega-for-agents`, article dated **November 5, 2026**: a pre-release schema-derived catalog for Vega/Vega-Lite 5/6 plus CI/checking workflow. This may reduce invented syntax in generated specs. It does **not** render Power BI pages, guarantee semantics, run our datasets, or validate Deneb and Power BI functionality. See https://csalcedodatabi.com/blog/vega-for-agents/ and https://github.com/CSalcedoDataBI/vega-for-agents. Recommendation: adopt pinned grammar/schema and automated checking as a pre-commit gate, after reviewing licence and changes.
* **Timothy Osborn / BI Nexus / InsightfulAnalytics** — source-backed collection of 21 MIT Deneb templates, an example Power BI project and sample data, including high-density financial statements. See https://github.com/InsightfulAnalytics/Deneb. The maintainer reports some **very large** Performance Analyzer gains against their tested native Matrix configurations on a **74.9-million-row** model (e.g., one monthly statement 206ms Deneb vs 11,065ms native). **These are the maintainer's tests, not independent, controlled benchmarks.** The template approach is more useful than any universal speed claim; a model-specific optimized native Matrix may equal or beat it.
* **Forecast-fan chart grammar** — a standard visualization design vocabulary (https://www.visualizing.org/fan-chart), with community Vega examples discoverable in repositories such as https://github.com/CodeWithBehnam/vegaviz. The interval encoding is independently implemented in our new starter. This is not the same as an old chart with optimistic/base/pessimistic lines, and a mere Vega *fan shape* should not be misrepresented as an empirical predictive interval.

## Design comparison and best project fit

| Visual approach | Question answered | Build path | Project fit | Caveat |
|---|---|---|---|---|
| **Fan: actual + median + 50%/90% prediction intervals** | What is the likely range of future collections, and when could cash fall below threshold? | Deneb Vega-Lite layered ribbons and lines | RCM collections forecasts, capacity investment estimates | Quantiles must be calibrated; synthetic confidence levels are examples only |
| Native actual + median lines | What is the central forecast? | Native line | Lightweight operations report | Conceals forecast dispersion |
| **Compact reconciled financial grid** | Where do gross charges, adjustment categories, net charges, cash and AR reconcile, and which cells deviate? | Deneb with 7 semantic lines per specialty, then richer layout as needed | RCM finance/AR; GP-to-Business Central close; delivery progress scorecards | Heavy logic in Vega could drift from model; RLS and reconciliation essential |
| Native Matrix | Which financial aggregates meet a standard statement layout? | Native Matrix + DAX | Default for standard reconciliation | A very elaborate matrix can be measure-heavy; performance is model-dependent |

## Reproduction packages

**Forecast fan**: `PowerBI_Deneb_Collection_Forecast_Fan_Starter.json` plus `PowerBI_RCM_Collections_Forecast_Synthetic.csv`. Original synthetic data has three selected scenarios and 18 months per scenario, historical actual through November 2026 then quantiles P05, P25, Median, P75, P95. Power BI data-role contract: `Month` (date), `Scenario` (single selected text), `Actual`, `Median`, `P05`, `P25`, `P75`, `P95` (currency / numeric). Use one scenario at a time to prevent overlapping bands. Test 05th <= 25th <= median <= 75th <= 95th; interval claims require out-of-sample coverage evaluation and source model provenance. For future production RCM forecasts, actual data must be sourced from approved semantic measures and should be checked for time grain, paid-date vs DOS and receivables/cash definition.

**Financial statement grid**: `PowerBI_Deneb_Reconciled_Statement_Starter.json` plus `PowerBI_RCM_Reconciled_Statement_Synthetic.csv`. Each selected cohort has a 7-line AR bridge: opening AR + gross charges − contractual adjustments − other adjustments − cash collected = closing AR. The synthetic `Value` fields express deductions/collections as **negative**; formulas must use the stored signs (no subtracting twice). The `Net charges` derived subtotal is a display line, **not** added twice. Roles: `Cohort`, `RowOrder`, `MetricID`, `Label`, `Value`, `Target`, `BarShare`, `IsSubtotal`, `Status`. Original sample shows normalized magnitude bars and exception points; it does **not** demonstrate the production performance of the 21-template library.

**Interactive design lab**: `PowerBI_UX_Nov08_Visual_Compare_Demo.html` is an offline browser prototype with scenario/cohort and display-mode selectors. It uses the same two synthetic CSV datasets embedded at build time to compare visual alternatives. It is not a PBIX, PBIP or validated Vega-Lite runtime.

## Reuse policy and engineering gates

1. **Rights**: The BI Nexus repository is MIT (check individual dependencies and preserve attribution if reusing actual source). Our two starters and browser demo are written independently; `vega-for-agents` must be separately checked before adopting its code or CLI. Do not distribute creator screenshots, templates or paid assets without matching permissions.
2. **Schema and static**: Validate JSON parse, Vega-Lite schema version compatibility with installed Deneb, required fields, row IDs, source URL and no high-cardinality raw facts handed to the visual. Optional agent lint / pinned CLI version for reproducibility.
3. **Semantic**: Check against reconciled DAX baseline under date, specialty/client/payer filters, currency and RLS impersonation. Verify denominator definitions, total conventions, allowed negative/credit balances and report exports.
4. **Visual UX**: Inspect responsive dimensions, tooltip sign formatting, color-blind contrast, keyboard access, mobile layout and printed exports; provide native Matrix and tabular forecast alternatives. Do not draw ribbons unless numerical predictions are justified.
5. **Performance A/B**: Same semantic model, capacity, slice context, warm/cold cache and output cardinality; collect Performance Analyzer times and DAX Studio query statistics. Compare total loading, query and visual rendering, plus export/accessibility—not only one render number. Use medians across repeated runs and preserve the configurations.

## Project prioritization

**Pilot 1: RCM reconciled AR statement** with a simple Native Matrix baseline vs Deneb compact presentation. It is directly actionable and easier to validate because accounting tie-outs provide ground truth. **Pilot 2: RCM collections forecast fan** after a validated prediction distribution/backtest exists, or as a plainly labeled design exploration before then. **Tooling gate:** trial schema-pinned Vega checks for authoring agents and retain generated `.json` specs, field contracts and screenshots for human review.

## Status

JSON grammar, synthetic data constraints, uniqueness and browser source are validated statically. The two new Deneb JSON files have **not been run in Power BI Desktop or Service**; no RLS, export, accessibility, user interaction or benchmark claims have been independently verified.
