# Power BI UX research and reproduction — November 29, 2026

## Sources and provenance
- [Meagan Longoria, Week 47 beeswarm](https://www.workout-wednesday.com/pbi-2026-w47/), published November 27 in the [Power BI archive](https://www.workout-wednesday.com/power-bi-challenges/). Original challenge: 50 city grocery basket prices; Deneb/Vega chosen by author, solution available at source. Our example is a new, synthetic job-duration dataset and independently written Vega-Lite specification, not the author's code.
- [DataTraining November update walkthrough](https://datatraining.io/blog/power-bi-update-nov-2026-hot-take), November 24: Gantt formatting and native plot area fill available in November build. Gantt remains preview.
- [Haroz, Kosara, Franconeri, 2016, IEEE TVCG](https://www.computer.org/csdl/journal/tg/2016/09/07332976/13rRUyY294F): connected scatterplots can be understood at low complexity, but unfamiliar readers can misinterpret the paths. Older research, not a November feature.
- [SmartVisuals beeswarm](https://www.smartvisuals.io/visuals/beeswarm): vendor alternative; claims about capability and identity interactions are vendor-reported, not tested here. Check tenant policies and license separately.
- [Rachel Mayuga, November 2, 2026](https://www.insyte-group.com/insights/when-power-bi-looks-like-power-bi): native-first, custom visual governance and interaction testing. Apply this as an engineering principle, not a reason to forbid custom charts.

## PBI-UX-110 — beeswarm
**Question:** Do long jobs reflect a broad shift or a few tail events? Use a distribution, not average duration alone.

1. Import `PowerBI_UX_Nov29_Swarm.csv`. It has 28 fictional completed jobs per workload and no private identifiers. Hours is numeric; JobID is unique. Use a single-select Workload slicer. The starter intentionally displays one workload at a time, so overlapping groups cannot invalidate packing.
2. Add the certified Deneb visual per tenant policy and bind Workload, JobID, Hours, Offset to Values; use Don't summarize for numeric columns. Open Edit, choose Vega-Lite, and paste the raw JSON. The named dataset `dataset` is supplied by Deneb. Set the visual sufficiently large for the 600×110 plotting area plus axes/labels. Do not turn on fit-to-container stretching without checking collision geometry.
3. The independent algorithm (`PowerBI_UX_Nov29_Pack.py`) holds the real x value fixed and searches legal vertical tangent positions near previously placed points. 10 px minimum center separation, 600 px width, x domain 0–60 hours; offset scale -55 to +55 at 110 px height. Y is meaningless packing, not density or a second metric. Mean, rank and min/max labels are computed from visible rows in the JSON; tied extremes use deterministic ID order. Avoid labels on every mark. With further slicing, empty slots can remain; dynamic collision repacking would require a new implementation, e.g. Vega force with fixed x or a native application layer.
4. For a purely native fallback, use Scatter: X Hours, Y Offset, Details/Values unique JobID; disable Y labels, keep fixed x and y ranges and tiny uniform marks. Native layout and sizing may differ; verify no overlaps. For large populations, use a histogram with a documented bin width and exact counts, and an exception table; do not silently sample. For direct medians/quartiles use a box plot or table.
5. Test: counts 28 per workload, x values unchanged from source, no collision at specified geometry, correct hover values and labels; compare visible mean/min/max against DAX. Validate 0, 1, tied, out-of-range, oversized cohorts, alternate canvas sizes, filtering and cross-highlighting. Ensure RLS upstream, not in a Vega filter. Keep private identifiers out of payload. Test screen-reader/table alternatives and export.

## PBI-UX-111 — connected scatter
**Question:** Are capacity consumption and latency improving together? A plain scatter hides chronology; one time series hides the other measure's trajectory.

1. Import `PowerBI_UX_Nov29_Trajectory.csv`, eight complete months per workload, artificial measures (not derived from job-level example). One row per Workload/Month. In production compute CU-hours / completed runs × 100 and the median duration from eligible completed runs under the same window. Keep denominators and complete-period coverage. Do not average monthly medians into an overall median.
2. Single-select Workload. Deneb Values: Workload, Month, Seq, CUHoursPer100, MedianMinutes, unsummarized. Paste raw Vega-Lite JSON. The line explicitly orders by Seq (not X); label each date and encode sequence with color. Fixed scales compare cohorts fairly. Do not connect across missing months; create a path segment ID for each uninterrupted run and add to line detail; an arbitrary noncontiguous date filter also requires gap handling. Keep at most 1–2 paths and use small multiples for many entities.
3. Native baseline: two time-series line charts with a shared date axis and synchronized filters, plus a current-period scatter if needed. Use paired lines when exact month reading or familiar UX matters more than the phase shape. A path does not prove lag, causation or that utilization changes caused latency.
4. Test Jan–Aug sequence and reversal, labels, fixed scales, blank periods and sort; evaluate whether readers can correctly identify the period of greatest latency and whether the last movement improved both metrics. A/B test with native paired lines before adopting.

## Native technique — chart-level conditional plot fill
Use a native line chart for monthly SLA trends, then Format visual → Visual → Plot area background → Background color → fx (field value). Confirm on November 2026 build. One color for the entire chart, not per period; use transparent reference-band layers when per-period shading is needed. Avoid tinting every chart; retain readable contrast and status text. Illustrative DAX (adjust to actual model and agreed SLA):

```dax
SLA Status =
VAR p = [Completed Within SLA Rate]
RETURN SWITCH(TRUE(), ISBLANK(p), "No eligible jobs", p < 0.95, "Below SLA", "At or above SLA")

Plot Fill =
SWITCH([SLA Status],
    "Below SLA", "#FCE8DD",
    "At or above SLA", "#F1F8F6",
    "#F4F6F8")
```
Bind `SLA Status` to a dynamic subtitle or contextual card; ensure the rate is a ratio of eligible completed jobs, not an average of cohort ratios. Use the same filter scope for title and background. No-data must remain distinct from success. For operational charts, use a neutral default and meaningful exception tint, not decorative color alone. The UI route is documented by DataTraining; Desktop import and formatting are untested here.

## Native Gantt refinement
November preview: Columns > Totals (per-column formatting), Rows > Data labels (progress labels), manual two-level date units (month/year), top/bottom/both axes, and hierarchy indentation/caret styles. Use effort-weighted progress when meaningful; do not imply a simple task-average percentage is work completed. Gantt is not a critical-path scheduler. Native preview fallback: table with milestone dates and progress bars or existing Deneb timeline.

## Acceptance and governance
- Native first; custom only if decision tasks improve. Test the same data, filters, units, time window, resolution, and user questions.
- Compare readability, task completion, performance, interaction, security, accessibility, export, and author maintenance. Measure rather than assume visual fidelity = performance.
- Deneb certification does not validate our spec. Verify selection and data identity behavior with RLS in Desktop, Service and Embedded. No upstream code, data, artwork or proprietary PBIX bundled.
- Static JSON syntax and synthetic data/geometry plus standalone browser interactions can be checked here. Actual Power BI execution remains outstanding. Never treat the HTML prototype as PBIX.
