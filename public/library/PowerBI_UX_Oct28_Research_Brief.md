# Power BI Visual UX Toolbox — October 28, 2026 research brief

## Executive finding

The highest-value new discovery is **Omar Arrim / ChartCraft, Aurum Jet**: an MIT-licensed, downloadable Power BI PBIP with PBIR, TMDL and synthetic data. It contains 119 native visuals (cards, slicers, buttons and images), 168 DAX measures and **no custom visuals**, while producing SVG microcharts, animated gauges, data-filtered geographic route flows, and light/dark skins. The project shows how far a native report shell can be extended, but also demonstrates the boundary: SVG is rendered as **one image**, so individual marks are not clickable or hoverable for Power BI cross-filtering.

A second source, **Lukas Reese**, published an October 26 walkthrough advocating **HTML mockup → model generation → PBIR authoring → Desktop screenshot review**. His October 9 post describes adding style references consisting of screenshots **and exact visual.json/PBIR settings** into the consolidated Microsoft `powerbi-report-cli` skill. This is relevant to making our existing toolbox agent-consumable.

## Research scope and freshness

- Source study performed October 28, 2026. Latest visible Workout Wednesday Power BI entry at the time of search: Week 42, **October 21**, so this update does not claim a brand-new Week 43 challenge.
- Four newly catalogued patterns (`PBI-UX-079`–`082`) and eight technique atoms (`PBI-TIP-053`–`060`). These entries are new **to our catalog**, not necessarily newly invented in the last three days.
- Existing catalog after update: **82 visual patterns, 60 technique atoms, 46 creators / source teams**. All pre-existing entries preserved; all four new entries carry classifications for implementation family, comparison purpose, technique class, data contract and risk.

## Comparative assessment

| Candidate | Family | Comparison intent | Reproduce? | Practical value | Project fit and caveat |
|---|---|---|---|---|---|
| Segmented static/optional animated status rail | Native + DAX/SVG | Target, operational status | **Yes** — original DAX starter in this package | **Pilot** | RCM payer follow-up completion; static + numeric label preferred; no individual SVG segment click |
| Dynamic SVG route/card | Native + DAX/SVG; Deneb alternative | Geography / flows | **Yes conceptually**, map geometry still needs implementation | Explore | Practice locations to processing hub, data feed network; no patient geocoding; beware distorted projection |
| DAX theme mode with light/dark tokens | Native + SVG + design system | View preference | **Yes**, tested upstream sample | Pilot | Branded embedded analytics, but fx does not work on every native property; full-page SVG background workaround |
| Precomposed high-resolution page background | PBIR + fixed PNG/SVG page shell | Narrative / layout | **Yes conceptually** | Pilot | Consistent client dashboard chrome; cannot move with visuals, cannot contain active text |

### Separate native, Deneb and HTML options by behavior

- **Native core:** Strongest for true data-mark selection, tooltips, chart export, and semantic accessibility. Still first choice for conventional analytical comparisons.
- **Native + DAX/SVG:** Extremely flexible for compact custom visual marks and icons; semantics come from measures but the image has no fine-grained native interaction. Strong for status strips, editorial hero layouts and small badges, weaker for dense exploration.
- **Deneb:** Better when marks must retain field-level hover, selection and rich graphical grammar. Must validate Power BI integration, RLS and export.
- **HTML Content:** Good for flexible layout and controlled styling; interaction and Power BI data selection vary by visual edition/technical choices. Review certification/tenant approvals separately.
- **Full-page background image:** Good for chrome only. A background image is not a native reporting surface. Keep values, titles, slicers and labels above it, not flattened into it.

## Technique atoms collected

`PBI-TIP-053` DAX-indexed SVG animation delays; `054` SVG URL encoding `%` before `#`; `055` DAX theme token table; `056` transparent native button slicer hitboxes; `057` projected/map extent and Bezier SVG routes; `058` 2× background chrome from layout manifest; `059` chunked Base64 images (with PII restrictions); `060` screenshot+exact PBIR pattern references for `powerbi-report-cli`.

## Reproduction/licensing and technical limits

1. Aurum Jet source repository: https://github.com/omarrim/aurum-jet, **MIT**; keep copyright. Third-party icons are **ISC**; France map includes **CC BY-SA 3.0**, Etalab Open Licence and Natural Earth/public-domain data. Do not blindly copy map assets into a commercial template; provenance needs per-file review.
2. ChartCraft's published native SVG samples are reported running in Desktop and Power BI Service. We have **not** installed or executed the sample in our environment. Every new catalog pattern is a research candidate.
3. Light/dark has hard limits: page background conditional formatting and button slicer state colors did not render dynamically in the creator's Desktop tests. Workarounds: SVG full-page card, fixed neutral states, transparent slicer over a drawn control. Theme colors defined at authoring time are not a viewer theme switch.
4. SVG image animations rerun on measure recomputation, may be caught mid-frames in screenshots and cannot expose per-shape Power BI tooltips. Static/reduced motion mode is a production requirement.
5. Base64 photo chunking may inflate model size and should never default to patient/member photographs. Do not include PHI in report design samples.

## Sources

- [Aurum Jet MIT sample](https://github.com/omarrim/aurum-jet)
- [ChartCraft: SVG staggered animation — October 24](https://chartcraft.io/blog/power-bi-staggered-svg-animation)
- [ChartCraft: light/dark mode, limits — October 24](https://chartcraft.io/blog/power-bi-light-dark-mode)
- [ChartCraft: filter responsive route SVG — October 24](https://chartcraft.io/blog/power-bi-route-map-svg)
- [ChartCraft: precomposed background — October 14](https://chartcraft.io/blog/power-bi-page-background-design)
- [ChartCraft: SVG encoding — October 14](https://chartcraft.io/blog/svg-measures-in-power-bi-cards)
- [Lukas Reese: powerbi-report-cli custom style references — October 9](https://lukasreese.com/2026/10/09/power-bi-report-cli/)
- [Lukas Reese: HTML mockup / agent report workflow — October 26](https://lukasreese.com/2026/10/26/power-bi-portfolio-project/)
- [Workout Wednesday: Power BI challenge feed](https://www.workout-wednesday.com/category/powerbi/)

## Proposed acceptance gate / next work

**First pilot**: implement `PBI-UX-079` in a fictional RCM PBIP with 12 payer rows, `Resolved Denial Rate` weighted measure and Theme Light/Dark. Test keyboard, high contrast, RLS, PDF export, row count/performance and exact SVG semantics. Capture Desktop screenshots and store `visual.json`, test data, a field contract, approved reference image and results under `patterns/PBI-UX-079/`. Then teach the authoring skill using those *validated* references, rather than cataloging only attractive browser screenshots.
