# November 22 — Native Power BI reproduction recipes (independently authored)

*All inputs below are fictional and intended for a local demo. The original creators' work is linked, not redistributed. Syntax assumes the three supplied CSVs are each loaded as distinct tables.*

## PBI-UX-103 — Native filter-aware quadrant scatter (Marjolein Opsteegh)

1. Import `PowerBI_UX_Nov22_RCM_Quadrant_Synthetic.csv` as `PayerRisk`. Type `Claims`, `Denials`, `DaysInAR` numeric; `DenialRate` decimal; `Payer` and `Cohort` text. This fixture has one row per payer.
2. Create a **disconnected** benchmark selection table via `DATATABLE("Mode", STRING, {{"Policy"}, {"Visible median"}})` and use `Mode` in a slicer.
3. Create measures:

```dax
Claims = SUM(PayerRisk[Claims])
Denials = SUM(PayerRisk[Denials])
Denial Rate = DIVIDE([Denials], [Claims])
Days in AR = AVERAGE(PayerRisk[DaysInAR])

Denial Cut =
VAR Mode = SELECTEDVALUE(BenchmarkMode[Mode], "Policy")
RETURN IF(Mode = "Visible median",
    MEDIANX(ALLSELECTED(PayerRisk[Payer]), CALCULATE([Denial Rate])),
    0.10)

AR Days Cut =
VAR Mode = SELECTEDVALUE(BenchmarkMode[Mode], "Policy")
RETURN IF(Mode = "Visible median",
    MEDIANX(ALLSELECTED(PayerRisk[Payer]), CALCULATE([Days in AR])),
    40)

Payer Risk Category =
VAR x = [Denial Rate] >= [Denial Cut]
VAR y = [Days in AR] >= [AR Days Cut]
RETURN SWITCH(TRUE(), x && y, "Double risk", x, "High denial", y, "Long AR", "Better on both")
```

4. Place `Payer` into **Details** (or native equivalent per your Desktop version); `Denial Rate` in X; `Days in AR` in Y; `Claims` in Size; `Cohort` in slicer; add exact metrics and `Payer Risk Category` in a report tooltip. Label axes and make markers partly transparent to expose overlap. Keep X linear, show 0–20% (or a documented dynamic domain) and Y 0–80d for these specific fixtures.
5. Reference line conditioning: use `Denial Cut` for **two** vertical X reference lines (one with shading Before, one After), and `AR Days Cut` for a horizontal Y reference line shaded After. Tint fills ~85% transparent; render lines transparent if colored backgrounds are sufficiently readable. For position-aware quadrant headings, use four additional transparent reference lines whose values offset from `Denial Cut` (e.g. `0.88 * [Denial Cut]`, `1.12 * [Denial Cut]`) and place text via reference-line labels. Exact label placement must be visually tested; it is version-sensitive. A separate legend/list is a fallback.
6. **Behavior test**: filter to `Commercial`; `Policy` must stay 10%/40d; `Visible median` must reflect the visible set and explicitly say benchmark is relative. For production RCM, use fact-grain models and weighted calculations, not this fixture’s simple one-row DaysInAR average.

Reference: https://www.linkedin.com/pulse/using-scatterplots-dynamic-quadrants-power-bi-marjolein-opsteegh-vssge/

## PBI-UX-104 — Native centered butterfly (Iwa Sanjaya)

1. Import `PowerBI_UX_Nov22_Travel_Butterfly_Synthetic.csv` as `BookingStage`; sort `Stage` by numeric `StageOrder` in the model.
2. The denominators are fixed initial inquiries, not the preceding stage. On the flat fixture:

```dax
NA Stage Count = SUM(BookingStage[NA_Count])
ANZ Stage Count = SUM(BookingStage[ANZ_Count])
NA % of Initial = DIVIDE([NA Stage Count], MAX(BookingStage[NA_Base]))
ANZ % of Initial = DIVIDE([ANZ Stage Count], MAX(BookingStage[ANZ_Base]))
NA Signed for Plot = -100 * [NA % of Initial]
ANZ Positive for Plot = 100 * [ANZ % of Initial]
Retention Gap pp = 100 * ([NA % of Initial] - [ANZ % of Initial])
```

