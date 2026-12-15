# Power BI Visual UX research and reproduction — November 4, 2026

## Scope / evidence

* Official Workout Wednesday Power BI challenge feed checked November 4: most recent listed challenge is **2026 Week 43 (October 28)**, already in the catalog. No unverified Week 44 claim. Source: https://www.workout-wednesday.com/power-bi-challenges/
* The three additions below are **backfills**, not November product announcements. Kerry Kolosko's article was published September 7, 2026. r42's vendor gallery is undated; the marketplace listings were inspected on November 4, 2026.
* Reproduction files are **independently authored** examples and synthetic test data. We did not extract or copy proprietary r42 visual code, charts, PBIX, screenshots or third-party assets.

## Pattern comparison

| Pattern | Visual value | Analytical precision | Replication | Preferred use | Decision |
| --- | --- | --- | --- | --- | --- |
| PBI-UX-086 — Density-preserving binned heatmap | High, visually clean concentrated hotspots | Strong **if** bin counts reconcile and zeros are correct | Native Matrix or Deneb; new Vega-Lite starter | 200M-row RCM: payment lag × charge size, provider/denial hotspots | **A**, pilot first |
| PBI-UX-087 — Centered Likert readiness bars | High, intuitive negative/neutral/positive pattern | Strong for proportions; show N and excluded answers | Deneb starter or native helper measures; certified r42 paid visual | Fabric adoption, cutover readiness, post-launch feedback | **A**, pilot |
| PBI-UX-088 — Organic polygon treemap | Very high decorative appeal | Weak for precise small shares or thresholds | r42 licensed visual for actual Voronoi; native rectangular treemap for functional equivalent | Executive payer/brand mix landing only | **C**, storytelling |

## 086 — Why default scatter is a QA hazard

Kerry Kolosko compares approximately 60,000 London collisions in Power BI native scatter versus Deneb and other options. Her September 2026 article reports default 3,500-point sampling, a configurable native limit up to 10,000, and Deneb's larger per-visual display capacity, which can carry performance risks. These are article observations, **not guaranteed limits across all future Power BI versions**. The principle is robust: when an analytical question is **how many events occupy each area of the plane**, visual sample size is not the same as event count. Reference: https://kerrykolosko.com/a-matter-of-scatter/

### Proposed reproduction

1. Use the fictional 18,000-claim sample represented as 10-day payment lag × $2,000 billed amount bins in `PowerBI_RCM_Density_Bins_Synthetic.csv`.
2. Place the fields `DaysFrom`, `DaysTo`, `AmountFrom`, `AmountTo`, `ClaimCount` into a Deneb visual and paste `PowerBI_Deneb_Binned_Density_Starter.json` as a Vega-Lite specification. The spec uses rectangles with color proportional to each bin's `ClaimCount`.
3. Compare with a native scatter of the **original row-level test data** (not included, but regenerated from the deterministic script seed if desired); note whether overplotting or sampling hides hotspots. A Native Matrix cell heatmap can provide a certified core-visual alternative.
4. Before using on RCM's multi-tenant model, preaggregate by security/tenant partition or compute bins inside the RLS-controlled query; validate bin counts under at least two distinct RLS roles. **Never** leak tenant totals through shared, pre-rendered raster images. Include missing, negative, unpaid, cancelled or reversed claims according to explicitly documented business rules.
5. Acceptance: within filter context, `SUM(ClaimCount)` equals eligible input claim count; no hidden 10,000-row detail cap; test 1M+, 200M-row upstream source performance only after aggregation. Count-mapped colors must remain consistent across comparisons.

## 087 — Readiness Likert, Deneb construction

The r42 Likert chart supports centered survey composition, normalized/absolute modes, custom metrics and small multiples. It is a **certified premium Power BI custom visual** with a free trial, then subscription. See: https://r42.ca/power-bi-visuals/likert and https://marketplace.microsoft.com/en-us/product/r42-communication.likert

This toolbox implements the analytically same **chart grammar** in independent Vega-Lite. Synthetic dataset `PowerBI_Fabric_Readiness_Likert_Synthetic.csv` stores five fictional questions, signed segment edges and original N. For each question, the five response percentages sum to ~100%. The *neutral category is emitted twice*, once for each visual half. Therefore **do not sum `ResponseCount` or `ResponsePercent` across all six plotted segments**. Aggregate the original five response categories before splitting neutral in a view/Power Query/SQL transform.

To run: create a Deneb visual, bind `Question`, `QuestionSort`, `Response`, `SegmentStart`, `SegmentEnd`, `ResponsePercent`, `ResponseCount`, `RespondentsN`. Paste `PowerBI_Deneb_Likert_Readiness_Starter.json`. Tooltip gives original N per category. If using native stacked bars, prepare independent signed-left and signed-right helper fields and test zero-centered alignment.

Acceptance: sample size by question visible or accessible; no N/A and nonresponse silently included; all response categories correctly ordered; denominator under row-level security; sorted questions use numeric sentiment index with declared meaning rather than ungrounded color ranking.

## 088 — Voronoi/Polygon Treemap source and license

r42 demonstrates six outer shapes, irregular Voronoi partitions, two hierarchy levels, small multiples, Top N + Others and selection behavior. See https://r42.ca/articles/polygon-treemap and https://r42.ca/power-bi-visuals/polygon-treemap . Microsoft Marketplace explicitly states **premium subscription after free trial** and **Power BI certified**: https://marketplace.microsoft.com/en-us/product/r42-communication.polygon-treemap

We can duplicate the **purpose** (composition and drill-down) with a native rectangular treemap, Deneb mosaics, or ranked bar chart. We cannot claim to duplicate its proprietary pixel geometry without independently implementing and licensing/validating a Voronoi tessellation engine. For payers, rank bars win on exact comparisons; the polygon composition is optional landing-page storytelling. The static catalog preview is independently drawn and schematic, not sourced from r42.

## Recommendation for RCM and Fabric projects

Priority 1: bin-count density for **payment lag × charge amount**. Use DQ/Direct Lake if appropriate, but aggregate records to query-result bins and test semantic totals, payer RLS and embedded memory. Priority 2: centered Likert to measure **Fabric migration user readiness** and training effectiveness. Priority 3: investigate paid polygon treemap only if executive presentation justifies additional licensing/maintenance cost; benchmark against native rectangular treemap and a sorted Pareto bar chart.

## Production QA gates

* Same filtered dataset, exactly documented time window and denominator across native/Deneb/HTML variants.
* Performance Analyzer + row counts + visual/data reduction limit audit on representative high-cardinality use cases.
* Verify RLS isolation under at least two customer roles; audit tooltips, exports and static/print views.
* Keyboard focus order, high-contrast mode, color-blind-safe palette, readable numeric fallback and mobile rendering.
* Capture Power BI Desktop/Service/Embedded product versions, component package/version, source license, render screenshot and the final validated PBIR/Deneb JSON. None of these runtime steps have been performed here.
