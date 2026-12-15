# December 13 — empirical SLA curves and portable formatting

## Research and decision
- [John Keech, credited in Microsoft article of Jan 14, 2016](https://community.fabric.microsoft.com/blog/fbc_pbiupdatesblog/visual-awesomeness-unlocked-%E2%80%93-percentile-chart/5175404): cumulative distribution / percentile chart. Older inspiration, not a recent release. Original visual availability not verified.
- [Andy Brown / Wise Owl, Dec 8, 2026](https://www.wiseowl.co.uk/power-bi/blogs/power-bi-desktop/power-bi-updates/style-presets-revisited/): capture and reuse native formatting by example. [Microsoft preset docs](https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-visual-style-presets), [theme syntax](https://learn.microsoft.com/en-us/power-bi/create-reports/report-themes-create-custom).
- [Bas Dohmen, Sept 6, 2023](https://www.youtube.com/watch?v=EiIAkJ9R7mM): long axis labels moved above bars with a helper series. 01:36 placeholders; 03:31 above-bar labels; 08:08 value positioning; 12:46 conditional formatting. Enrich 053, not a new visual. The precise settings require Desktop verification.
- [Workout Wednesday archive](https://www.workout-wednesday.com/power-bi-challenges/): latest listed challenge Dec 8, already covered.

## PBI-UX-119: empirical CDF
For observed completed cases, F(t) = count(duration <= t) / count(eligible cases). Equal cohort weighting is not assumed; each cohort uses its own denominator. A right-continuous step changes at each observed value. Sample uses integer minutes, 20 runs per cohort. Candidate mean 5.1 vs 6, median 3 vs 6, nearest-rank P90 12 vs 8, 8-minute SLA 80% vs 100%. Means alone hide a tail regression. No causal or statistical significance claim.

### Deneb path
Import `PowerBI_UX_Dec13_CDF.csv`; add Cohort, Threshold, Within, N, Share to Values, do not summarize (one row per cohort and threshold). Paste `PowerBI_Deneb_Dec13_ECDF.json` into blank Vega-Lite spec. Step-after, common 0–100% scale, distinct line dashes and labels. `dataset` binding follows [Deneb documentation](https://deneb.guide/docs/dataset). CSV is for a fixed example; don't sum Share or mix cohorts/periods. For live filters, generate the CDF dynamically or materialize only at valid fixed grains. The threshold slider is implemented in the browser prototype; the Deneb starter is a curve, not a complete clone of the interactive report.

### Native path (DAX starter; not executed)
Load raw Runs CSV as `Runs`, unique RunID, nonnegative Minutes. Create a disconnected threshold table `Threshold = GENERATESERIES(0,20,1)` for integer-minute synthetic data. Do not relate the threshold table to Runs. Use Threshold[Value] on x, Cohort on legend, share measure on y; continuous axis, percentage format. A native line may interpolate linearly, which is not an exact ECDF between values; use Deneb for exact steps. Use separate disconnected SLA selector for selected threshold cards if the curve must remain fully visible. The measures respect existing cohort filters.

```dax
Eligible Runs =
COUNTROWS(FILTER(Runs, NOT ISBLANK(Runs[Minutes]) && Runs[Minutes] >= 0))

Within Threshold =
VAR t = SELECTEDVALUE('Threshold'[Value])
RETURN IF(NOT ISBLANK(t),
    COALESCE(COUNTROWS(FILTER(Runs, NOT ISBLANK(Runs[Minutes]) && Runs[Minutes] >= 0 && Runs[Minutes] <= t)), 0))

Within Share = DIVIDE([Within Threshold], [Eligible Runs])
```
For continuous values use the union of observed support points (and appropriate endpoints) or disclose grid resolution. Add sample size and named quantile definition; nearest rank is not PERCENTILEX.INC interpolation. Include failure/timeout counts separately and define the eligible task population before comparing strategies. For right-censored durations use survival analysis (090), not this completed-only CDF. Never treat a historical ECDF as a calibrated forecast (112). RLS must filter raw observations before aggregation; do not expose cross-tenant preaggregates. Compare paired tasks/case mix before making a model-routing decision.

## Native formatting distribution: enrich 011/061 and atoms 102/103
Theme starter `PowerBI_Theme_Dec13_Style_Presets.json` uses documented columnChart preset syntax and two original palette/layout variants. Import in Design > Import theme (test in target Desktop build). Select matching stacked column visual type and Style presets; verify name and legend placement. Base `*` names default preset. To make an author-created preset: format visual > Style presets > Save current formatting as > Add style preset; export theme. Manual visual overrides outrank presets. Use **Reset all style settings to default**, not **Reset all settings to default**, to retain data-bound formatting/actions. Validate before/after visual JSON and screenshots. Presets cannot carry semantic model, DAX, bindings, page geometry, bookmarks or interaction logic. Maintain those in separate PBIR and DAX recipes. No actual PBIR export or native theme import was performed here.

## Acceptance checklist
- Local tests: unique IDs, one row per RunID and cohort/threshold, denominator reconciliation, monotone CDF, exact boundary and tie counts, mean/P90 results, browser threshold and mode switching, narrow layout, catalog search, JSON parse, ZIP preservation.
- Pending in Desktop/Service/Embedded: import theme and verify enum/property schema against actual target build, reset preserves conditional formatting/actions, rebind Deneb, test dynamic filters/no-data/tenant boundaries, data limit/performance and accessible equivalent table, export behavior. No paid product, upstream artwork or third-party code bundled.
