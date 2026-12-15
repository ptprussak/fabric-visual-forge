# December 2 — visual laboratory: probability and milestone sequence

Research date: 2026-12-02. Latest Power BI challenge listed in the Workout Wednesday archive is November 27 (already cataloged); both patterns below are earlier discoveries, not new releases.

## PBI-UX-112 — equal-probability quantile dotplot

Source: Kay, Kola, Hullman, Munson (CHI 2016), [When(ish) is My Bus?](https://idl.uw.edu/papers/when-ish-is-my-bus); [research materials](https://github.com/mjskay/when-ish-is-my-bus). Their evaluation concerns transit prediction, not enterprise BI. [2020 follow-up by Kale, Kay and Hullman](https://arxiv.org/abs/2007.14516) shows that visualization effectiveness varies with the decision task. The following is an independent adaptation, not a reuse of their implementation.

**Business question:** What probability does the predictive model assign to a job taking longer than the SLA? This is distinct from a histogram of past observations and a confidence interval for a mean.

**Data contract:** `PowerBI_UX_Dec02_Distribution.csv` stores synthetic discrete model mass, one row per Scenario/Duration. `PowerBI_UX_Dec02_Quantile_Dots.csv` stores 20 midpoint quantiles for each Scenario/Threshold combination, with unique DotID, Duration, Stack, ProbabilityWeight, ExactRisk, Outcome. Each dot is 0.05 approximate probability mass; the sample uses a 5-minute discrete support and two fictional model versions. Stack is a visual coordinate, not another measure. Threshold is strict: duration > SLA is late, equality is within SLA.

**Build**
1. Validate probability mass sums to 1 per scenario; reject negative weights, blanks and mixed scenario horizons. For continuous predictions, use a documented binning or collision-packing method and compute actual risk independently. Do not imply that the rounded representative dots are precise raw outcomes.
2. Choose N=20; for i=1..20, q=(i-0.5)/20. Find the smallest duration with cumulative mass >= q. Stack ties starting at 1. Keep one row per dot; avoid Power BI grouping away duplicate durations. Use the CSV directly or reproduce the quantile algorithm upstream in Python or SQL.
3. Import both CSVs and create separate Scenario and Threshold dimensions with single-selection slicers. Bind Scenario and Threshold to the dots table and Scenario to the distribution table. No ambiguous bidirectional joins. Alternatively import only the dots file for the starter, and use MAX(ExactRisk) only when exactly one scenario and threshold is selected.
4. Add Deneb, choose Vega-Lite, map all dot fields (do not summarize numeric dot fields), and paste `PowerBI_Deneb_Dec02_Quantile_Dots.json`. Use a separate native Card for exact risk and label the 5% dot resolution. Ensure minimum canvas width or use fewer dots on mobile, with an explicit resolution label.
5. Native baseline: columns at discrete Duration with SUM(Probability), color by SLA and add native exact risk Card. Keep both methods in the test harness. The browser demo compares these two views; it does not claim to be Power BI.

DAX for a distribution table named PredictiveMass and a disconnected SLA dimension (Scenario dimension filters PredictiveMass):

```dax
Exact Risk =
VAR T = SELECTEDVALUE('SLA'[Threshold])
VAR Mass = CALCULATE(SUM(PredictiveMass[Probability]), REMOVEFILTERS(PredictiveMass[Duration]))
VAR LateMass = CALCULATE(SUM(PredictiveMass[Probability]), FILTER(ALL(PredictiveMass[Duration]), PredictiveMass[Duration] > T))
RETURN IF(HASONEVALUE('Scenario'[Scenario]) && NOT ISBLANK(T), DIVIDE(COALESCE(LateMass, 0), Mass))
```

Do not use historical job-duration distribution as a calibrated predictive model without validation. Require as-of date, scenario definition, model/version, horizon, out-of-sample calibration and uncertainty about calibration. Guard the exact-risk card against multi-selection and duration cross-filters. Test exact threshold equality, all/none late, missing scenario, duplicate dots, export, theme, RLS and mobile. Browser uses strict >; bars and dots share the same x domain. Fixed dot count does not scale with underlying population.

## PBI-UX-113 — ordinal serpentine milestone sequence

Source: [Madison Giammaria's Vega-Visuals](https://github.com/Giammaria/Vega-Visuals), zoomable serpentine timeline (repository folder dated 2023-12-20), and [Power BI Design video, published 2025-12-01](https://www.youtube.com/watch?v=B-43mmrBv8k). Upstream has a Vega specification and PBIX; repository is MIT licensed, but upstream third-party artwork may have separate terms. No upstream code, artwork or PBIX is included. The independent starter recreates ordinal geometry only, not animated zoom.

**Business question:** Which milestone is next in a finite journey? Not how long each phase lasts or whether the critical path is threatened.

**Build**
1. Provide one project, unique contiguous `Seq`, milestone label, actual/planned date label, status and explicit dates. Sort by intended sequence, not alphabetical label. Preserve a chronological table and native Gantt for duration analysis.
2. Set `row=INT((Seq-1)/4)`, `col=MOD(Seq-1,4)`, `X=IF(MOD(row,2)=0,col,3-col)`, `Y=row`. Precompute these coordinates upstream or in a calculated column for a stable four-column layout. If project filtering changes the sequence, choose explicitly whether gaps are retained or reindexed.
3. Add Deneb Vega-Lite with all CSV fields, no aggregation; paste `PowerBI_Deneb_Dec02_Serpentine.json`. Fixed domain for 12 nodes. Extend height/domain if adding more rows; keep the text legible. Order the connecting line by Seq. Legend/status labels must not rely on color alone. The browser demonstration includes direct selection, a keyboard-accessible dropdown, details and chronological table; the Deneb starter renders the geometry and tooltips, not the full browser interaction.
4. For production, test advanced Deneb selection against actual Power BI identities before promising cross-filtering. For a true date-scale view use a native Gantt (verify target build status), or a dated scatter/table. A serpent path uses equal ordinal spacing even if real time gaps differ.

## Native design-system benchmark

[Microsoft refreshed 2026 sample reports](https://learn.microsoft.com/en-us/power-bi/create-reports/sample-datasets) provide original/refreshed PBIX pairs where listed. [Visual defaults](https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-reports-visual-defaults) describes Fluent 2 and its default canvas; existing pages do not automatically resize. Suggested A/B audit: download original and refreshed versions, save separately as PBIP, compare semantic descriptions, native Card consolidation, native titles/padding versus shapes, mobile layout, visual count and query latency. Do not infer performance from visual count alone. Record same data/filter context, cold/warm render, keyboard accessibility, mobile and export. Do not run these sample comparisons against a real client model without approval. Sample files are linked, not bundled or opened this run.

## Validation

Synthetic probability sums, per-scenario/threshold dot count and approximate risk error <=2.5 percentage points, and serpentine adjacency are checked locally. JSON parsing and browser smoke tests are performed separately. Actual Power BI Desktop, Service, mobile and Embedded acceptance tests remain outstanding. Neither starter is a certified standalone PBIX.
