# Power BI UX — November 20 Native Value + Detail Bars and Cohort Card Microtrends

**Evidence:** Santhanalakshmi Ponnurasan, Workout Wednesday Week 46, **November 16, 2026**, [challenge and downloadable sample](https://www.workout-wednesday.com/2026-week-46-power-bi-one-bar-two-stories-the-total-and-the-trend/); Timothy Osborn, **November 19, 2026**, [six native Card trends + PBIX](https://binexus.net/blog/power-bi-card-trend-charts/).

## Pattern 101 — bar plus two stories (native first)

1. Build a **clustered column** chart with `MonthName` sorted by `MonthNo`; attach a filter or slicer selecting **one payer and 2026**.
2. Add `Collections CY` to the Y-axis. Under **Data labels**, turn on Value. Under **Detail**, add `Collections YoY Label`. Set Layout = **Multi-line**. Use `fx` to format Detail color by `Collections YoY Color` field value. Adjust padding and avoid overcrowded small multiples.
3. In the same chart, the primary value is dollars; the detail is an arrow plus percent versus matched month prior year. Prior-year absence is explicitly **first season**, not 0%.
4. For Denial Rate, swap in a rate measure as the primary value and use **percentage-point change** as the Detail: unlike collections, a **decline** in denial is green/favorable.
5. For target comparison, replace the prior year with the pre-approved budget/contract baseline, make labels say “vs target”, and ensure the same grain and denominator.

### Illustrative measures (adapt to real model and relationships)

```dax
Collections CY = SUM ( FactCollections[Amount] )

Collections PY =
CALCULATE ( [Collections CY], SAMEPERIODLASTYEAR ( DimCalendar[Date] ) )

Collections YoY % =
VAR PY = [Collections PY]
RETURN IF ( NOT ISBLANK ( PY ) && PY <> 0, DIVIDE ( [Collections CY] - PY, PY ) )

Collections YoY Label =
VAR PY = [Collections PY]
VAR P = [Collections YoY %]
RETURN
SWITCH ( TRUE (),
  ISBLANK ( PY ) || PY = 0, "first season",
  ABS ( P ) <= 0.01, "▬ steady (±1%)",
  P > 0, "▲ " & FORMAT ( P, "+0.0%;-0.0%" ) & " vs PY",
  "▼ " & FORMAT ( P, "+0.0%;-0.0%" ) & " vs PY"
)

Collections YoY Color =
VAR P = [Collections YoY %]
RETURN SWITCH ( TRUE (),
  ISBLANK ( P ), "#697789",
  P > 0.01, "#087A58",
  P < -0.01, "#AF4B39",
  "#697789"
)

Claims = SUM ( FactPayerMonthly[ClaimCount] )
Denials = SUM ( FactPayerMonthly[DeniedCount] )
Denial Rate = DIVIDE ( [Denials], [Claims] )
Denial Rate PY = CALCULATE ( [Denial Rate], SAMEPERIODLASTYEAR ( DimCalendar[Date] ) )
Denial Delta pp = 100 * ( [Denial Rate] - [Denial Rate PY] )

Denial Detail Label =
VAR Prior = [Denial Rate PY]
VAR PP = [Denial Delta pp]
RETURN SWITCH ( TRUE (), ISBLANK ( Prior ), "first season",
 ABS ( PP ) <= 0.15, "▬ steady (±0.15 pp)",
 PP > 0, "▲ " & FORMAT ( PP, "+0.00;-0.00" ) & " pp vs PY",
 "▼ " & FORMAT ( PP, "+0.00;-0.00" ) & " pp vs PY" )

Denial Detail Color =
VAR Prior = [Denial Rate PY]
VAR PP = [Denial Delta pp]
RETURN SWITCH ( TRUE (), ISBLANK ( Prior ), "#697789", PP > 0.15, "#AF4B39", PP < -0.15, "#087A58", "#697789" )
```

**Semantic guardrails.** Collections FY2026 to-date must use an *equivalent FY2025 as-of period*, avoiding partial-month mismatch; a disconnected month list without a true marked date table breaks `SAMEPERIODLASTYEAR`. A rate compares *aggregated numerators and denominators*, not averaged rates. Color encodes business improvement, not positive/negative arithmetic. Apply dynamic titles/tooltips for PY comparator and unit. The synthetic CSV holds **2026 Jan–Oct complete month-grain rows**, with a missing PY for Summit New Plan.

## Pattern 102 — Card Trend axis + Categories

- Native **Card** (not legacy Card); measure in `Values`, month in `Trend axis (Preview)`, payer group in `Categories`.
- Use `Trend chart` Line with `Collections PY` as second value; style PY in gray/dashed, show a reference label and maintain identical calendar coverage and units across payers.
- Configure `Multi-category layout` and Cards > `Collage` / `Order` for callout, reference, chart positions. For 3+ groups, hide repetitive month axis labels *only* if a shared time context is shown.
- **Fallback:** GA Card + independent native small-multiple line chart when the preview isn't enabled or fails validation.
- Osborn's early-preview check reported category/bar labels missing and long month names clipped in 384px cards; test this against the target Desktop version, Service and Embedded before promoting to production.

## Deneb alternative

`PowerBI_Deneb_Dual_Context_Bars_Starter.json` needs each field from `PowerBI_UX_Nov20_Dual_Context_RCM_Synthetic.csv` placed in the Deneb Values bucket; filter to a single Payer. It expects **one row per MonthName after filtering**. It draws bars, value labels and sentiment-colored detail labels from the precomputed synthetic fields. It is independent of the Workout Wednesday solution code; it has **not** been imported into Power BI.

## Native versus Deneb decision

| Criteria | Native detailed bar | Deneb layered text | Plain native bars |
|---|---|---|---|
| Repro effort | Low | Medium | Lowest |
| Clutter controls | Format pane | Full mark/axis control | Sparse but context hidden |
| Default selection/filtering | Power BI built-in | Requires Deneb identity work | Power BI built-in |
| Text / color validation | DAX field-value | Spec fields + preaggregation | Usually tooltip |
| Recommendation | **A: first** | B: special layouts | A: fallback and control |

## Test checklist

- Dataset contains **four** synthetic payer cohorts, 10 months, **40 payer-months**. Three have matched PY; one is newly onboarded without prior values.
- Verify each bar's displayed CY, PY, percent or pp against raw reconciled inputs. Validate color on favorable/unfavorable metrics and neutral categories, with grayscale contrast and text signs.
- Test small container clipping at 320/384/768 px, desktop vs Embedded, focus/keyboard, tooltip export, RLS and Performance Analyzer.
- No Power BI Desktop, Service or Embedded execution has been performed; the browser comparison is only a visualization prototype.
