# December 4 visual design research: density and quadrants

## Sources and attribution
- Robbin Vernooij, December 2, 2026: https://www.workout-wednesday.com/pbi-2026-w48/ ; public report and solution linked there. Native scatter averages, category color and image button slicer. Enrich existing PBI-UX-103, not a new visual.
- Yusuke Nakanishi, December 2, 2026: https://www.workout-wednesday.com/2026w48tab/ ; credits Nitabaru. Tableau density layering across pitches and hits; independent peak scaling explicitly specified. New PBI-UX-114 for nested subset vs population, not a second ordinary density heatmap. The implementation here uses original fixed bins and synthetic Fabric runs rather than copying the source workbook.
- Vega KDE2D (continuous alternative): https://vega.github.io/vega/docs/transforms/kde2d/ ; Microsoft native scatter: https://learn.microsoft.com/power-bi/visuals/power-bi-visualization-scatter ; native button slicer: https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-button-slicer ; ALLSELECTED: https://learn.microsoft.com/en-us/dax/allselected-function-dax.

## Density construction
1. Each eligible run has RunID, Cohort, Duration (minutes), CUSeconds and Failed (0/1). Example uses 3,200 fictional events, two cohorts, and bounds [0,100) minutes and [0,60) synthetic CU-seconds. These units are illustrative rather than actual Fabric telemetry.
2. Count events and failed events into 5×5 bins, including empty bins. Exact failures never exceed all runs. Reconcile counts to filtered source before rendering. For arbitrary ranges add explicit overflow bins or excluded-count disclosure.
3. Smooth each count raster with Gaussian sigma=1 bin (SciPy gaussian_filter default reflect boundary); divide each smoothed grid by its own peak. If peak is zero, set all normalized values to zero. Compare shape only, never opacity as a risk rate. The original Tableau technique uses density marks; the starter is a raster-grid approximation.
4. Import Density_Grid CSV; select exactly one cohort (single select, no Select All). Put all fields used in the JSON in Deneb Values, using Don't summarize for columns. Import layered density and binned risk specs separately. Exact risk = Failures / Runs; rate color suppressed below 20 eligible observations (illustrative, not a confidence threshold). Use an exact count table alongside. For more responsive filters compute counts under the same filters, then recompute normalized layers; do not sum pre-normalized grids across cohorts. For security, materialize by permitted partition and enforce RLS on raw and aggregate views; do not leak global reference grids. Native Matrix with count/rate is lower maintenance.
5. Validate smoothing sensitivity (sigma 0.5, 1, 2), fixed bounds, sample sufficiency, no-failure cohorts, null and out-of-bounds observations, distinct ID counts, and accessibility. Independently normalized plots can make rare failures appear prominent; show absolute counts prominently.

## Native quadrant reproduction
Import Workflows CSV, separate synthetic entity-level table (not the same population as event data). Add a single cohort slicer, scatter X Cost, Y Success Rate, details Workflow, Size Runs. Example Cost is fictional CU per workflow, unweighted mean benchmark; SuccessRate column is 0–100 but recommended measures use fractions. DAX skeleton:

```dax
Cost = AVERAGE(Workflows[Cost])
Success Rate = DIVIDE(SUM(Workflows[Successes]), SUM(Workflows[Runs]))
Peer Cost = AVERAGEX(ALLSELECTED(Workflows[Workflow]), [Cost])
Peer Success = AVERAGEX(ALLSELECTED(Workflows[Workflow]), [Success Rate])
Cost Cut = IF(SELECTEDVALUE(Benchmark[Mode], "Policy") = "Peer", [Peer Cost], 30)
Success Cut = IF(SELECTEDVALUE(Benchmark[Mode], "Policy") = "Peer", [Peer Success], 0.95)
Quadrant =
VAR C = [Cost]
VAR S = [Success Rate]
RETURN IF(ISBLANK(C) || ISBLANK(S) || ISBLANK([Cost Cut]) || ISBLANK([Success Cut]), BLANK(),
 SWITCH(TRUE(), C <= [Cost Cut] && S >= [Success Cut], "Efficient", S >= [Success Cut], "High cost", C <= [Cost Cut], "Low success", "Investigate"))
Quadrant Color = SWITCH([Quadrant], "Efficient", "#177e80", "High cost", "#a7792c", "Low success", "#6486a5", "Investigate", "#b95038", "#9ca3af")
```

Create disconnected Benchmark table with Policy and Peer values. Set reference lines from measures where supported; otherwise use a separate benchmark display or Deneb for consistent rule positions. Use point color field value if available in deployed visual version; if not, use Deneb or a correctly modeled series workaround. Match marker classification to displayed thresholds. Browser approximation uses rounded CSV success rates; Power BI uses exact ratios. Test boundaries and filter context, especially multi-cohort, RLS, cross-highlighting, and native scatter sampling. Prefer static approved icons with text in the slicer rather than remote animated GIFs; validate keyboard focus, contrast, offline/export, and asset license.

## Project selection
Fabric workload failure concentration; agent cost/latency vs escalation; ERP invoice exception distribution; travel cancellation concentrations. Native risk quadrant when actionable decision classes are meaningful, layered density for analyst discovery, exact rate heatmap for operational action. Use a fictional internal demonstration.

## Validation status
Local synthetic reconciliation and browser interaction tests only. No source PBIX/TWB imported, no Power BI Desktop/Service/Embedded testing, no performance or RLS certification. JSON is a starter, not certified production asset. No source artwork or datasets redistributed.
