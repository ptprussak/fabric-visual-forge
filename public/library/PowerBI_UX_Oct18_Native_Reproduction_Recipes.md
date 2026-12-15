# Power BI UX Toolbox — native reproduction recipes (2026-10-18)

**Status:** independently authored implementation outlines for Desktop/Service testing. They are not certified PBIX/PBIR components. No external source art or proprietary files are included. Match actual Power BI formatting pane controls to installed Desktop version.

## PBI-UX-063 — Daily metric stripe chart using native columns

**Source inspiration:** Santhanalakshmi Ponnurasan, Workout Wednesday Week 41 (published 2026-10-14): https://www.workout-wednesday.com/2026-week-41-power-bi-stripe-chart-using-native-column-chart/ ; creator offers a sample PBIX but redistribution rights were not verified.

**Question:** Is a problem intermittent, getting worse, or persisting for several periods? It is **not** a substitute for seeing the actual rate or volume.

**Model contract:** one date/period record per x-axis bucket; measures `[Denial Rate]`, `[Claims]`, `[Denied]`; denominator always restricted to an appropriate eligible-claims population, not a visual average of percentages.

Optional *fictional* Desktop demo table (Modeling → New table):

```DAX
DenialDailySample =
ADDCOLUMNS (
    GENERATESERIES ( 0, 89, 1 ),
    "ReportDate", DATE ( 2026, 7, 1 ) + [Value],
    "Claims", 150 + MOD ( [Value] * 47, 181 ),
    "Denied", ROUND (
        ( 150 + MOD ( [Value] * 47, 181 ) )
            * ( 0.035 + MOD ( [Value] * 7, 17 ) / 200 ), 0
    )
)
```

For real RCM data, use proper fact and calendar tables. For this synthetic demonstration only:

```DAX
Claims = SUM ( 'DenialDailySample'[Claims] )
Denied = SUM ( 'DenialDailySample'[Denied] )
Denial Rate = DIVIDE ( [Denied], [Claims] )
Stripe Height = IF ( NOT ISBLANK ( [Denial Rate] ), 1 )
Stripe Color =
SWITCH (
    TRUE(),
    ISBLANK ( [Denial Rate] ), "#A0AEC0", 
    [Denial Rate] <= 0.05, "#278274", -- example green band
    [Denial Rate] > 0.10, "#BC5555",  -- example red band
    "#D79B45"                     -- example amber band
)
```

Configure a **clustered column chart** with `ReportDate` on categorical X and `[Stripe Height]` on Y. Set spacing/gap as close to zero as your version permits, remove Y-axis, gridlines and height labels. Use *Data colors → fx → Field value* bound to `[Stripe Color]` (or the native gradient approach in the creator recipe). Tooltips must show date, denial rate, eligible claims and denied count. Provide a static/accessible legend: good ≤5%, watch 5–10%, bad >10% (for this example only). Use a contiguous calendar axis; validate missing days, low denominators, consistent time grain and hover/keyboard access.

**Compare alternatives:** Native stripes are easiest for runs and shifts; Deneb rect heat-stripes offer fine-grained legend and missingness control but require certified custom visual approval; native daily line is better for *magnitude* and exact peaks. Place stripe above/beside line; do not use alone.

**Tests:** (1) rate computed as `SUM(denials)/SUM(eligible)` not averaged rates; (2) green/amber/red thresholds incl exact 5%, 10%; (3) blank day is distinct from green; (4) tooltip displays population; (5) AAS LiveConnection and RLS filter correctly; (6) accessible description explains the encoding; (7) export/PDF/mobile render.

## PBI-UX-064 — Focus-plus-context forecast with selected scenario

**Source inspiration:** Bas Dohmen, https://datatraining.io/blog/compare-to-forecast-line-chart-forecast-scenarios . Original implementation uses a **field parameter**, muted contextual forecasts, emphasis, error bars, direct series labels and conditional variance labels.

**Question:** How do actual results compare to a chosen scenario, without pretending alternative plausible forecasts do not exist?

**Model contract:** `[Actual Cash]`, `[Forecast Low]`, `[Forecast Base]`, `[Forecast High]` at the **same month grain** and with consistent definitions/vintages. A selected scenario, selected forecast, signed deviation and only-applicable variance labels. Prefer keeping projection months visible even when Actual is blank.

