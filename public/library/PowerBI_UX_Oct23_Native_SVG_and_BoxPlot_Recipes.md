# Power BI UX toolbox — October 23 reproduction starters

## 1. Native SVG coverage map: reusable status tile

Source: Lazaros Viastikopoulos / Metis BI, 2026-06-22. Original method uses **button slicer** (Image formatting) and a DAX-returned Image URL SVG, where status, percentage, progress bar and border are data-driven: https://www.metisbi.co.uk/blog/choosing-the-right-visual-in-power-bi-native-custom-visuals-svg-and-html

**Proposed independent Power BI measure** (bind `[Service Rate]`, `[Status]`, and category to your model). This is a starter, not a tested, copy-paste report. Use of Image URL measures in a button slicer must be validated in the target Power BI build; Matrix cell Image URL is a safer fallback.

```dax
Coverage Tile SVG =
VAR Rate = [Service Rate]
VAR Status = [Service Status]
VAR Clamped = MAX ( 0, MIN ( 1, COALESCE ( Rate, 0 ) ) )
VAR BarPx = FORMAT ( ROUND ( 160 * Clamped, 0 ), "0" )
VAR Pct = IF ( ISBLANK ( Rate ), "N/A", FORMAT ( Rate, "0.0%" ) )
VAR Color = SWITCH ( TRUE (), ISBLANK ( Rate ), "#778797", Status = "Critical", "#BD594D", Status = "Watch", "#C08A33", "#277E71" )
VAR Xml =
    "<svg xmlns='http://www.w3.org/2000/svg' width='200' height='100' viewBox='0 0 200 100'>" &
    "<rect x='1' y='1' width='198' height='98' rx='10' fill='#F3F7FA' stroke='" & Color & "' stroke-width='2'/>" &
    "<text x='13' y='32' font-family='Segoe UI,sans-serif' font-size='21' font-weight='700' fill='#173C52'>" & Pct & "</text>" &
    "<text x='13' y='56' font-family='Segoe UI,sans-serif' font-size='13' fill='" & Color & "'>" & Status & "</text>" &
    "<rect x='13' y='74' width='160' height='10' rx='5' fill='#D6E2EB'/>" &
    "<rect x='13' y='74' width='" & BarPx & "' height='10' rx='5' fill='" & Color & "'/>" &
    "</svg>"
RETURN "data:image/svg+xml;utf8," & Xml
```

Set the measure's **Data category = Image URL** if your renderer requires it; test with a native Matrix first. Avoid unescaped arbitrary user-derived labels in SVG attributes. Avoid red/green-only status; include text. Verify RLS and selection/context propagation, minimum tile size and keyboard navigation.

## 2. Native box plot using error bars

Source: Daniel Marsh-Patrick's step-by-step WoW tutorial, 2025-06: https://www.workout-wednesday.com/pbi-2025-w24/

**Data contract:** one row per independently observed payment/claim event (not a preaggregated monthly fact), date-grain and payer identifiers, non-negative `[Payment Lag Days]` value. Establish whether to include negative corrections, zero payments, reversals, and observations with no payments *before* computing percentiles.

**Reusable DAX measures** (rename `'Payment Events'[LagDays]` and add report filters based on your model):

```dax
Lag Q1 = PERCENTILEX.INC ( 'Payment Events', 'Payment Events'[LagDays], 0.25 )
Lag Median = PERCENTILEX.INC ( 'Payment Events', 'Payment Events'[LagDays], 0.50 )
Lag Q3 = PERCENTILEX.INC ( 'Payment Events', 'Payment Events'[LagDays], 0.75 )
Lag IQR = [Lag Q3] - [Lag Q1]
Lag Lower Fence = [Lag Q1] - 1.5 * [Lag IQR]
Lag Upper Fence = [Lag Q3] + 1.5 * [Lag IQR]
Lag Lower Whisker =
VAR Fence = [Lag Lower Fence]
RETURN MINX ( FILTER ( 'Payment Events', NOT ISBLANK ( 'Payment Events'[LagDays] ) && 'Payment Events'[LagDays] >= Fence ), 'Payment Events'[LagDays] )
Lag Upper Whisker =
VAR Fence = [Lag Upper Fence]
RETURN MAXX ( FILTER ( 'Payment Events', NOT ISBLANK ( 'Payment Events'[LagDays] ) && 'Payment Events'[LagDays] <= Fence ), 'Payment Events'[LagDays] )
```

In a **clustered column chart**, add Payer on X and three measures on Y (whiskers, box, median); set columns to 100% transparency and series overlap. Under error bars, configure bounds separately: whisker lower/upper; box Q1/Q3 with a thick bar; median lower and upper both `[Lag Median]`, custom marker or thin line. Ensure draw order exposes the median. Use sample count and outlier count in an accessible tooltip or adjacent table.

On a 200M+ row operational model, run Performance Analyzer before deploying percentile iterators. Consider persisted percentile aggregates, properly indexed upstream queries or pre-aggregation if costly. RLS context must carry through each aggregate. For an AAS endpoint avoid DAX UDF dependency.

**Caveat:** This is a *distribution comparison*, not a patient-/claim-level box plot: sampling and definition of paid cases can easily dominate conclusions. Overlapping invisible columns can distort click targets or tooltips; explicitly test both.

## 3. Deneb circular seasonality starter

Source: Daniel Marsh-Patrick's 2025-08 circular heatmap walkthrough: https://www.workout-wednesday.com/pbi-2025-w33/

Files: `PowerBI_Deneb_Radial_Seasonality_Starter.json`, `PowerBI_RCM_Seasonality_Synthetic.csv`. Add fields `Year`, `Month`, `DenialRate`, `ClaimCount` to Deneb Values; paste spec (Vega-Lite). Use Rate not count for color; show count in tooltip. Validate gap months, sort and bounds. Pair with a rectangular heatmap for precise month/year comparisons.

## 4. Deneb sentence tooltip atom

Source: https://deneb.guide/blog/sentence-tooltips

Power BI owns the sentence-template setting, so it **does not travel with the Deneb spec**. Every `{placeholder}` must appear in the actual mark's `encoding.tooltip` data. Example: `"tooltip":[{"field":"Payer"},{"field":"DenialRate"}]`. Default sentence tooltips can use transformed values; report-page tooltips additionally need row-context reconciliation. Never depend on a tooltip for the only essential decision signal because report page tooltips have accessibility limits.

## 5. Organizational theme policy

Bas's October 20 theme guidance: https://datatraining.io/blog/core-concepts-every-power-bi-developer-must-know. Microsoft admin portal preview: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-organizational-themes

Seed a brand's theme in the **organizational theme gallery** from a tenant admin, not only an author's local file. Separate customer A vs customer B tokens, and do not confuse admin theme distribution with automatic normalization of manually formatted visuals. Preview feature, validate at deployment.

## Production acceptance gates for all three components

1. Power BI Desktop render compared to known synthetic dataset; keyboard focus and screen-reader labels.
2. Cross-filter, drillthrough and tooltips tested, including no selection, multi-selection and filtered-to-zero.
3. Semantic model RLS impersonation tests across customers and client account groups.
4. Mobile layout, PDF/PPT export and subscription behavior. Report-page tooltip content is not reliably screen-reader accessible.
5. Performance Analyzer timings under many payers/filters, and document software versions (Desktop, Deneb, HTML visual).
6. Archive screenshot, PBIP/PBIR/Deneb artifact, license attribution, and evidence log before marking any entry `validated`.

**Validation status:** code snippets and Deneb JSON are author-created and structurally reviewed only; no Power BI Desktop or Service execution took place in this research pass.
