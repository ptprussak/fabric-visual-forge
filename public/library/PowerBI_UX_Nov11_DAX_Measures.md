# Power BI UX Toolbox · Matched-period semantic KPI starter
Reviewed **November 11, 2026**. Independent DAX design inspired by Robbin Vernooij, *Workout Wednesday 2026 W45 – Big Numbers and Key Point Indicators*: https://www.workout-wednesday.com/pbi-2026-w45/ . Microsoft Card product reference: https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-card .

This is a **model-adaptation recipe, not tested Power BI code**. It assumes: (a) a continuous, marked `DimDate[Date]` table joined to the relevant fact date; (b) a `DataStatus[AsOfDate]` table with one valid row controlled by ingestion; (c) disconnected single-select tables `MetricChoice[MetricKey]` with values `Collections`,`DenialRate`, and `PeriodChoice[Period]` with values `MTD`,`YTD`; and (d) `[Collections]`, `[Eligible Claims]`, `[Denied Claims]` core measures. Replace these example names with the actual model. For RCM, collections should use **DOP/posting-date** semantics; do not silently substitute DOS when calculating cash movement.

## Core measures and single as-of anchor

```dax
Denial Rate = DIVIDE ( [Denied Claims], [Eligible Claims] )

KPI As-Of Date = MAX ( DataStatus[AsOfDate] )

KPI Selected Raw =
SWITCH (
    SELECTEDVALUE ( MetricChoice[MetricKey], "Collections" ),
    "Collections", [Collections],
    "DenialRate", [Denial Rate],
    BLANK ()
)

KPI Direction =
SWITCH (
    SELECTEDVALUE ( MetricChoice[MetricKey], "Collections" ),
    "Collections", 1,
    "DenialRate", -1,
    BLANK ()
)
```

## Compare *the same elapsed window* in previous year

These simple examples implement **calendar-date aligned** periods. A fiscal calendar, February 29 and shifted holidays require an explicit business rule; leap-day behavior from `EDATE` must be tested. The inner `REMOVEFILTERS ( DimDate )` intentionally overrides only the visible Date selection and **does not** override payer, customer or security filters.

```dax
KPI CY MTD =
VAR Cut = [KPI As-Of Date]
VAR StartDate = DATE ( YEAR ( Cut ), MONTH ( Cut ), 1 )
RETURN
IF ( ISBLANK ( Cut ), BLANK (),
    CALCULATE ( [KPI Selected Raw],
        REMOVEFILTERS ( DimDate ),
        DATESBETWEEN ( DimDate[Date], StartDate, Cut )
    )
)

KPI PY MTD Aligned =
VAR Cut = [KPI As-Of Date]
VAR PriorEnd = EDATE ( Cut, -12 )
VAR PriorStart = DATE ( YEAR ( PriorEnd ), MONTH ( PriorEnd ), 1 )
RETURN
IF ( ISBLANK ( Cut ), BLANK (),
    CALCULATE ( [KPI Selected Raw],
        REMOVEFILTERS ( DimDate ),
        DATESBETWEEN ( DimDate[Date], PriorStart, PriorEnd )
    )
)

KPI CY YTD =
VAR Cut = [KPI As-Of Date]
VAR StartDate = DATE ( YEAR ( Cut ), 1, 1 )
RETURN
IF ( ISBLANK ( Cut ), BLANK (),
    CALCULATE ( [KPI Selected Raw],
        REMOVEFILTERS ( DimDate ),
        DATESBETWEEN ( DimDate[Date], StartDate, Cut )
    )
)

KPI PY YTD Aligned =
VAR Cut = [KPI As-Of Date]
VAR PriorEnd = EDATE ( Cut, -12 )
VAR PriorStart = DATE ( YEAR ( PriorEnd ), 1, 1 )
RETURN
IF ( ISBLANK ( Cut ), BLANK (),
    CALCULATE ( [KPI Selected Raw],
        REMOVEFILTERS ( DimDate ),
        DATESBETWEEN ( DimDate[Date], PriorStart, PriorEnd )
    )
)

KPI Current =
SWITCH ( SELECTEDVALUE ( PeriodChoice[Period], "YTD" ),
  "MTD", [KPI CY MTD], "YTD", [KPI CY YTD], BLANK () )

KPI Prior Aligned =
SWITCH ( SELECTEDVALUE ( PeriodChoice[Period], "YTD" ),
  "MTD", [KPI PY MTD Aligned], "YTD", [KPI PY YTD Aligned], BLANK () )

KPI Signed Delta = [KPI Current] - [KPI Prior Aligned]

KPI Favorability Delta = [KPI Direction] * [KPI Signed Delta]

KPI Sentiment Hex =
VAR Score = [KPI Favorability Delta]
RETURN SWITCH ( TRUE (), ISBLANK(Score), "#64748B", Score > 0, "#157B70", Score < 0, "#B65A39", "#64748B" )
```

