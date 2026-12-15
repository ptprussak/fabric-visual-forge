# Power BI UX Toolbox — 18 November 2026 research and reproduction

## What is genuinely new

**2026-11-17 Microsoft release:** Native Card visual now has a **Trend axis (preview)** that can plot a line, bar, column or regional shape-map inside the KPI card. **Add to style presets is GA**, allowing formatting for a visual type to be captured, named, set as default and exported with a report theme. See [official November feature list](https://learn.microsoft.com/en-us/power-bi/fundamentals/whats-new), [style preset guide](https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-visual-style-presets), and [feature detail](https://mwpro.co.uk/blog/2026/11/17/power-bi-november-2026-feature-summary/).

The Workout Wednesday archive as checked on 2026-11-18 displays a Tableau Week 46 exercise but **Power BI Week 45 (Nov 11)** as the latest Power BI challenge. This update does not misattribute a Tableau exercise to Power BI.

**Catalog changes:** 99 → 100 patterns; 101 → 106 technique atoms; creators remain 54. Existing KPI pattern PBI-UX-002 is enhanced rather than duplicated. New PBI-UX-100 = spatial micro-summary Card. No older chart rebranded as a new release.

## Reproduce: Native Card trend versus a separate line and SVG

1. Import `PowerBI_UX_Nov18_Weekly_Payer_Synthetic.csv` (32 fictional payer-week rows, four payers). Set `WeekStart` to Date, numeric data types for Claims and DeniedClaims, and Payer/Region to categorical text.
2. Create measures using weighted denominators, not an average of displayed percentage rows:

```DAX
Claims = SUM ( 'WeeklyPayer'[Claims] )
Denied Claims = SUM ( 'WeeklyPayer'[DeniedClaims] )
Denial Rate = DIVIDE ( [Denied Claims], [Claims] )
```

Rename the imported CSV table to `WeeklyPayer`; format Denial Rate as Percentage (1 decimal). **Do not sum or average the CSV's DenialRate field.**
3. With a November 2026-enabled report, add a new **Card**, place Denial Rate under Values and WeekStart under **Trend axis (Preview)**, and test the available chart choices. Show the eight-week axis and the selected payer. Include callout text with period definition and Claims count.
4. Baseline: compare an ordinary Card plus a separate native line chart on identical measures and report filter. For older tenants, use this fallback; no SVG runtime required.
5. For PBI-UX-100: test the compact region/shape-map variant with aggregated count and a correctly mapped Region key. If not supported in your target environment, use a conventional map next to the card. Retain a sorted bar chart for exact regional comparison; avoid exposing client-location-sensitive geography.
6. Test the same fixture in Desktop, Service, Embedded, RLS, mobile, PDF/export, and keyboard navigation. **These target runtimes have not been exercised here.**

## Reproduce: Style presets and design contracts

1. In November 2026 Desktop, format a native **column chart** and, in **Format visual → Style presets**, save as `Executive Compact`. Do the same for `Analyst Detail`. Set the chosen preset as default for that type.
2. Use **Design → Download theme**, check `visualStyles.columnChart`, and place the exported JSON in version control. Then use **Design → Import theme** in a second report.
3. `PowerBI_UX_Nov18_Style_Presets_Example.json` is a **syntax example** derived from official `columnChart` / `stylePreset` examples with two named presets. JSON parsing has been checked, but importing into Desktop is not verified. Power BI validates against its product schema, so correct any version-specific error before publishing.
4. Format-pane manual changes override presets. Use **Reset all style settings to default** to reapply style without discarding conditional formatting, actions, custom reference labels and other bindings. Avoid the broader **Reset all settings to default** unless deliberately removing those.
5. Capture one baseline/selected/hover screenshot, source attribution, PBIR visual properties, source-version notes and acceptance tests per visual. Store theme.json, mock data, screenshot and contract together.

## Comparative assessment

| Method | Visual result | Reproducibility | Maintenance | Priority |
|---|---|---|---|---|
| Native Card + Trend axis (preview) | Numeric KPI + aligned 8-week line, bar or column | High if preview available | Best after GA | A pilot — RCM payer scorecards |
| GA Card + separate native line | More room for detailed axis and comparison | Very high | Best now | A production fallback |
| SVG/DAX sparkline in Card | Fine-grained geometry and hover-state styling | Medium | Custom DAX/runtime test | B only if essential |
| Native Card with regional shape-map (preview) | Geographic orientation + numeric total | Preview-dependent | Moderate; boundary QA | B storytelling — Travel |
| Named style presets (GA) | Consistency across all visuals of a type | High for formatting | Excellent if theme versioned | A infrastructure — all projects |

### Decision rules

- **RCM payer comparison:** preserve denominator, time window, metric polarity, and RLS context. First implement native Card Trend axis; separate line is fallback.
- **RCM operational QA:** avoid pretty small geographic maps where the question is a chronological failure pattern—use a time-series or matrix instead.
- **Travel source markets:** use spatial inset for storytelling, and a sorted bar/matrix for exact booking counts.
- **Fabric/Databricks migration:** capture named presets for status, variance, dependency, and scheduling visuals to standardize multi-client PBIR generation.
- **GP → Business Central:** clone named theme presets and semantic variance logic, not an unlicensed commercial dashboard screenshot.

### License and evidence

No upstream creator art, HTML, PBIX or premium visual files copied into this package. Official documentation and Bas Dohmen's earlier [style preset guide](https://datatraining.io/blog/style-presets) provide mechanisms and context. The browser comparison and test dataset were independently authored and are **not** evidence that Power BI preview features function in the target environment.
