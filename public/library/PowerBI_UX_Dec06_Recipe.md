# December 6, 2026 — Seasonal demand and compact reference comparisons

## Research and provenance
- Nova Silva [Cycle Plot guide](https://visuals.novasilva.com/kb/introduction-cycle-plot), created February 11, 2021; updated July 4, 2023. Seasonal subseries plot traces the same season across years, with a local mean/median and shared scale. Not a new December release.
- Nova Silva [Lipstick Bar Chart](https://visuals.novasilva.com/shop/lbc), foreground primary and background reference. Commercial visual; verify separate licensing if using the vendor implementation.
- Gerard Duggan [Overlaps, Bullets and Target Charts](https://www.youtube.com/watch?v=WtAjCSjAISM), November 5, 2023. Demonstrates native visual transformation with DAX and error bars. This is a linked reference, not a copied tutorial or an independently verified exact native format.
- [Microsoft visual point limits](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-data-points) and [Kerry Kolosko's scatter analysis](https://kerrykolosko.com/a-matter-of-scatter/) reinforce grain/coverage checks. The archive's latest Power BI challenge is December 2, previously covered.

## Import and field contract
Import PowerBI_UX_Dec06_Bookings.csv into a table named Bookings. Set Market and Month to text; Year and MonthNo to whole number (do not summarize); Actual and Plan to whole number. Sort Month by MonthNo. Data is fictional, 96 rows = two markets × four complete years × 12 months. Use a single-select market slicer. For the nested bar chart also single-select one Year (2025 in the demo); for the cycle plot leave all four years selected. Set interaction scope so the year slicer does not filter the cycle plot. In production use a proper date dimension with year-month key, correct fiscal period ordering and a complete-period measure.

```dax
Actual Bookings = SUM(Bookings[Actual])
Plan Bookings = SUM(Bookings[Plan])
Booking Gap = [Actual Bookings] - [Plan Bookings]
Booking Gap % = DIVIDE([Booking Gap], [Plan Bookings])
```
The dataset has exactly one row per selected market, year and month; use these measures if grouping at a higher grain. Missing months are not zero without business evidence. Plan=0 makes % gap blank. For cost, lower can be better; never reuse booking favorability unmodified. Do not average rates across unequal populations; for pooled rates use summed numerator / summed denominator.

## PBI-UX-115: cycle plot
Native first: line chart with Year on X, Actual Bookings on Y, Month as small multiples (sort chronological). Shared Y axis, full comparable years, no connections across panels. Use a native chart-level reference line only if it actually evaluates locally per pane in your build; otherwise omit it or use an explicit seasonal reference measure. Native small multiples are the simpler first implementation, not a guarantee of identical geometry. Conventional chronological line remains useful for uninterrupted month-to-month changes.

Deneb: add Market (filtered to one), Year, Month and Actual fields; exact field display names must match spec. Paste PowerBI_Deneb_Dec06_Cycle.json as a Vega-Lite specification. Four columns of month panels; line points are ordered by Year; rule aggregates mean Actual within each facet. This is a fixed-size starter (allow sufficient visual width, adjust panel sizes or use fewer month facets for mobile). The mean includes all selected complete years. No claim of native Power BI selection or cross-filter behavior; configure/test it separately. To handle missing years with breaks instead of bridging, materialize the full calendar with nulls and validate line behavior.

## PBI-UX-116: actual-reference nested bars
Native baseline: clustered horizontal bars showing Actual Bookings and Plan Bookings, Month as Y, axis starts at zero. Native transformed candidate: consult Gerard's linked error-bar tutorial, test a wide reference interval with lower bound 0 / upper bound [Plan Bookings] (absolute bounds) against the narrower actual bar; format neutral background and test layer order. If the native error bar overlays the wrong layer, cannot be set wide enough, or suppresses the axis/labels, use Deneb or retain the clustered chart. Do not claim exact native duplication until Desktop verification.

Deneb: add Market, Year, Month, Actual, Plan (single market and year). Paste PowerBI_Deneb_Dec06_Nested_Bars.json into a Vega-Lite spec. Wide plan then narrow actual, shared zero-based quantitative scale, exact values and signed gap in tooltip. Browser demo additionally labels both values plus gap; in report, provide visible labels or adjacent table as well as tooltip for accessibility. The design is intended for nonnegative comparable quantities. For signed net financials use diverging bars instead.

## Acceptance checklist
1. For each market/year compare SUM(Actual) and SUM(Plan) to source; 12 unique months; no duplicate grain or unintentional cross-year pooling.
2. For each month ensure local reference = arithmetic mean of the four complete yearly values. Verify that the shared axis stays consistent across months. July/August are deliberately declining in the sample despite gains in other months.
3. For each month ensure gap = actual minus plan, both bars start at zero, both values remain readable when actual > plan, actual = plan, and plan > actual. Test zero plan and missing data as extra fixtures.
4. Check RLS across markets, Power BI Desktop/Service/Embedded visual output, cross-selection, export, mobile, keyboard navigation and text alternatives. No client deployments made. Run performance analyzer and measure render/interaction durations on production-like row counts. Data-point limits are visual specific; do not treat samples as full counts.
5. Independent offline sample is not a PBIX or PBIR package. Source visuals are not redistributed; source links are attribution only. Deneb specs are editable starters, not certified production-ready report components.

## Project recommendations
Travel: cycle plot for bookings by market and month, native baseline for management; use nested bars for current-year bookings vs target. Business Central: same-season invoices by month or posting weekday; reference bars for nonnegative expenses with adverse-over-budget semantics. Fabric: weekday-by-week subseries for capacity consumption and reference bars for CU usage vs allocation. Agent evaluation: compare cost vs budget by task class; cycle plot only where a meaningful recurring cycle exists.