**Do not treat rate changes as percent growth.** An 8.0% denial rate changing to 7.0% is a decrease of **1.0 percentage point**; its relative change is −12.5%. Label which one is shown. The `KPI Current` and `KPI Prior Aligned` measures compute a *rate from aggregated numerator and denominator* because `[Denial Rate]` is evaluated **within the desired date filter context**; do not use `AVERAGEX` over daily denial rates.

```dax
KPI Delta Display =
VAR MetricKey = SELECTEDVALUE ( MetricChoice[MetricKey], "Collections" )
VAR Delta = [KPI Signed Delta]
RETURN
IF ( ISBLANK(Delta), "No comparable data",
  IF ( MetricKey = "DenialRate",
       FORMAT ( 100 * Delta, "+0.00;-0.00;0.00" ) & " pp",
       FORMAT ( Delta, "+$#,0;-$#,0;$0" )
  )
)

KPI Period Comparison Label =
VAR Cut = [KPI As-Of Date]
VAR Prev = EDATE ( Cut, -12 )
VAR Period = SELECTEDVALUE ( PeriodChoice[Period], "YTD" )
VAR FromCY = IF ( Period = "MTD", DATE ( YEAR(Cut), MONTH(Cut), 1 ), DATE ( YEAR(Cut), 1, 1 ) )
VAR FromPY = IF ( Period = "MTD", DATE ( YEAR(Prev), MONTH(Prev), 1 ), DATE ( YEAR(Prev), 1, 1 ) )
RETURN IF ( ISBLANK(Cut), "No data as-of date",
  FORMAT(FromCY,"MMM d") & "–" & FORMAT(Cut,"MMM d, yyyy") &
  " vs " & FORMAT(FromPY,"MMM d") & "–" & FORMAT(Prev,"MMM d, yyyy") &
  " · DOP for collections"
)
```

## Native implementation order

1. Start with **one GA Card visual** with two measure values and reference labels, not a collection of manually positioned text boxes. For a category card grid, Card's category sections can provide filtering and shared formatting; a measure-driven selection may require separate slicer/field parameters. Source: Microsoft Card documentation above.
2. Apply value/reference-label positions and data colors from DAX sentiment measures. Ensure visual display units and string formatting do not hide important counts.
3. For the cumulative plot, build native Line with a DayIndex calendar, plus current and matched-prior cumulative measures; only use the Deneb gap-area starter when the shaded difference helps answer the question.
4. Keep the visible as-of/period comparison text near the KPI; do not make essential methodology tooltip-only. Add denominator and claim volume as reference labels for rates.
5. Benchmark against the simple native alternative under customer RLS, Power BI Embedded, Desktop/Service, mobile, keyboard, export/PDF and real fact volume. Measure model-query + render time, not visual appearance alone.

## Production QA cases

| Test | Expected |
|---|---|
| Nov 11, 2026 MTD | Nov 1–11, 2026 **versus Nov 1–11, 2025**, not November 2025 full month |
| Nov 11, 2026 YTD | Jan 1–Nov 11 both years, for a calendar-year definition |
| Denial Rate moves 9% → 10% | Signed change +1 pp; status **unfavorable** |
| Collections moves $100 → $110 | Signed change +$10; status **favorable** |
| Denial rate from 2/10 and 1/100 | Correct combined value 3/110 = 2.727%, **not** unweighted average 10.5% |
| 2024 leap day vs 2023; fiscal period boundary | Compare prescribed matching day logic and test business-calendar alignment |
| Payer/customer RLS | No cross-customer amounts; no interactions bypass security |
| Collection DOP vs claim DOS | Explicitly separate date semantics and fact measures; no concealed date switching |

## Copyright and reproducibility

The original Workout Wednesday starter/solution `.pbix` is **not redistributed** here. The DAX and data are independently authored and are example contracts. Avoid reproducing creator graphics/branding or a proprietary visual package in a commercial toolbox without reviewing source licenses.
