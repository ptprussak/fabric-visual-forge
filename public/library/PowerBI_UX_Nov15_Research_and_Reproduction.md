# Power BI UX research and reproduction — November 15, 2026

## Incremental findings

Workout Wednesday has no verified Week 46 Power BI entry as of November 15. Week 45, published November 11, is the KPI work already in our toolbox. Today's *new catalog entries* come from previously uncatalogued, not necessarily newly released, designs in Madison Giammaria's MIT-licensed Vega gallery. Existing calendar and IBCS content gets improved rather than counted twice.

### Pattern 098 — hierarchical drillable ranked bars

**Source:** https://github.com/Giammaria/Vega-Visuals — "Hierarchical Bar Chart" example, described as animated and drillable, using flat node id / parentId / label / value fields. The repository provides Vega specs and Power BI examples; license stated MIT.

**Reproduction:** Build hierarchy validation first. For a production Power BI baseline, place a native horizontal bar chart using a hierarchy with drill controls and sorting. For a cinematic alternative, use Vega signals: `activeParent`, clickable bars, a back/breadcrumb mechanism, consistent ranking, and reduced-motion option. The independent JSON starter demonstrates click-to-descend and reset-to-root, but deliberately does not claim full animated transitions, keyboard drill, or production readiness. It now includes a Vega `indata()` leaf guard, but this behavior has not been tested in Power BI Desktop. Do not turn it into a client's report without testing navigation and accessibility.

**RCM use:** primary denial reason → specific reason. The same claim cannot be duplicated across multiple primary reasons. If multi-reason membership is analytically required, choose UpSet pattern PBI-UX-089 instead. **BC use:** COA group → account. **Avoid:** forcing many-to-many payer/provider relationships into a false strict tree.

### Pattern 099 — constrained bar allocation / what-if brushing

**Source:** https://github.com/Giammaria/Vega-Visuals — "Bar Brushing" example; author describes adjusting bars toward a target. The interactive browser adaptation here uses four queues and a fixed **10-unit** budget. Formula per queue: `expected_cleared = 2 × base_productivity × sqrt(allocated_units)`. It is fictional, not a validated productivity model. It demonstrates diminishing returns, not optimization or promised recovery.

**Reproduction:** A native Power BI solution should use what-if parameters, DAX measures and a scenario table; a browser or Rayfin app can persist configurations if a secure backend is available. Dragging a Vega mark inside Deneb manipulates internal visual state; it DOES NOT write an allocation to the semantic model. The included Vega-Lite starter is intentionally a **read-only** baseline-versus-proposal bar comparison, not a fake writeback app.

**Project use:** RCM staffing among denials queues; Fabric migration delivery points. **Production requirements:** guard fixed sum, nonnegativity, versioned assumptions, scenario identity and audit trail.

### Existing PBI-UX-004 — calendar heatmap construction upgrade

**Source:** https://github.com/InsightfulAnalytics/calendar-heatmap — MIT repo. Describes a 2026-09-27 finished five-page Power BI report, shared scales across calendars, complete date-domain semantics, click/range selection, target mode, tooltips and drilling. This does **not** warrant a fresh pattern count because PBI-UX-004 already exists.

**Project use:** RCM daily charge/denial posting gaps or Fabric pipeline run volume. The critical technique: **missing data is not a genuine 0**, and comparable payers should use a shared legend domain. Local Vega range brushing is not automatically Power BI external cross-filtering; test with resolvable data identities and enabled Deneb selection.

### Existing variance patterns — benchmark two additional creators

- https://github.com/KornAlexander/PBI-IBCS-Visuals — Alexander Korn. README describes custom TypeScript pbiviz vertical/horizontal integrated variance, expected value notation, Δ / Δ%, keyboard controls and Top N + Others; features are author claims and not independently tested or certified here. License grant not verified.
- https://github.com/SteCiu01/Power-BI-Visual-Templates — Stefano Ciurlia. MIT native Power BI IBCS-style variance templates; use as an implementation comparison, not a new independent visual type.

## The comparison matrix

| Design | Native first option | Bespoke option | RCM / project utility | Duplication status | Complexity | Production caution |
|---|---|---|---|---|---|---|
| Hierarchical bars | Native drill hierarchy | Deneb Vega signal and transitions | RCM denial root causes / BC COA | Native high; Vega medium | Moderate | Drill state != cross-filter; parent-child totals |
| Capacity allocation | What-if parameters and table | Vega local brush or Rayfin stateful app | RCM staffing / Fabric delivery priorities | Native scenarios high; drag medium | High | No Power BI writeback, assumptions explicit |
| Calendar heatmap | Matrix conditional formatting | MIT Deneb calendar | Posting seasonality and pipeline gaps | Existing pattern, strong reference | Moderate | Missing ≠ zero; same scale across peers |
| Multi-tier IBCS variance | Native bar+variance | Deneb / TypeScript pbiviz | AR reconciliation, GP→BC | Existing patterns, two new feeders | Moderate-high | source/license/security/certification |

## Sources and documentation checked on November 15

- Power BI Workout Wednesday index: https://www.workout-wednesday.com/power-bi-challenges/
- Official Deneb selection docs (cross-filter disabled by default): https://deneb.guide/docs/interactivity-selection
- Microsoft October 2026 Power BI feature summary: https://learn.microsoft.com/en-us/power-bi/fundamentals/whats-new (native auto-expand field parameter hierarchy + plot area background; Skills for Fabric report skill)
- Creator gallery and code: https://github.com/Giammaria/Vega-Visuals
- Calendar implementation: https://github.com/InsightfulAnalytics/calendar-heatmap

## Verification and rights

- Synthetic hierarchy 6100 primary-denial claims; every parent reconciled to sum of immediate children.
- Allocation baseline/proposal each 10 units; projected outcomes use the same stated function.
- Generated Vega/Vega-Lite JSON and catalog pass syntactic and schema-shape checks. This is **not** proof that Power BI Deneb will render them or that cross-filtering is correct.
- Independent browser demo is local and uses no client data. Chromium interactions and layout are smoke-tested if test evidence is present.
- MIT-licensed upstream galleries are inspiration only in this package; upstream source, images and PBIX are not copied. Commercial deployment requires per-file review where license unclear.

## Next acceptance gates

1. Import the hierarchy CSV into Desktop; verify native drill totals at each level and up/back behavior.
2. Test Vega starter in Deneb 2.0, add leaf/back guard and test local click, keyboard and context menus before enabling cross-filtering.
3. Test the read-only scenario chart with exact 10-unit reconciliation and input slicers; check that no UI implies writeback.
4. Validate Service, PDF export, mobile/Embedded, RLS, screen reader/keyboard, large dataset query performance and theme contrast.
5. Store tested PBIR/PBIP artifacts and screenshots with semantic data contract and source rights in toolbox; only then mark production-ready.
