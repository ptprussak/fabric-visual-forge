# Power BI Visual UX Toolbox — October 28, 2026

**Catalog**: 82 visual patterns, 60 technique atoms, 46 creator/source teams. This release preserves the October 25 catalog (78/52/44) and adds four visual patterns and eight reusable implementation techniques.

## Main source discoveries

- **Omar Arrim / ChartCraft — Aurum Jet**: MIT-licensed PBIP example with native visuals, DAX-SVG marks, animations, light/dark mode, route-flow graphics and a layered design system. Source: <https://github.com/omarrim/aurum-jet>. Review each third-party asset's licenses independently, especially geographic material and icons.
- **Lukas Reese — report authoring skill workflow**: report planning from HTML mockups, screenshot validation and using a screenshot paired with the exact PBIR `visual.json` as reusable AI skill design evidence. Sources: <https://lukasreese.com/2026/10/09/power-bi-report-cli/> and <https://lukasreese.com/2026/10/26/power-bi-portfolio-project/>.

## New patterns

| ID | Visual | Technique/family | Example use |
|---|---|---|---|
| PBI-UX-079 | Segmented KPI rail (optional animation) | Native + DAX/SVG | Resolved-denial rate, task completion |
| PBI-UX-080 | Geographic relationship/route card | Native + SVG / Deneb | Practice-office operational routing |
| PBI-UX-081 | Interactive light/dark design tokens | Native + DAX tokens / SVG | Customer-specific branding |
| PBI-UX-082 | High-resolution precomposed report chrome | Native layered over page background | Standardized executive report shells |

New micro-techniques **PBI-TIP-053–060** cover sequenced SVG animation; correct URI escape ordering; DAX theme tokens; transparent button-hitboxes; SVG geometry; 2× page chrome; Base64 image constraints; and screenshot + exact PBIR settings for agent skills.

## Package contents

- `PowerBI_Visual_UX_Catalog.html` — searchable and filterable catalog with schematic previews.
- `PowerBI_Visual_UX_Catalog.json` and `PowerBI_Visual_UX_Patterns.csv` — machine-readable content.
- `render_powerbi_catalog.py` — local HTML renderer.
- `PowerBI_UX_Oct28_Visual_Compare_Demo.html` — **browser-only**, interactive comparison of native SVG rail, ordinary native comparison, route-graphic concept and page-shell composition; synthetic data.
- `PowerBI_UX_Oct28_Native_SVG_Rail_Recipe.md` — independently authored DAX reproduction starter and caveats.
- `PowerBI_UX_Oct28_Synthetic_Payer_Status.csv` — fictional payer rows.
- `PowerBI_UX_Oct28_Research_Brief.md` — source references, risk evaluation and project-fit decisions.
- All independently created files retained from the October 25 package.

## Reproducibility and compliance

The new HTML demonstration was tested in headless Chromium (selection, dark mode, motion control). JSON, CSV and rendered HTML passed structural and JavaScript checks. **This is not a validated Power BI PBIP/PBIR component**: test the DAX in Power BI Desktop and Service before promoting it into production. SVG images cannot give every segment native cross-filtering. Treat animated SVG as optional progressive enhancement and preserve static / reduced-motion alternatives. Do not use PHI in examples or embed private pictures in Base64 by default.

## Recommended pilot

Build **PBI-UX-079** with the fictional RCM dataset, compare native Matrix/Bar versus SVG, test RLS, performance, keyboard navigation, high-contrast, export, and Service behavior, then save validated `visual.json` + rendered screenshot + field contract as a reusable authoring skill reference.
