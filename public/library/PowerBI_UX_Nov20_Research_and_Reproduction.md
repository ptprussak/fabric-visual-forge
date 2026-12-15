# November 20, 2026 — Power BI UX creator research & classification

## Newly verifiable publications

- **Nov 16 — [Workout Wednesday Week 46](https://www.workout-wednesday.com/2026-week-46-power-bi-one-bar-two-stories-the-total-and-the-trend/), Santhanalakshmi Ponnurasan.** Native label Detail + Value with optional single-line or multi-line layout; DAX direction/text; field-value color; publicly linked sample and solution. The 2026 Week 46 *Tableau* clustered-bar challenge (Nov 17) is a different post; do not conflate.
- **Nov 19 — [Power BI Card Visual Trend Charts](https://binexus.net/blog/power-bi-card-trend-charts/), Timothy Osborn / BiNexus.** Six practical variations: LY comparison, columns, line with visible axis, bars by category, map micro-summary, repeated category cards; MIT-covered fictional PBIX/data linked to [GitHub](https://github.com/InsightfulAnalytics/PBI-Files). Creator used prerelease feature gates in the October Desktop version; reported missing bar labels and truncation, so this is a pilot reference, not Microsoft validation.
- **Nov 17 — [Microsoft November 2026 feature summary](https://mwpro.co.uk/blog/2026/11/17/power-bi-november-2026-feature-summary/).** Card Trend axis is **preview** and style presets are **GA**; platform discovery already entered November 18, so **no double count**.
- **Upcoming November 27 — [Karin Szilágyi session comparing SVG, HTML and Deneb](https://www.meetup.com/azdata-aicommunity/events/315837557/)**. It is a scheduled session, not something attended or reviewed; track as a possible future source only.

## Research method & novelty

The catalog through Nov18 had 100 visual patterns, 106 technique atoms, 54 creators/teams. Both current people were **already watched**, so count does not change. Add two distinct analytical compositions: native per-bar dual-story labels and multi-category cohort trend cards; the underlying native trend-axis feature is not newly counted. Add five low-level implementation atoms. Count after update: **102 patterns / 111 technique atoms / 54 creators**.

## Comparative production decisions

1. RCM: **native Value + Detail columns** for collections and denial rates (first build), ensuring collection change is percent and denial change is percentage points with opposite sentiment logic. Same metrics in a plain native column chart as a readability control.
2. RCM: **cohort trend Card** for payer/pod mini-trends (preview test). Use GA Card + small-multiple line as production fallback; do not confuse auto-scale comparisons.
3. Travel: for 3–5 source markets, compare booking trend microcards; label per-month pace vs matched previous-year season. For many markets, a ranked bar remains more legible.
4. Dynamics GP→BC: use native bar detail for account groups with actual vs target variance, correctly labeled comparator; avoid conflating cumulative and period totals.
5. Fabric operations: cohort card for refresh/success KPIs by workspace; prefer heatmaps for many workspaces or exception lists for problems.

## Status, provenance and rights

- All authored datasets and Vega-Lite recipe are independent and use fictional values. **No** creator screenshots, sample PBIX, or external code were copied into the ZIP; links and attribution supplied.
- Cumulative ZIP inherited from user-visible Nov18 toolbox (123 files), modified native catalog JSON/HTML and adds guide, dataset, Vega starter, demo and manifest.
- Automated local syntax/reconciliation and browser interactions can validate our own files. **Power BI Desktop, Service and Embedded import, mobile rendering, RLS, performance and screen-reader acceptance remain untested.**