Independent simpler selector (disconnected table, not an exact copy of Bas's field-parameter approach):

```DAX
Forecast Scenario =
DATATABLE ( "Scenario", STRING, {
    { "Low" }, { "Base" }, { "High" }
} )

Selected Forecast =
SWITCH (
    SELECTEDVALUE ( 'Forecast Scenario'[Scenario], "Base" ),
    "Low", [Forecast Low],
    "High", [Forecast High],
    [Forecast Base]
)

Actual vs Selected Forecast =
VAR _actual = [Actual Cash]
VAR _chosen = [Selected Forecast]
RETURN IF ( ISBLANK(_actual) || ISBLANK(_chosen), BLANK(), _actual - _chosen )

Selected Bound Low =
VAR _actual = [Actual Cash]
VAR _fc = [Selected Forecast]
RETURN IF ( ISBLANK(_actual) || ISBLANK(_fc), BLANK(), MIN(_actual, _fc) )

Selected Bound High =
VAR _actual = [Actual Cash]
VAR _fc = [Selected Forecast]
RETURN IF ( ISBLANK(_actual) || ISBLANK(_fc), BLANK(), MAX(_actual, _fc) )
```

Use line chart with Actual (solid), Low/Base/High (faint dashed), Selected (emphasized). Use the signed deviation for labels only during observed periods. If error-bar upper/lower connectors are supported on the required Desktop version, follow the creator's separate positive/negative dummy-series implementation. The bounds above specify **endpoints** but are not a plug-and-play guarantee of error-bar configuration. Labels should say *higher/lower than selected scenario* rather than “significant,” as these are **not statistical confidence intervals**.

**Compare alternatives:** A native line with direct labels is production-first; Deneb layered rules offer precise geometry and explicit gap connectors; an HTML chart only makes sense for sophisticated narrative, and is weaker for built-in cross-highlighting/accessibility unless separately validated.

**Tests:** same scenario produces same values regardless of select-state; no actuals invented in future; scenario fallback is disclosed; forecast vintage pinned; unit is dollars; variance sign direction; no positive/negative double-counting; performance and RLS.

## PBI-UX-065 — KPI selector styled as native button slicer

**Source inspiration:** Bas Dohmen, https://datatraining.io/blog/field-parameters-technique . Creator uses the button slicer's callout values and a field parameter for combined value + selector.

**Question:** Can users see a KPI and choose their current analytic lens from the same control?

Safer independent demonstration with a disconnected single-select metric table, numeric `SWITCH`, and a **separate** display format measure:

```DAX
KPI Choice =
DATATABLE ( "Metric", STRING, "Order", INTEGER, {
    { "NCR", 1 },
    { "Denial Rate", 2 },
    { "Days in AR", 3 },
    { "Payment Lag", 4 }
} )

Selected KPI (Numeric) =
SWITCH (
    SELECTEDVALUE ( 'KPI Choice'[Metric], "NCR" ),
    "NCR", [Net Collection Rate],
    "Denial Rate", [Denial Rate],
    "Days in AR", [Avg Days in AR],
    "Payment Lag", [Payment Lag]
)

Selected KPI (Label) =
SWITCH (
    SELECTEDVALUE ( 'KPI Choice'[Metric], "NCR" ),
    "NCR", FORMAT([Net Collection Rate], "0.0%"),
    "Denial Rate", FORMAT([Denial Rate], "0.0%"),
    "Days in AR", FORMAT([Avg Days in AR], "0.0") & " days",
    FORMAT([Payment Lag], "0.0") & " days"
)
```

Use a **native** button slicer for metric choice. Depending on version and slicer callout behavior, the displayed KPI measure may be embedded into the slicer item (the creator's field-parameter approach) or presented in a nearby new Card visual. Do not misrepresent a nearby card as built into the selector. Use `[Selected KPI (Numeric)]` for chart sorting and value axes; **never sort on `[Selected KPI (Label)]`**, which is text. In field-parameter implementations, a composite parameter key can make `SELECTEDVALUE` invalid; use a validated field-parameter retrieval approach or explicit disconnected metric key.

**Tests:** metric-specific format, exact business denominator, selection ambiguity, sorting ties/nulls, touch and keyboard reachability, RLS, client-specific thresholds and AAS compatibility.

## PBI-UX-066 — Native Azure Maps with status SVG and optional orientation

**Source inspiration:** Bas Dohmen, https://datatraining.io/blog/custom-icons-azure-map . Native Azure Maps marker type Icon/Image, rotation from field, dynamic size and conditional color. For Image marker mode the normal color field can be disabled; embed fill into the generated SVG URI instead.

**RCM fit:** Only use for aggregated **approved facility/practice** locations; never use patient/claim/customer street-level geolocation without a security/privacy design. If a location lacks true directional data, do not encode a fake heading. Operational severity/color should not imply geographic causality.

**Tests:** tenant map settings, whether data flows to external geo resources, certificate/network/vendor controls, Image URL sanitization and render limits, mobile/export, RLS, precise location and accessibility.

## Cross-cutting design atom: font fallback stack

**Source inspiration:** Bas Dohmen, https://datatraining.io/blog/custom-fonts-in-power-bi . Theme `textClasses` uses `fontFace`; `visualStyles` may require `fontFamily` in the relevant nested visual properties. Fonts installed on the *authoring* machine are not guaranteed on consumers' devices. Use an approved fallback stack, screenshot-test on a device without the brand font, and check non-Latin glyphs. **Do not package/share font binaries.**

## Acceptance gate for all four

Build a small synthetic PBIP after reviewing this recipe; then compare Desktop screenshot against standalone schematic, confirm functional filter/hover/export interaction in Service, record Performance Analyzer measurements and production privacy/accessibility constraints. Until then use status `Recipe / not Power BI validated` in the catalog. For AAS thin reports, prefer ordinary DAX; no DAX user-defined functions are required by these four samples.
