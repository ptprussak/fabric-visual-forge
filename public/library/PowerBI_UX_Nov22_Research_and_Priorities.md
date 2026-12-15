# November 22, 2026 — Power BI visual creator research

## What changed since the November 20 toolbox build?

**Freshness audit**: The live Power BI Workout Wednesday index on November 22 still lists its most recent Power BI challenge as **Week 46, November 16, 2026**, covered in our previous November 20 release. There is no verified fresh November 21–22 challenge to double count. Current work adds three older, overlooked patterns from 2025, plus six new source authors/tips: we add four *new watchlist entries* (Marjolein Opsteegh, Iwa Sanjaya, Jonathan Moeyersons, Ruben Van de Voorde), rather than four newly publishing influencers. James Stratton is already on the list. Eight new reusable techniques are precisely classified.

## New designs, exact use and comparisons

| Pattern | Source date and creator | Primary implementation | Can duplicate? | Business question | Example fit | Risk / control | Pilot |
|---|---|---|---|---|---|---|---|
| PBI-UX-103 Filter-aware quadrant bubble | Aug 3, 2025 · Marjolein Opsteegh | Native Scatter and shaded reference lines | High; no custom visual necessary | Which payers are high-risk on **both** denial rate and Days-in-AR? | Linksoft internal synthetic RCM demo, Fabric CU risk | Stable policy thresholds vs shifting cohort-relative medians; show exact numerators and sample size | A |
| PBI-UX-104 Butterfly two-cohort stage retention | Feb 6, 2025 · Iwa Sanjaya | Native signed stacked bars + optional Deneb | High, mirrored form; centered labels need careful work | Which cohort loses customers at which journey stage? | Travel bookings: NA vs AU/NZ | Cohorts have different initial sample sizes; negative is drawing only | B |
| PBI-UX-105 Centered streamgraph | Nov 27, 2025 · James Stratton (WoW W48) | Deneb Vega-Lite centered area; advanced native stacked area with disconnected DAX table is also possible | High JSON, medium production | How did mix across channels evolve throughout the year? | Travel channel bookings; Fabric CU workload mix | Zero baseline moves; visually spectacular but analytically harder than stacked area | B presentation |

## Reproduction candidates / native techniques

- **Marjolein Opsteegh:** https://www.linkedin.com/pulse/using-scatterplots-dynamic-quadrants-power-bi-marjolein-opsteegh-vssge/ — Uses two coincident vertical reference lines and a horizontal reference line to build colored regions, with invisible dynamically placed lines for quadrant name labels. She explains that filtering recalculates boundaries when DAX dynamic thresholds are used. This is a 2025 technique, not a new release.
- **Iwa Sanjaya:** https://powerbibliothek.wordpress.com/2025/02/06/building-tornado-butterfly-chart/ — Native stacked bar trick with signed left series and spacing layers, with a downloadable PBIX linked upstream; no upstream PBIX copied into this toolbox.
- **James Stratton:** https://www.workout-wednesday.com/pbi-2025-w48/ — 2025 Week 48 Power BI streamgraph challenge. Linked source intermittently timed out; the published 2025 archive/index verifies authorship, date and chart type. The original challenge uses a **native stacked-area chart and a disconnected table** to obtain the center-stacked stream. Our independent Deneb center-stack implementation is a separate, more direct reproduction, not a copy of his solution.
- **Jonathan Moeyersons:** https://www.linkedin.com/pulse/bar-charts-error-bars-overlap-jonathan-moeyersons-jxgqe — Native error-bar-plus-overlap recreation of a more complex visualization by Yuki Kakegawa; enriches existing bullet and interval chart recipes, **not** a duplicate new pattern.
- **Ruben Van de Voorde:** https://tabulareditor.com/blog/building-better-line-and-trend-charts-in-power-bi-reports — Published Apr 14, updated Aug 26 2026. Provides semantic guardrails for interpolation, aggregate mix and axis choices. We add techniques to existing time-series patterns, **not** a new count.

## Exact product comparisons

| Criterion | Quadrant: Native | Quadrant: Deneb | Butterfly: Native | Butterfly: Deneb | Streamgraph: Deneb | Stacked-area: Native |
|---|---|---|---|---|---|---|
| Data question | 2-variable segmentation | Same | Two cohort profiles | Same | Changing category volume mix | Volume and share over time |
| Style | Clear regions + bubbles | Precise geometry | Mirrored bars | Polished center alignment | Organic ribbons | Aligned baseline |
| Reproduce | High | High | High | High | High (Vega-Lite) | High but **not equivalent** |
| Native cross-filter behavior | Built in | Must explicitly configure/test | Built in | Must configure/test | Must configure/test | Built in |
| RLS | Model applies; test | Model applies; test | Model applies; test | Model applies; test | Model applies; test | Model applies; test |
| Maintainer skill | DAX+formatting | JSON+DAX | DAX+formatting | Vega-Lite | Vega-Lite | Native |
| Decision priority | **A** | B alternate | **B** | B alternate | B storytelling | **A** operational |

## Asset inventory

- `PowerBI_UX_Nov22_Three_Style_Compare_Demo.html` — interaction prototype, no external network requests and fully fictitious data. Tabs: payer filter, policy/median benchmark, shaded/plain compare; butterfly vs paired bars; centered stream vs zero-baseline.
- `PowerBI_Deneb_Nov22_Dynamic_Risk_Quadrant_Starter.json` — layered Vega-Lite rects + reference lines + circle points; domain 0–21%/0–80 days is fixture-specific. Pair with DAX dynamic threshold fields.
- `PowerBI_Deneb_Nov22_Travel_Butterfly_Starter.json` — shared symmetric x-axis, negative left placement and positive right; data tooltips remain positive.
- `PowerBI_Deneb_Nov22_Centered_Streamgraph_Starter.json` — area + center stacking and channel order.
- 3 synthetic CSVs and `PowerBI_UX_Nov22_Native_Design_Recipes.md` — data contracts, native DAX/formatting and Power BI validation gates.
- Cumulative 2026-11-22 ZIP retains 2026-11-20's 131 files plus these materials; no previous research discarded.

## Licensing / quality bar

Independent HTML, Deneb JSON and synthetic data only. No third-party screenshots, sample PBIX, copyrighted image assets or proprietary template JSON bundled. External visual ideas are referenced and reimplemented separately. Verify upstream PBIX licenses if the team elects to use them. No design can be marked Power BI Desktop/Service validated until the actual .pbix is imported, tested on real data, accessibility reviewed and RLS/Embedded behavior verified. This run has not done those tasks.
