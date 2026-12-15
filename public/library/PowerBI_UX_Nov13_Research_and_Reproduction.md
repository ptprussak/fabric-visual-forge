# Power BI UX Toolbox — November 13, 2026 research / reproduction

## Freshness check
Checked [Workout Wednesday Power BI listings](https://www.workout-wednesday.com/power-bi-challenges/) on 2026-11-13. The latest verified Power BI challenge is **2026 Week 45, published November 11**, and the KPI design principles from it were cataloged in the previous run. **No new Week 46 challenge was identified.** This update adds *previously uncataloged* designs from earlier sources rather than inventing new releases.

## Two distinct patterns and their strongest use cases

| ID | Visual | Reference creator | Primary use | Native substitute | Deneb/custom trade-off | Production priority |
|---|---|---|---|---|---|---|
| PBI-UX-096 | Cohort-specific pairwise correlation matrix | Andrzej Leszkiewicz / Power of BI | RCM payer KPI hypothesis triage | Matrix + field-value or diverging conditional background color | Fixed-scale lower triangle and direct labels | **A pilot** |
| PBI-UX-097 | Circular relationship chord | David Bacci / PBI-David | Travel source market × tour style | Matrix and sorted bars | More dramatic topology, but weaker exact reading and challenging interactions | **B, storytelling only** |

### Correlation matrix reproduction

**Data contract:** one row per `Payer, MetricX, MetricY` pair. `Correlation` must be Pearson r over equal-grain, pairwise aligned observations; `SampleN` denotes *paired* months, and `IsLowerTriangle` controls triangular display. The synthetic CSV here contains 36 months × 3 fictional payers × 6 KPIs. All values are fictional.

1. In Fabric / warehouse or Python, produce a wide monthly KPI observation per payer, with the date domain, measure lineage, missingness, and units pinned.
2. Validate grouping. Derive pairwise r; exclude periods with missing pairs consistently. Compute n after exclusions and flag n below approved reliability threshold. For time-series, assess autocorrelation and seasonality before drawing policy conclusions.
3. Native version: Power BI Matrix with MetricY rows and MetricX columns; map r as the numeric measure and background color via a fixed centered (-1, 0, 1) diverging scale. Keep matrix upper-triangle blank and add visible N/method context.
4. Deneb version: add fields `Payer, MetricX, MetricY, Correlation, SampleN, IsLowerTriangle` (use one payer slicer), then import `PowerBI_Deneb_Cohort_Correlation_Matrix_Starter.json`. The JSON expects exactly these field names. **A slicer should select a single payer; do not overlay three payer matrices.**
5. Audit expected pairwise coefficients independently, filter interactions, labels and tooltips. Correlation reveals association, not causal drivers; a timed intervention or hypothesis test is needed for causal inference.

**Reproduction:** independently authored starter; structurally checked, **not Power BI runtime-tested**. It uses precomputed coefficients rather than calculating over report-filtered fact rows inside Vega. At most 36 cells/payer, so visual size is controlled.

### Relationship chord reproduction

**Data contract:** a distinct-booking `SourceGroup, TargetGroup, BookingCount` mapping. If a booking can occupy multiple product categories, choose a deliberate one-booking allocation or document weighted attribution. Do not silently repeat the same booking across categories.

1. Aggregate source market × tour-style counts, reconcile to unique booking total. Use the included `PowerBI_Travel_Source_TourStyle_Synthetic.csv` (fictional counts, not client data).
2. Build the native Matrix benchmark first, with ranked totals and conditional background.
3. For presentation, fix the 8 nodes in an order and build SVG arc ribbons, one per source-target pair, with thickness derived from counts. Add focus-on-hover and direct value disclosure; browser prototype demonstrates the interaction.
4. For a *true dynamic* Power BI reproduction, implement chord layout in Vega/Deneb or review an approved custom visual and bind Power BI selection identities. The HTML prototype **cannot be pasted into Deneb as a fully functional chord**. Rendering a static SVG measure does not confer native cross-filtering.
5. Limit nodes, audit RTL/keyboard/contrast and test Embedded/security/external export. Prefer Matrix for operational audits.

## New source feeder: CodeWithBehnam / VegaViz

[Gallery repository](https://github.com/CodeWithBehnam/vegaviz) describes roughly 270 Vega/Vega-Lite specs with Deneb `usermeta` blocks and `__FieldName__` placeholders, aggregated from 10 community repositories. The README is internally inconsistent (269+ vs 271 total; original vs imported counts also vary), so **this is a maintainer-reported approximate inventory, not a validated count**. It is newly identified in *our* catalog; its first publication date was not established.

**Do not blindly copy specs into client projects.** Although the gallery itself reports MIT, imported examples keep source attribution and may have different upstream licensing. Intake should capture original author and repo, license, chart ID, schema/runtimes, visual roles, output screenshot, and QA proof. A gallery is a retrieval/indexing resource, not a validation or security authority.

## Technique atoms added
PBI-TIP-091 stable paired cohort grain; 092 fixed-zero diverging color / N labels; 093 distinct-pair weight QA; 094 node/edge cap & stable angular order; 095 provenance-safe Vega template intake.

## Acceptance gates

| Gate | Native Matrix | Deneb correlation | Chord concept |
|---|---|---|---|
| Semantic reconciliation | Required | Required | Required |
| Power BI Desktop/Service execute | Required | **Not performed** | **No Power BI implementation yet** |
| RLS / tenant-isolation | Required | Required | Required |
| Cross-filter selections | Native | Disabled in starter; enable only after [Deneb identity resolution](https://deneb.guide/docs/interactivity-selection) | Unverified |
| Keyboard / tooltip / screen reader | Required | Required | Required |
| Export / Embedded / mobile | Test | Test | Test |
| Licensing / attribution | Microsoft native | Independent Vega spec | Review each upstream visual package |

## Primary source links
- Workout Wednesday Week 45: https://www.workout-wednesday.com/pbi-2026-w45/ (2026-11-11)
- Workout Wednesday challenge feed: https://www.workout-wednesday.com/power-bi-challenges/
- Andrzej Leszkiewicz, Deneb Vega template catalog (MIT): https://github.com/avatorl/Deneb-Vega-Templates
- David Bacci, Deneb visual showcase: https://github.com/PBI-David/Deneb-Showcase
- VegaViz authored collection (MIT gallery claim): https://github.com/CodeWithBehnam/vegaviz
- Microsoft native conditional formatting: https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-conditional-formatting
- Official Deneb selection behavior: https://deneb.guide/docs/interactivity-selection

## Recommended next test
Implement **PBI-UX-096 native Matrix first** against reconciled payer-month synthetic KPI rows, then A/B against Deneb. Assess time-window alignment, N visibility, minimum interpretable cell size, color-blind accessibility, query plan/CU consumption, and any embedded tenant data leakage. Chord should remain an optional presentation pattern until matrix results and cross-filter needs justify it.
