# Power BI UX Toolbox — Native SVG status rail (October 28, 2026)

**Pattern:** `PBI-UX-079` — Native DAX/SVG segmented KPI rail; 12 static segments with an optional, short staggered animation. **Source inspiration:** Omar Arrim / ChartCraft's [SVG stagger tutorial, Oct 24 2026](https://chartcraft.io/blog/power-bi-staggered-svg-animation) and [Aurum Jet MIT PBIP](https://github.com/omarrim/aurum-jet). The starter below is an independent implementation, not copied from Aurum Jet. 

## What this is for

In payer/RCM operations, a compact 12-segment horizontal rail is useful for **resolved denial cases / assigned denial cases** alongside a numerical rate. It is _not_ a replacement for a comparative bar chart, a trend or a detailed work queue. If the KPI needs action by clicking an individual segment, use native charts or Deneb instead: an SVG displayed as a native Image URL is treated as one image.

## Minimum field contract

One row per Payer × Month (or another explicit slice) with `PayerID`, `Period`, `AssignedCases`, and `ResolvedCases`. Assigned must be nonnegative; `ResolvedCases <= AssignedCases` under the metric definition. Reversed or reopened cases require a documented denominator definition. Use the appropriate fact measures for your model rather than summing a derived ratio.

### DAX measures

```dax
Assigned Denial Cases = SUM ( 'DenialQueue'[AssignedCases] )

Resolved Denial Cases = SUM ( 'DenialQueue'[ResolvedCases] )

Resolved Denial Rate =
    DIVIDE ( [Resolved Denial Cases], [Assigned Denial Cases] )
```

Create the **static default SVG** in a separate measure:

```dax
Resolved Denial Rail SVG =
VAR _rate = [Resolved Denial Rate]
VAR _count = 12
VAR _filled =
    MIN ( _count, MAX ( 0, ROUND ( _rate * _count, 0 ) ) )
VAR _filledColor = "#237F79"
VAR _emptyColor = "#D9E5EB"
VAR _labelColor = "#274A5B"
VAR _segments =
    CONCATENATEX (
        GENERATESERIES ( 0, _count - 1 ),
        VAR _i = [Value]
        VAR _x = 12 + 26 * _i
        VAR _fill = IF ( _i < _filled, _filledColor, _emptyColor )
        RETURN
            "<rect x='" & FORMAT ( _x, "0", "en-US" )
            & "' y='29' width='20' height='22' rx='4' fill='"
            & _fill & "'/>",
        "",
        [Value], ASC
    )
VAR _text =
    FORMAT ( _rate, "0.0%", "en-US" )
    & " (" & FORMAT ( [Resolved Denial Cases], "#,0", "en-US" )
    & " / " & FORMAT ( [Assigned Denial Cases], "#,0", "en-US" ) & ")"
VAR _svg =
    "<svg xmlns='http://www.w3.org/2000/svg' width='340' height='70' viewBox='0 0 340 70'>"
    & "<text x='12' y='16' font-family='Segoe UI,Arial' font-size='13' fill='"
    & _labelColor & "'>Resolved denials: " & _text & "</text>"
    & _segments
    & "</svg>"
RETURN
    IF (
        ISBLANK ( _rate ),
        BLANK (),
        "data:image/svg+xml;utf8,"
            & SUBSTITUTE ( SUBSTITUTE ( _svg, "%", "%25" ), "#", "%23" )
    )
```

Set the measure's **Data category = Image URL**. Place in a compatible Card (new) image slot or a Matrix cell. In a Matrix, also provide a normal numerical rate column and a tooltip with assigned/resolved counts. Test the rendering path used by your Desktop/Service build; image slots and measure image support are version-dependent.

**Encoding rule:** encode the `%` characters before the `#` characters. This matters when labels contain percentages and SVG attributes contain hex colors or `url(#clip)` references.

### Optional motion variant (presentation mode only)

Instead of self-closing `<rect ... />`, use `<rect ...> ... </rect>` and, for each filled segment, include:

```dax
"<animate attributeName='opacity' from='0.25' to='1' begin='"
    & FORMAT ( _i * 0.055, "0.00", "en-US" )
    & "s' dur='0.18s' fill='freeze'/>"
```

Place it inside the generated `<rect>` element. Make a separate **static measure** the default; optionally use a disconnected `Visual Motion` selector to switch between static and animated versions. Do not assume operating-system reduced-motion preferences are detectable from DAX. Any animation may replay on filter change and may not display identically during PDF export or screenshots.

## Acceptance tests

1. `AssignedCases=0` or BLANK → blank rail, not falsely shown as 0%; explicit text may say "No assigned cases".
2. Numerator > denominator, negative values or mixed grain → data QA failure, not silent clipping of the underlying business metric.
3. Filter by payer/practice/month and test the rate remains weighted by assigned cases, never an average of payer percentages.
4. Test light and dark themes, legible text, 12 segments at smallest intended size, at least 4.5:1 text contrast for ordinary body text.
5. Verify RLS, exporting, mobile layout, keyboard focus, HTML alt-text substitute and static preference.
6. Benchmark 10 / 100 / 1000 Matrix rows: 1000 SVG text measures can be expensive. Use native conditional-format data bars if heavy.
7. No individual SVG segment should be promised to filter or have Power BI-native tooltip—it's one image.

## Alternatives / engineering comparison

| Requirement | Preferred approach | Why |
|---|---|---|
| Operational ranking across dozens of payers | **Native bar chart / Matrix data bars** | Direct sorting, keyboard interaction, drilling and native data labels |
| Compact status per one payer | **Native SVG measure** | Small footprint and branded presentation |
| Custom per-segment tooltip/cross-filter geometry | **Deneb** | Real mark-level data bindings/interactions, subject to approved visual setup |
| Rich CSS animations and layout | **HTML Content** | More styling freedom; check edition limitations, certification and cross-filter behavior |
| Zero animation / maximum accessibility | **Static Matrix + icons + rate** | Easiest audit/maintenance |

**Validation status:** Independent recipe created and checked for structural consistency; not executed in Power BI Desktop or Service. Do not label it a verified PBIP component.
