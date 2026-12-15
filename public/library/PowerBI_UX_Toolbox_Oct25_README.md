# Power BI UX Toolbox — October 25, 2026

This version carries forward the October 23 toolbox and expands it to **78 visual patterns**, **52 technique atoms**, and **44 creators/source teams**. It is part of the `Agentic BI Delivery / Power BI UX Toolbox` Library folder.

## What changed

- Added native Gantt in **October 2026 preview** (`PBI-UX-075`), contrasting it with the existing Deneb project timeline (`PBI-UX-008`) and milestone swimlane (`PBI-UX-068`).
- Added a per-week **workpack skyline** (`PBI-UX-076`) inspired by Gerard Duggan, plus original Deneb/Vega-Lite JSON and 30 rows of fictional migration data.
- Added a **Mekko** total-size × conditional-mix visual (`PBI-UX-077`) and a **convex-hull peer envelope** for quantitative scatterplots (`PBI-UX-078`).
- Added technique atoms `PBI-TIP-045` through `052`: native milestones, slip workarounds, Deneb row-number stacking, Mekko denominators, hull geometry, tab-order QA, parameter-expanded axes, and selected-first dropdown pills.
- Revised pattern `PBI-UX-008` to acknowledge Microsoft's native preview Gantt implementation alternative.
- Corrected comparison/technique dropdown taxonomies to include all values appearing in catalog records.
- New creator references: Gerard Duggan, Timothy Osborn, Juliana Smith, Kurt Buhler.
- **Licensing:** Data Goblins MacGuyver repo is **noncommercial**, so its files are *not* bundled or adapted; commercial use requires written permission.
- **Release status:** Plot-area conditional fill and personal bookmark column widths are marked GA in an October announcement but delayed in rollout per Microsoft comment; do not depend on them yet.

## Primary entry points

- `PowerBI_Visual_UX_Catalog.html` — filtered gallery with independent SVG schematics and searchable technique atoms.
- `PowerBI_Visual_UX_Catalog.json` — machine-readable catalog for agent skills and future PBIR authoring workflows.
- `PowerBI_Visual_UX_Patterns.csv` — all patterns in a comparison-friendly tabular file.
- `PowerBI_UX_Oct25_Research_Brief.md` — source-backed decision matrix, recreation assessment, QA criteria and vendor caveats.
- `PowerBI_Deneb_Workpack_Skyline_Starter.json` — independent Deneb/Vega-Lite draft; requires Power BI execution/validation.
- `PowerBI_Fabric_Workpack_Skyline_Synthetic.csv` — fictional data source with 30 scheduled task rows.

## Reuse gating

A source screenshot is not a production-ready component. Treat independently written Deneb specs as unverified until loaded into Desktop and Service with RLS, tooltips, keyboard navigation, rendering, scalability and export tests. Verify upstream rights for any third-party files prior to copying or embedding.

Selected references:
- https://community.fabric.microsoft.com/blog/fbc_pbiupdatesblog/power-bi-october-2026-feature-summary/5374650
- https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-gantt
- https://www.workout-wednesday.com/pbi-2025-w18/
- https://data-tides.com/2026/10/21/tab-order-in-power-bi-sorted-by-position-not-logic/
- https://github.com/data-goblin/powerbi-macguyver-toolbox/blob/main/LICENSE
