# Power BI UX Toolbox · November 11, 2026 research and reproduction

## Verified fresh source

- **November 11, 2026** — Robbin Vernooij, Workout Wednesday 2026 **Week 45: Big Numbers and Key Point Indicators**, https://www.workout-wednesday.com/pbi-2026-w45/ . The challenge has a public starter report and solution link. It explicitly asks for CY/PY cards, MTD-vs-same-period-last-year KPI presentations, a running-total CY/PY view, a mix of Card/KPI/area/bar and color changes controlled by DAX. We **did not** copy the PBIX, video, screenshot or models into this package.
- Microsoft Learn, **GA Card visual**, https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-card . The product documentation describes reference labels, collage layouts, multiple cards within one visual, category sections, fixed-size behavior and an opportunity for lower visual/query overhead. The documentation was checked today; this is **not** a claim that those features were newly released today.
- Creator has already been included in the existing watchlist; no duplicate creator was counted.

## Incremental catalog decisions

The prior November 8 catalog contained **93 patterns / 85 technique atoms / 50 creators**. Add **PBI-UX-094** (matched-window, polarity-aware KPI mosaic), **PBI-UX-095** (matched-day cumulative performance gap) and **PBI-TIP-086…090**. New cumulative counts: **95 / 90 / 50**.

These differ from earlier patterns: #002 is a generic hero KPI, #005 is a generic period-focus band; #094 requires **equal elapsed-period denominators and different favorable directions**, while #095 requires **aligned cumulative trajectories and a signed, visually explicit gap**. We avoid inventing a pattern per card variant.

## Visual comparison

| Style | Visual fidelity | Analytical accuracy | Maintainability | Project fit | Decision |
|---|---|---|---|---|---|
| Plain single-value Cards | High baseline, little context | Can conceal incomplete comparisons / polarity | Excellent | Ad-hoc metrics, diagnostic pages | Fallback |
| GA native Card **with reference label/collage** | Strong, clean and responsive | High if backed by matched-window DAX | High | RCM embedded executive and payer scorecards | **Default** |
| Overlaid native Cards + KPI/shape/chart | Very high flexibility | High only if semantics are tested | Medium; many visual objects | Special layouts, executive demos | Use selectively |
| Deneb hand-built KPI grid | High, exact geometry | High if the data contract correct | Medium/low | Repeated compact panels with inaccessible native geometry | Only when needed |
| Native paired cumulative line | Functional and accessible baseline | High with identical date coverage | High | Cash collections trend and cutover QA | **Default** |
| Deneb cumulative gap-area overlay | Very expressive for divergence | Good; cumulative can still obscure daily variation | Medium | Investigation of widening cash/claim-processing gap | **Pilot** |

## Reproduction status and acceptance gates

**Available now**: a stand-alone browser prototype for two card styles plus a cumulative plot; reproducible synthetic daily data with cross-year aligned KPI summary; independently created Vega-Lite gap-chart starter; DAX measures and expected outcome QA cases. CSV values are fictional. Browser behaviors are not Power BI visuals. Data reconciliation verifies cumulative gap equals current minus prior and rate percent-points are recalculated from denominators.

**Still required**: Execute the DAX in the intended Synapse/AAS or Fabric semantic model; verify multi-card performance and report layout under actual RCM customer RLS, Direct Lake/DirectQuery/LiveConnection where applicable; test Deneb in Desktop and Service; mobile and screen reader; PNG/PDF/PowerPoint export; customer embedded interactions and visual selection; no PII disclosure; holiday calendars, leap-year and as-of stamping.

### Specific RCM question mapping

- **Payment lag**: lower is favorable; a paired median/percentile comparison is often preferable to mean; avoid mixing date-of-service and cash posting-date.
- **Denial Rate**: smaller better, but calculate from eligible denied/total claims (by a documented event date, with duplicates/reversals handled), not a simple mean of daily percentages.
- **Net Collection Rate**: higher typically favorable, but negative AR, credit and adjustment treatment need agreed policy and reconciliation first; only then add polarity coloring.
- **Payer cash collections**: use DOP/posting semantics, show lag and data completeness, and compare same elapsed calendar or business days. A late feed can make a visual falsely look unfavorable.
- **GP → Business Central**: adapt the cumulative gap plot to matched cutover opening/closing AR balances; for reconciliation differences, zero is target, so color **absolute variance to zero**, not simply higher/lower.

## Development and rights

The entire package is cumulative from the previous November 8 toolbox ZIP, plus independent new files; no upstream proprietary content newly bundled. Source references are URLs. Treat the Deneb JSON as a **starter**, not an executed or certified Power BI component. Run JSON schema checks and real Power BI validations before using it for a client.
