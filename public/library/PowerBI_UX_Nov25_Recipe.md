# Power BI UX toolbox | November 25, 2026

## 106 — Signed convergence ribbons (cross-platform adaptation)
Source: [Yoshi Arakawa, Tableau Workout Wednesday, Nov 24](https://www.workout-wednesday.com/2026w47tab/). The original uses opposing gains/loss bands that cancel and converge to net profit. Our horizontal small-multiple adaptation is not a pixel-identical port. The geometry is original, no source workbook bundled.

**Data:** Import `PowerBI_UX_Nov25_Entries.csv` as `Entries`, with unique EntryID, Unit, Region, Status, signed AmountK (one currency, $ thousands). The synthetic demo includes positive, negative and exactly zero net units. In a real dataset classify signed entries at the business-defined grain; returns, reversals and loss treatment need explicit policy. Do not classify the sign of an already-netted measure.

Native comparison measures:
```dax
Gross Gains K = SUMX(Entries, MAX(Entries[AmountK], 0))
Gross Loss K = SUMX(Entries, MAX(-Entries[AmountK], 0))
Net K = SUM(Entries[AmountK])
Loss Signed K = -[Gross Loss K]
Cancellation K = MIN([Gross Gains K], [Gross Loss K])
```
Create a clustered bar chart with Unit and Gains/Loss Signed on a shared zero-based signed scale; add Net K in tooltip and a numeric matrix with all three values. A waterfall is an alternative when the question is sequential reconciliation, not simultaneous offsetting exposure.

Deneb: insert certified Deneb if permitted, add EntryID, Unit, AmountK (all don't summarize); use Vega-Lite and paste `PowerBI_Deneb_Nov25_Signed_Convergence_Starter.json` into the specification editor. Region is a page slicer. If dataset is larger than the visual row limit, aggregate positive and negative amounts separately in the model and revise the transforms to sum those fields; never use sampled entries for financial totals. The supplied spec sums positives and absolute negatives after filtering, then subtracts the matched cancellation from both bands along nine conceptual positions. It draws the gain above and loss below the zero baseline, not a literal flow. Only the uncancelled side remains at the net endpoint. Browser demo is an independent SVG implementation, not a Deneb render.

Tests: North / Services = 150 - 90 = 60; Travel = 105 - 130 = -25; Support = 55 - 55 = 0. South / Services = 120 - 35 = 85; Travel = 60 - 40 = 20; Support = 40 - 60 = -20. All = 530 - 410 = 120. Check native matrix vs Deneb after slicing, filter to one unit, test all positive/all negative, exact zero, no rows, large and small values, stable shared scale, locale, accessibility, row limit and export. No cross-filtering behavior is implemented in the starter. Best use: internal Linksoft demo, BC reconciliation or Travel tour margin.

## 107 — Visual-local exception table (native preview)
Sources: [Microsoft November 2026 release](https://learn.microsoft.com/en-us/power-bi/fundamentals/whats-new), [action button documentation](https://learn.microsoft.com/power-bi/visuals/power-bi-visualizations-action-buttons).

Add a native table with EntryID, Unit, Status, AmountK. Add Region as a page-level slicer. Add Status to Filters on this visual; ensure it is editable. Select table > Format visual > General > Action buttons; enable and place within title. Add a caption “Local status filter affects this table only.” Use reader mode to change Status to Exception. Adjacent KPI Net K must not change; the table rows and local total should change. Count excludes page/report/slicer filters. Locked/hidden filters cannot be edited. Preview only, not a security control. Fallback: classic Filters pane or a dedicated status slicer with Edit interactions disabled for all non-table visuals. Test filter count, persistence, accessibility and Embedded behavior.

## Enrichment — Bas Dohmen rich dropdown (GA)
[October 26 tutorial](https://datatraining.io/blog/list-slicer-with-dropdown-option-in-power-bi) was written while dropdown was in preview; the [November update](https://learn.microsoft.com/en-us/power-bi/fundamentals/whats-new) now lists it GA. Use native List slicer > Values = Unit or Region; enable dropdown, set independent drawer dimensions, configure multi-line selection pills and Show selected first, use conditional formatting and images when useful. See [List slicer documentation](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-list-slicer). Validate inclusion vs exclusion pills, hidden selection persistence, overflow, search, keyboard navigation and image hosting. For a single field this can replace a bookmark-based overlay; multi-control drawers still have a use. Use Apply all slicers if batching queries is helpful, but measure actual queries and CU cost; no savings assumed.

## Deployment ranking
1. GA rich dropdown — first native production candidate; build in Linksoft demo with realistic long lists.
2. Visual-local filter — pilot; preserve GA fallback.
3. Signed convergence — executive explanation, native diverging bars + exact matrix for operational decisions.

All figures are fictional. No actual PBIX produced or tested in Desktop, Service or Embedded. Validate imported data, DAX and Vega-Lite in the target environment before promotion. No creator artwork or proprietary code redistributed.
