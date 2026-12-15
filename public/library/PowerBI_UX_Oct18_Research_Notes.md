# Power BI Visual UX Toolbox — incremental research, October 18, 2026

**Baseline:** 62 visual patterns, 25 technique atoms, 34 creator/teams (October 16 snapshot). **Now:** 66 patterns, 33 technique atoms, 36 creator/teams. This update deliberately avoids counting existing patterns again. New pattern IDs `PBI-UX-063`–`066`; atoms `PBI-TIP-026`–`033`.

## What's genuinely fresh vs newly incorporated?

**Fresh publication:** Workout Wednesday Week 41 (Santhanalakshmi Ponnurasan), October 14, 2026, Native Stripe Chart: https://www.workout-wednesday.com/2026-week-41-power-bi-stripe-chart-using-native-column-chart/ . It has an explicit native recipe, and a downloadable PBIX at https://github.com/datapopanalytics/WorkoutWednesdayPowerBI/blob/main/Stripe%20Chart/Stripe%20Chart%20using%20Native%20Visual.pbix . Having a creator PBIX is not proof of an open redistribution license.

**Useful earlier techniques not yet in the 62:** Bas Dohmen's August 2026 focus-plus-context forecast comparison (https://datatraining.io/blog/compare-to-forecast-line-chart-forecast-scenarios), field-parameter slicer-as-KPI and raw-metric sorting technique (https://datatraining.io/blog/field-parameters-technique), January-update dynamic Azure Maps icons with DAX/SVG color fallbacks (https://datatraining.io/blog/custom-icons-azure-map), and custom-font device/fallback guidance (https://datatraining.io/blog/custom-fonts-in-power-bi). They are newly **catalogued**, not published this week.

**Backfilled native trick:** James Stratton’s scatter-plot waffle (https://www.workout-wednesday.com/pbi-2026-w36/) uses a grid table, dynamic color measures and dynamic legend. This is a new reusable technique atom connected to the existing waffle pattern—not a duplicate new pattern count.

**New monitoring source:** Gil Raviv/DataChant's Power BI Visuals Marketplace inventory is refreshed daily and carries PBIVIZ archives and sample thumbnails: https://github.com/DataChant/PowerBI-Visuals-Marketplace . This is valuable for scouting newly launched visuals. It does **not** convey a blanket license to modify, install, run or redistribute those packages, nor Microsoft certification, nor acceptance for PHI.

## Analytical and implementation comparison

| Pattern | Analytics | Preferred path | Alternative | RCM fit | Decision |
|---|---|---|---|---|---|
| 063 Native anomaly stripe | Runs, persistence, threshold regimes; **not magnitudes** | Native constant-height column + conditional color | Deneb `rect` for rich missingness and annotated timelines | Daily denial-rate threshold monitoring across time | **A / build now** |
| 064 Focus-plus-context forecast | Actual vs low/base/high scenarios; selected difference | Native line + selected overlay + error bar connector | Deneb rule+line layers | Cash collection vs recovery forecasts | **A / build next** |
| 065 KPI selector-as-card | Navigation and current metric with semantic units | Native button slicer/field parameter | Simple slicer + nearby Card when callouts unsupported | Executive metric switching | **A / pilot** |
| 066 Azure Maps dynamic SVG icon | Position, size, direction and operational status | Azure Maps native marker layer | Deneb/Vega spatial layout or simple location table | Aggregated practice/site footprint only | **B / situational** |

**Build difficulty:** Stripe easy; KPI selector medium; forecast focus medium; Azure icon map medium plus external-service governance. The new technique atoms are independent from the visual patterns: e.g., `PBI-TIP-028` (error bars repurposed as signed difference connectors) can also support variance visuals beyond forecast reports.

## Best starting project and duplication risk

**RCM denial dashboard pilot:** Stripe + a linked line or distribution chart + native exact-value tooltip and claim-volume context. Purpose: make multi-day degradation visible without letting the colored strip itself imply numeric precision. Use agreed `≤5% green; >5%–≤10% amber; >10% red` bands **only where they match the business definition**; never average daily percentages to get a payer's aggregate rate.

**RCM cash/AR forecasting pilot:** Actual/Low/Base/High comparison. Keep source/grain/vintage metadata visible. Signed connector measures should only appear where Actual is present. A colored connector is not a confidence interval.

**Toolbox gating:** Distinguish `Can independently reconstruct`, `Recipe written`, `PBIX/PBIR imported`, `Desktop/Service tested`, and `Production-approved`. All four new patterns are currently in the first two categories only. Source screenshots, themes and PBIX files are linked, not embedded or redistributed; independent schematic previews are generated for the catalog.

## Suggestions for next research cycle

Inspect new Week 42 and Dataviz/Data Stories entries only after publication; classify by analytic comparison, implementation family (core native, native transformed, DAX-SVG, Deneb, HTML/CSS, custom), and technique atoms. For any candidate, capture **original timestamp + build settings + data contract + alternative native route + license + what user decision it supports + screenshot QA**. Prefer patterns with downloadable PBIP/PBIX plus a permissive source-code license, but do not confuse a linked download with permission to redistribute.
