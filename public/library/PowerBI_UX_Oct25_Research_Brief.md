# Power BI Visual UX Engineering — October 25, 2026 research brief

**Delta:** 74 → 78 catalog patterns; 44 → 52 technique atoms; 40 → 44 creators/source teams. Four new-to-toolbox patterns and eight technique atoms. Only the Microsoft Gantt and other October platform items are newly released; the remaining showcase patterns were published earlier.

## Highest-value discovery — October's native Gantt changes implementation choices

Microsoft introduced a **core native Gantt in preview** in the October 2026 update, with milestones (blank End), completion fill, up to three group levels, task detail columns and zoom. For typical Fabric implementation calendars, native may now replace a custom Gantt/Deneb. It is not a universal replacement: its **1,000-row cap, one Start/End pair per bar and lack of dependency arrows/baseline overlay** matter for migration projects. Bas Dohmen and Timothy Osborn both published native examples; Osborn has a downloadable PBIX and documented limitations. Sources: https://community.fabric.microsoft.com/blog/fbc_pbiupdatesblog/power-bi-october-2026-feature-summary/5374650 ; https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-gantt ; https://datatraining.io/blog/power-bi-update-oct-2026-hot-take ; https://binexus.net/blog/power-bi-gantt-chart/

**Release accuracy:** Microsoft's October post calls conditional plot-area background and personal-bookmark column widths generally available. However, a Microsoft product-team reply confirms rollout delays; Bas's October 19 review agrees. **Do not assume these formatting controls are present in tenant builds yet.** Hierarchy-axis auto-expand with field parameters is GA. New list-slicer dropdown with explicit selection/exclusion pills is preview.

## Added visual patterns — what is being compared?

| Pattern | Compared dimensions | Preferred implementation | Native alternative | Reproduction | Best project use | Main limitation |
|---|---|---|---|---|---|---|
| PBI-UX-075 Native Gantt | Task vs time; progress vs 100% | **Native preview** | N/A; Deneb when baselines needed | High, pending Desktop validation | Fabric migration workstreams, QA schedule | Preview; 1,000 rows; one date pair per bar |
| PBI-UX-076 Skyline | Week vs task count; composition of tasks; individual IDs | **Deneb/Vega-Lite** | Native stacked column (labels limited) | Medium, independent spec included | Fabric sprints, QA workpacks, onboarding | Dense stacks make task text illegible |
| PBI-UX-077 Mekko | Category total size **and** conditional mix | Deneb; custom-visual alternative | Stacked columns + separate size bars | Medium, concept only | Payer financial exposure × denial-reason distribution | Area not suitable for precise reading |
| PBI-UX-078 Convex hull | Cohort range across two numeric variables | Deneb **Vega** (not simplistic Vega-Lite) | Native scatter without envelope | Hard, concept only | Provider/practice peer segmentation | Geometry is NOT a confidence interval |

### Side-by-side: Gantt vs Skyline vs Milestone swimlane

- **Gantt (PBI-UX-075)**: one row per task with start/end duration and progress. Answers **when and how complete?** Native now a genuine option.
- **Skyline (PBI-UX-076)**: stacked rectangles arranged by scheduled week. Answers **how many discrete workpacks hit each week and which ones?** Deneb better for unique labels/state formatting.
- **Milestone swimlane (PBI-UX-068)**: discrete lollipop event marks by project. Answers **when are checkpoints?** Deneb keeps a compact event view.

These are **complementary** rather than substitutes: schedule, work density, and milestones respectively. For multi-tenant healthcare reporting, bind only aggregated operational event metadata; do not leak tenant identifiers via illustrative/exported samples.

## New technique atoms

- **PBI-TIP-045:** Blank End date → milestone; Progress 0–1; hierarchical native Gantt.
- **PBI-TIP-046:** Planned-vs-actual slips with tooltip/columns/colored segments; do not invent native baseline features.
- **PBI-TIP-047:** Deneb `window(row_number)` groups and stacks task tiles into weekly skyline.
- **PBI-TIP-048:** Mekko: width denominators use grand total, stacked height denominators use column total.
- **PBI-TIP-049:** Convex hull computed via Vega or upstream data; never call it a statistical confidence region.
- **PBI-TIP-050:** Juliana Smith's **accessibility audit**: auto tab-order sort is positional, not guaranteed semantic. Layered card/shape hacks need keyboard review: https://data-tides.com/2026/10/21/tab-order-in-power-bi-sorted-by-position-not-logic/
- **PBI-TIP-051:** Hierarchy axis auto-expand + field parameter selections can unify native drill visuals and matrices.
- **PBI-TIP-052:** Selected-first list-slicer dropdown pills reveal excluded values, important for high-cardinality RCM selections.

## Code reuse and licensing assessment

- **Microsoft native features:** independent implementation with supported Power BI; follow preview gating and report security policies.
- **PBI-David Deneb-Showcase:** GitHub currently declares **MIT** license, so code-level reuse is generally permitted with license notices; still validate per-file content/third-party assets: https://github.com/PBI-David/Deneb-Showcase
- **Gerard Duggan's Skyline:** tutorial links JSON/PBIX, but no licensing approval assumed. We generated an **independent Deneb spec and fictional CSV**, not the author's JSON/PBIX.
- **Kurt Buhler / Data Goblins MacGuyver toolbox:** **custom NON-COMMERCIAL** license that explicitly prohibits use by for-profit organizations in their operations and commercial derivative works without written permission. Do NOT copy repo PBIP/PBIX assets into the enterprise toolbox or reproduce their particular source; it is a research-only reference until approved: https://github.com/data-goblin/powerbi-macguyver-toolbox/blob/main/LICENSE
- **Microsoft Mekko visual repo:** public source is not automatically a tenant-approved packaged visual; version/certification/security/license checks still needed. Prefer independent Deneb grammar when production risk is lower.

## Acceptance tests before promoting any recipe into a reusable PBIR component

1. Semantic contract: correct grain and totals, percentage formatting, denominator logic, empty categories, RLS, and tenant isolation.
2. Reproduction: actual Power BI Desktop build & screenshots; Service/embedded behavior; cross-highlighting and drillthrough; export.
3. Accessibility: meaningful keyboard tab order, readable typography, contrast, noncolor labels, tooltips and alternative tabular representation.
4. UX benefit: compare against baseline native bar/table for accuracy, discoverability and task-completion time. Don't keep a novelty visual if it underperforms.
5. Performance: DAX and Deneb dataset shape, cardinality, visual rendering time, 1,000-row native Gantt cap, mobile/tablet layout.
6. Governance: tenant-approved visuals; dependency/license capture; no customer data in exported SVGs or source-control fixtures.

## Files added

- `PowerBI_Deneb_Workpack_Skyline_Starter.json` — independent Vega-Lite spec using 6 fields and week-wise row-number stacking.
- `PowerBI_Fabric_Workpack_Skyline_Synthetic.csv` — **30 fictional rows** for a Fabric migration demonstration.
- Updated `PowerBI_Visual_UX_Catalog.json`, `.csv`, `.html` and renderer, with classification filters and technique atom records.

**Verification performed:** primary sources reviewed October 25, 2026; JSON and CSV structures statically checked; HTML/JS browser check to run separately. **Not performed:** Power BI Desktop/Service execution, author PBIX unpacking or redistribution, pixel-perfect artist reproduction, or custom visual certification.
