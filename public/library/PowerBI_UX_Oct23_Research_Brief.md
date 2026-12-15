# Power BI UX Visual Engineering — October 23, 2026 research brief

**Delta:** 71 → 74 analytical patterns; 39 → 44 technique atoms; 39 → 40 creators/source teams.

**Publication dates:** No new Workout Wednesday Power BI challenge after Week 42 (published Oct 21, 2026) appeared in today's checked source listing: https://www.workout-wednesday.com/power-bi-challenges/. Today's *new-to-our-toolbox* patterns draw from 2025–2026 tutorials, not three newly published charts.

| New pattern | Analytical intent | Preferred implementation | Reproduction | Risk / substitute | RCM use |
|---|---|---|---|---|---|
| PBI-UX-072 Native SVG coverage map via button slicers | Exception/status + selection | Native transformed + DAX SVG | Concept + independent SVG DAX starter | Button-slicer image behavior requires Desktop/Service proof; fallback Matrix image | Payer × stage status, with metrics visible during filtering |
| PBI-UX-073 Native box/whisker from error bars | Distribution vs peers | Core clustered columns + DAX percentiles | Creator step-by-step + independent recipe | Tooltip hit targets, many-row percentile performance; alternative Deneb/raincloud | Payment-lag IQR vs median by payer, volume-aware |
| PBI-UX-074 Circular month × year seasonality heatmap | Seasonal trend | Deneb/Vega-Lite arc | Independent spec and synthetic data | Polar chart harder to compare precisely; alternative rectangular heatmap | Month-of-year denial spikes over five years |

## Creator evaluations

**Lazaros Viastikopoulos / Metis BI — new watchlist entry.** Native-first architecture argues for minimal dependency; original shows Coverage Map built from SVG image measures inside a Button Slicer. Published June 22, 2026. Source: https://www.metisbi.co.uk/blog/choosing-the-right-visual-in-power-bi-native-custom-visuals-svg-and-html. Our independent DAX is a recipe; whether button slicer truly supports image URL measures as modeled needs confirmation before claiming production readiness.

**Daniel Marsh-Patrick — now two extra reusable compositions.** Source-native box plot: https://www.workout-wednesday.com/pbi-2025-w24/. Polar calendar seasonal heatmap: https://www.workout-wednesday.com/pbi-2025-w33/. Both link downloadable creator solutions, but we link upstream instead of redistributing them. The core box plot is particularly important for our no-custom-visual governance path; it aggregates millions of rows in the model to a few visual marks.

**Bas Dohmen — governance method, not a new visual.** His October 20 note emphasizes explicit measures, date table, star schema, filter context, organizational theme as prerequisites for consistent reporting. Source: https://datatraining.io/blog/core-concepts-every-power-bi-developer-must-know. Microsoft's documentation still labels organizational themes **preview** (admin-only configuration): https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-organizational-themes.

**Deneb – new technique atom, not a duplicate chart.** Sentence-tooltip placeholders are resolved only when relevant fields are emitted to Power BI in the hovered mark tooltip datum. The tooltip template is a Power BI visual property, not carried by a Deneb spec. Source: https://deneb.guide/blog/sentence-tooltips. For future generation of a PBIR visual instance: https://deneb.guide/docs/pbir-guide.

## Prioritization for RCM

**Build first: native box plots.** Average payment lag can hide long tails. Test Q1/Q3 and actual sample whiskers by payer/provider, with claim count and outlier count. Compute quartiles per relevant grain and ensure paid claim definition. Large-Fact query latency is the top risk.

**Pilot second: native SVG coverage selector.** Could replace static slicer boxes with live quality/status and support decisions during selection, but test SVG dynamic rendering and accessibility. Use Matrix DAX SVG if slicer limitations defeat it.

**Use selectively: radial heatmap.** Editorial/executive seasonality; keep standard calendar heatmap nearby for precise comparison or high-stakes operational decisions. Color alone must never be the sole coding.

## Implementation status and IP

Independent recipes/spec/source references only; no downloaded creator source or original graphics. No execution in Desktop/Service, so no PBIX/PBIR certified as working. JSON, CSV and HTML pass structural checks only. Company/customer RLS, export and subscription tests remain necessary.
