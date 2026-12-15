# Power BI UX Toolbox — October 21, 2026 research update

## What is new

The catalog evolves from 66 to **71 reusable patterns**, 33 to **39 technique atoms**, and 36 to **39 creator/source references**. The guiding distinction remains *analytical question* vs *implementation surface* vs *construction trick*.

| ID | New technique/pattern | Native vs Deneb/HTML | Best use in projects | Reproduce? | Production fit |
|---|---|---|---|---|---|
| PBI-UX-067 | Contextual explanatory info overlay | Native transformed: buttons + selected-visual bookmarks | KPI definitions, denominator notes and policy context | Yes, native DIY | A |
| PBI-UX-068 | Multi-project milestone swimlane | Deneb Vega-Lite / Vega | Fabric migration milestones, releases and QA gates | Yes, independent starter included | B |
| PBI-UX-069 | Focused peer-ranking trajectories | Native transformed or Deneb | Provider/payer rank changes with one peer spotlighted | Yes, limited bookmark approach; Deneb scales better | A |
| PBI-UX-070 | Target thermometer | Deneb Vega | Presentation-only single-goal progress | Yes, creator full recipe available | C |
| PBI-UX-071 | Glassmorphic style | Native shapes/images; optionally HTML CSS | Executive presentation title screens | Appearance only; imagery must be original | C |

## Practical design decisions

**Information overlays vs tooltips.** Essential content such as formula definitions, denominators, thresholds and a control's state should be accessible through a labeled in-report help affordance, not solely on hover. Microsoft reports that report-page tooltips cannot be interacted with and are not screen-reader accessible when hovered. For bookmarks, use `Selected visuals`, enable `Display`, disable `Data` for explanation toggles, and verify that slicer/filter state remains unchanged. Keep a close action and keyboard navigation.

**Milestone swimlanes vs Gantts.** Use milestones for *when decision gates happened* and Gantts for *how long tasks take*. The independently authored layered Vega-Lite starter uses a `dataset` named source and expects `ProjectName`, `MilestoneName`, `MilestoneDate`, `Stage`. It has not been imported into Deneb. Vega/PBI timestamp semantics should be checked in multiple locales and timezones; dates arriving with midnight UTC can shift calendar-day labeling.

**Focused ranking.** Maintain the full comparator context (faint peers) while highlighting one payer/provider; do not change underlying ranks as if other peers vanished. With hundreds of choices, prefer Deneb conditional encoding over hundreds of bookmark states. Verify tied ranks and denominators.

**Thermometer vs bullet.** Prefer a bullet chart/matrix for compact, precise multi-entity comparison. A thermometer is a narrative metaphor and should never be used for a measure where lower is better, such as denial rate. For over-target results keep fill bounded but show true >100% numerically.

**Glass.** Classify as *visual styling* rather than an analytical comparison technique. Contrast is the governing design constraint; evaluate 4.5:1 text contrast, keyboard focus, accessible alt text, flat-fallback colors and image export.

## Source evidence

- W42 native bookmark overlay PBIX/community: https://community.fabric.microsoft.com/discussions/datastoriesgallery/workout-wednesday-2026-week-42--power-bi-overlay-information-with-bookmarks/5374495
- Microsoft report bookmarks: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-bookmarks
- John Dalesandro timeline (Oct 9, 2026), complete Vega instructions: https://johndalesandro.com/blog/build-a-power-bi-timeline-visual-with-deneb-and-vega/
- John Dalesandro progress thermometer (Oct 16, 2026), complete Vega recipe: https://johndalesandro.com/blog/build-a-power-bi-progress-thermometer-with-deneb-and-vega/
- John Dalesandro native clickable Cards (2024): https://johndalesandro.com/blog/power-bi-filter-using-card-visualizations-and-bookmarks/
- Dmitri Spiropoulos 2025 style experiment: https://medium.com/design-bootcamp/everything-is-glass-now-bringing-this-2020s-ux-trend-into-power-bi-ce1c045eaa0a
- Microsoft report accessibility checklist: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-accessibility-creating-reports
- Microsoft report tooltip limitations: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-tooltips

## Test / licensing honesty

*Evidence:* linked author tutorial/PBIX/community posts and independent starter specification review. *Not performed:* Power BI Desktop/PBIP installation, semantic model binding, 500-customer RLS testing, custom-visual approvals, Service rendering/export, PowerPoint/PDF, mobile rendering, screen readers, comparative performance. Original external PBIX, article illustrations, fonts, artwork, or unlicensed code are not redistributed in this package. Avoid assuming an example PBIX implies redistribution rights.

## Acceptance gates for implementation

1. Validate the measure's numerator, denominator, threshold direction and allowed context.
2. Confirm visual renders with correct field contract after sorting, filtering and RLS.
3. Test export, keyboard/screen reader accessibility, alt text and text contrast.
4. Measure performance in Desktop Performance Analyzer and deployed Service.
5. Review security approval/tenant settings, license conditions and mobile layout.
