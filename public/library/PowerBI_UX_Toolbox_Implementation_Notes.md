# Power BI UX toolbox: implementation and pilot decisions

Reviewed 2026-10-09. Companion to `PowerBI_Visual_UX_Catalog.json` and `.html`. All author/source details and implementation links are in the catalog.

## Selection rule: visual grammar comes before visual styling

A visual is admitted as a reusable component only when we can state its *question*, *decision/action*, *data/field contract*, *semantic assumptions*, *interaction expectations*, *visual specification*, *license*, *test status*, *risk/anti-pattern*, and *project bindings*. Scores in the catalog are subjective prioritization, not real benchmark data.

## Highest-value production pilots

| Rank | Pattern | Main question | Power BI build route | RCM mapping | What must be validated |
| --- | --- | --- | --- | --- | --- |
| 1 | PBI-UX-031 volume-adjusted funnel | Which payer/provider rates deviate beyond sample-volume noise? | WA Health GPL-3.0 custom visual or independently implemented Deneb | Denials per eligible claims, stratified provider comparison | Denominators, minimum volume, case mix, overdispersion, RLS, custom visual approval |
| 2 | PBI-UX-029 metric navigator | Which calculation components reconcile the change? | DAX + HTML Content or native expandable matrix | AR age buckets and payer decomposition; NCR formula documentation | Acyclic graph, sum checks, ratio semantics, HTML sandbox and interaction limitations |
| 3 | PBI-UX-030 SPC | Is the process actually changing or just noisy? | WA Health GPL-3.0 visual or modeled limits + Deneb | Weekly denial rate, claim lag, first-pass claims | Appropriate p/u/i/c/etc control-chart family, rational subgroup and baseline |
| 4 | PBI-UX-033 event annotations | What known events coincide with a metric movement? | Native Power BI dynamic labels and annotation dimension | Payer policy change, system deployment, denial edit release | Correct date, relevance, RLS and causal caveat |
| 5 | PBI-UX-037 dense financial matrix | Where are actual/budget/prior variances concentrated? | Matrix + native Card + conditional microchart | Charge / adjustment / payment line items | Journal-vs-balance semantics; subtotal/measure signs; number formats |

**Do not promote** a visualization into a production toolbox baseline until it passes a synthetic-data test plus a representative client model test on RLS, performance, keyboard/assistive technologies and supported browser/embedding modes.

## Prototype A: RCM arithmetic navigator

Open `PowerBI_RCM_Metric_Navigator_Prototype.html`. It is an **independent browser proof of concept, not a PBIX/PBIP or approved custom visual**. It uses *invented* AR snapshot data. Expanding the tree reveals how increases and decreases across mutually exclusive AR age buckets sum to the observed net AR delta; >120 AR is further decomposed by payer. The ">120 share" ratio is **calculated independently**, not incorrectly presented as an additive contribution.

Suggested PBI port:

1. Define measures `[AR at Snapshot]`, `[AR Previous Comparable Snapshot]`, `[AR Delta]`, `[AR >120]`, `[AR >120 Share]`. Use exact business-specific definitions (including credit/debit treatment, payer categories, balance netting and adjustment policy).
2. Define metadata per node: `id`, `parent_id`, `formula`, `operator`, `sign`, `unit`, `description`, `measure_key`, `format`, `target`, `children`. Test for cycles and missing children before rendering. This metadata is an *authoring contract*, not a built-in Power BI semantic object.
3. For additive parents: test `abs(parent - SUM(children × sign)) < epsilon` in both periods **and** test that change contributions reconcile. For ratios, show numerator/denominator explicitly; do not simply add their changes or infer causal drivers. For products, use symmetric midpoint decomposition if exact reconciling contributions are required.
4. Use native slicers and DAX for dynamic values, rather than assuming HTML Content can call model APIs. Port `<details>`/`<summary>` cautiously, and validate edition/version. Script-powered expand-all controls in the browser demo **cannot be directly ported** as JavaScript into the HTML custom visual.
5. In multi-client reports ensure HTML generation is filter-context/RLS-safe; avoid cross-customer information in tooltips, URLs or cached data. Do not assume HTML cells cross-filter other visuals. Export/print and accessibility are acceptance tests.

Original inspiration: https://www.workout-wednesday.com/pbi-2026-w40/ (published 2026-10-08). HTML Content vendor sandbox and PBIR guidance: https://html-content.com/docs/limitations and https://html-content.com/docs/pbir-guide . The HTML Content 2.0 beta article predicted GA in mid/late October 2026; **that prediction is not confirmation of GA as of October 9**.

## Prototype B: Deneb barcode/dot-strip starter

`PowerBI_Deneb_Barcode_Starter.json` is an *independently created Vega-Lite draft* that renders per-claim lag as marks by payer in the Deneb `dataset` frame. Fields: `Payer` string, `DaysLag` numeric, `ClaimKey` string. Data must be row-level and sufficiently small/aggregated; test with a few hundred rows, not the 200M+ fact table. `ClaimKey` tooltips must be removed for external reports or where identifiers violate privacy policy. Optional aggregation may be done upstream. We have **not tested** it in Power BI / Deneb. If you need production tested distribution grammars, Andrzej Leszkiewicz has MIT-licensed Vega templates: https://github.com/avatorl/Deneb-Vega-Templates ; keep his attribution/license notice in adapted code.

## Toolbox packaging standard

For each implementation under `visuals/<pattern-id>/`, store:

- `README.md`: question/decision, owner, screenshots (created with synthetic data), supported platform versions.
- `pattern.json`: creator/origin, source/license, field roles + formats, DAX/Deneb/PBIR dependencies, duplication score, benchmark, security, accessibility.
- `data/sample.csv`: wholly synthetic fixture, expected numbers, outlier/blank and large-number edge cases.
- `implementation/`: PBIR fragment, Deneb spec, DAX, HTML/SVG/theme or native build instructions.
- `tests/`: sum/reconciliation and number formatting, empty/negative/zero denominator, RLS, browser/print/mobile, performance analyzer timings, cross-filter and keyboard focus.

Use a version-controlled repository for component source with Library as a browsable mirror. Existing JSON/HTML catalog links to origins rather than bundling other people's proprietary art. MIT assets can generally be adapted with notices; GPL-3.0 visual distribution/modification needs review; a commercial paid template should only be redistributed with a proper license. Review the visual AppSource/certification status separately from whether its GitHub repo is open source.

## Delivery position in analytical project design

- **Layer 1: process definition:** define analytical question, decision/action, thresholds, data semantics, necessary comparison and error/uncertainty.
- **Layer 2: implementation toolbox:** vetted design grammar, code/spec, tested synthetic fixture, performance/security/accessibility evidence.
- **Layer 3: project/client:** map to each actual payer/provider/client model, approved branding, live measure semantics, RLS and tenant restrictions.

These steps deliberately prevent using attractive but semantically inappropriate visualizations (e.g., exotic overlap charts when a simple cohort intersection table or matrix explains the numbers better).