3. Use a stacked horizontal bar with both plot measures. The left bars extend left of zero and the right bars right. Fix axis to **-100 to +100** for these percentages; do not use independently scaled cohort panels. Color each side differently. Use the positive retention measures for tooltips, tables, data exports and KPI labels. Depending on the native formatting version, labels may show negative signs; suppress them and use a neighboring matrix or overlay labels, rather than falsely presenting business rates as negative.
4. The creator’s five-layer spacer approach can center Stage labels at zero, but requires significant formatting, overlay/titles and screen-width testing. The bundled Deneb starter is a more controlled way to get exact mirrored geometry. A paired clustered bar chart is the primary readability benchmark.
5. Test that denominator remains stage-invariant on selection; direct conversion (Booked / Quoted) and start-to-finish retention (Booked / Inquiry) are different questions.

Reference: https://powerbibliothek.wordpress.com/2025/02/06/building-tornado-butterfly-chart/

## PBI-UX-105 — Deneb centered streamgraph (James Stratton)

1. Import `PowerBI_UX_Nov22_Travel_Streamgraph_Synthetic.csv` as `ChannelBookings`. Check uniqueness of `(MonthStart, Channel)` and each `TotalMonthBookings` matches the monthly sum.
2. Install Deneb via the organizationally approved AppSource route. Put `MonthStart`, `Channel`, `ChannelOrder`, `Bookings` in the Deneb **Values** field well. Import `PowerBI_Deneb_Nov22_Centered_Streamgraph_Starter.json` into the Deneb editor. Ensure the chart's Vega-Lite schema version is supported by the installed Deneb version.
3. Core recipe: `mark: {type:"area"}` with temporal X, `aggregate:"sum"` numeric Y and `stack:"center"`; category color, stable `ChannelOrder`, tooltip with bookings. A default Power BI native stacked-area chart creates a zero-anchored baseline and is **not** an exact reproduction; however, James Stratton's challenge specifically demonstrates an advanced **native stacked-area plus disconnected-table/DAX workaround** to synthesize a center-stacked stream. That is an additional exact-style reproduction route, requiring separate DAX authoring and testing; the bundled Deneb starter is our independent, shorter implementation.
4. Keep the normal stacked area beside this in the evaluation report: compare how fast users can identify channel growth, shrinking, rank, total, and contribution. On the centered version, only **band thickness** represents volume; no ribbon baseline represents zero.
5. Validate handling of months/categories with no records (fill with zero as appropriate), controlled sorting, keyboard summaries, legend selection, Power BI cross-filter interactions, small-screen display, RLS, export, Desktop/Service/Embedded rendering. Deneb chart animations or Power BI cross-filtering are not guaranteed merely because JSON validates.

Source: https://www.workout-wednesday.com/pbi-2025-w48/

## Native enhancement, not a new pattern — Jonathan Moeyersons

- Use **clustered bar series overlap** with fully transparent bars, then `Error bars` to create zero-to-value rods, a second error bar with equal low/high to create a point glyph, and dynamic X-axis padding to prevent marker clipping. This is an independent technique derived from the published walkthrough, suitable for our existing native dumbbell/bullet patterns. Verify formats in the target Power BI Desktop build.
- Source: https://www.linkedin.com/pulse/bar-charts-error-bars-overlap-jonathan-moeyersons-jxgqe

## Guardrails from Ruben Van de Voorde

- Use stepped lines only for values that truly remain fixed until a change (e.g., contractual rates); monotone smoothing for suitable continuous data; avoid cardinal smoothing that overshoots observations. Keep observed points visible when interpolating.
- Avoid misleading dual-axis crossings, truncated bar axes and aggregate mix effects; show cohort-level trends and weights when a blended rate shifts.
- Source: https://tabulareditor.com/blog/building-better-line-and-trend-charts-in-power-bi-reports

**Validation status:** JSON and synthetic-data static checks plus standalone browser demonstration only. No .pbix was produced or executed; Power BI Desktop, Service, Embedded, RLS, accessibility, mobile, export and performance remain deployment gates.
