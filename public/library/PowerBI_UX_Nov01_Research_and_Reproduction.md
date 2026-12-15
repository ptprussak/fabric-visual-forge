# Power BI UX research & reproduction — November 1, 2026

## Freshness check

Checked November 1, 2026: the latest **Power BI** Workout Wednesday challenge visible is **2026 Week 43**, published **October 28**; October 29 challenge is Tableau, not Power BI. Bas Dohmen's publicly indexed blog has no newer Power BI visual-style tutorial after the October 26 list-slicer walkthrough covered in the Oct 30 toolbox. **This update is a historical discovery/backfill, not a newly announced 2026 feature.**

- Current WoW chronology: https://www.workout-wednesday.com/category/powerbi/
- Bas tutorial chronology: https://datatraining.io/blog/

## PBI-UX-084 — Hover-focus comparison (Eszter Kovacs)

**Source:** Workout Wednesday W23 2025: https://www.workout-wednesday.com/pbi-2025-w23/

**Original design:** Hover highlight in a Deneb grouped bar or scatter, with multi-measure tooltips and segment/year filters. Original exercise provides a solution file. Our included starter is independently written, and is **not a copy of the source PBIX**.

**Why it matters:** Rather than discarding all peers via filtering, dim context while spotlighting one payer/provider. The axes must stay fixed so position remains comparable. A local `mouseover` selection is just a visualization state; Deneb cross-filtering to other Power BI visuals is independent and **disabled by default**. Even when enabled, identity/aggregate transformations affect resolution; simple mode keeps `__selected__` as `on` / `off` / `neutral`. Deneb docs: https://deneb.guide/docs/interactivity-selection . See https://deneb.guide/docs/interactivity-tooltips for tooltip row context.

**Our starter:** `PowerBI_Deneb_Hover_Spotlight_Starter.json` + `PowerBI_Hover_Spotlight_Synthetic.csv`.

**Field contract:** `Payer` (unique category), `DenialRatePct` (**percentage points**; e.g. 8.4 means 8.4%), `AvgDaysAR`, `ClaimVolume`, `DeniedClaims`. Source data **fictional**. For production, include a period and claims denominator and define the exact denominator for each payer; avoid treating paid claims as submitted claims. Include claim volume because denominator size affects stability.

**Reproduction steps:**

1. Create Power BI table from CSV or a curated aggregate semantic-model table at one payer × reporting period grain (one row per payer in the prototype).
2. Insert Deneb; add the five fields to the visual data well. Paste `PowerBI_Deneb_Hover_Spotlight_Starter.json` in a Vega-Lite spec.
3. Verify initial (no-hover) state keeps all points visible; hovering a payer dims other points, gives a distinct focus color and label, and shows payer/metrics/denominator in tooltip.
4. Add a native payer slicer or table for touch, keyboard and persistent selection. Keep hover as a supplement, not the only way to find values.
5. Optionally enable Deneb cross-filtering in the editor and add `__selected__`-driven opacity; do this in a *separate tested variant* as local hover state and click-driven report state are different concepts.
6. Test Desktop, Service, Embedded, mobile/touch, RLS, keyboard accessibility, report-page tooltip, performance with realistic payer cardinality and export to PDF/PPT.

**Compare implementations:**

| Option | Hover emphasis | Power BI cross-filter | Governance | Best for |
| --- | --- | --- | --- | --- |
| Native scatter + native slicer | Generally limited hover styling | Straightforward native selection | Strongest | Core operations and accessible filter UX |
| Deneb Vega-Lite | Highly customizable with local hover params | Possible when enabled + identity preserved, not automatic | Certified visual; spec still needs QA | Dense analytical peer views |
| HTML/SVG | Fully custom browser effect | Depends on host visual; often no native propagation | Extra trust/runtime review | Non-core branded demonstrators |

**Production decision:** Priority A (pilot). Prefer Deneb only if user testing shows that local hover reduces time to identify peers/outliers; otherwise use native scatter, selected-payer slicer and a table.

## PBI-UX-085 — Rotatable Vega globe (Ying Fu)

**Sources:** Workout Wednesday W04 2025: https://www.workout-wednesday.com/pbi-2025-w04/ ; https://github.com/Flynnxx1/Deneb-Vega-Showcase . Source repository reports MIT license. Original project credits a prior D3 visual by Caleb Diehl based on AP/UN data. **License of repository code does not automatically cover map boundary tiles, external data, or third-party designs.**

**How it works:** A Vega geographic projection on a sphere, stateful rotation controls, projected country geometry and directional marks for aggregated migration/flow. The 2025 challenge notes an approximately 45,000-line specification, reflecting embedded geography. Independent reports identify external URL blocking inside Power BI visuals as one reason to embed TopoJSON. We have not reproduced the actual globe in Power BI.

**Can we duplicate?** Technically plausible, source code available for learning, but complex, with substantial spec and asset QA. Before adaptation, simplify boundary geometries, verify licenses for every embedded geometry/data asset, and make sure there are no external network or browser-policy assumptions.

**Best projects:** Travel Family global travel markets / tour country flow as an optional executive narrative. Not a useful default for RCM. A 2D origin-to-destination matrix, line map or bar chart is more legible for analytical questions. Avoid individual traveler data.

**Production decision:** Priority C — storytelling only. Make 2D exact-value view and accessible alternative mandatory. No starter spec is shipped because a fake flat map would be misrepresented as a rotatable globe and a large source bundle would need its own rights/QA review.

## New technique atoms

- **TIP-065**: Vega-Lite hover selection / conditional opacity / stable scale.
- **TIP-066**: Deneb local interaction versus Power BI cross-filtering; enable identity resolution explicitly.
- **TIP-067**: TopoJSON simplification and approved geometry bundling for restricted host sandboxes.
- **TIP-068**: 3D narrative paired with precise, accessible 2D fallback.

## Acceptance gates

| Gate | Hover focus | Rotatable globe |
| --- | --- | --- |
| Format and field structure | Passes JSON and CSV static checks | Source blueprint only |
| Fidelity to author source | Mechanism independently recreated | Source implementation reviewed, not copied |
| Power BI Desktop / Service | **Not tested** | **Not tested** |
| RLS and confidentiality | Needs test | Needs test |
| Keyboard/touch | Native fallback needed | 2D fallback mandatory |
| Performance | Payer/cardinality test needed | High-risk; simplify geometry |
| Distribution/license | Independent starter | Source MIT, external geometry/data pending |

**Why this research pass matters:** A stronger catalog captures both polished visual output and reusable implementation rules: hover-focus is a broadly reusable analytical technique; a globe demonstrates how to rate an impressive design C when precision and accessibility are more important.
