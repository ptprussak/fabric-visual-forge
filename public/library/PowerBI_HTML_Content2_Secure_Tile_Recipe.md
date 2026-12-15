# HTML Content Secure 2.0 — themed KPI/exception tile repeater

**Catalog:** PBI-UX-050. **Visual runtime:** *HTML Content Secure* (Microsoft-certified edition; sanitizes unsupported markup/CSS). **Version:** 2.0, release announced September 29, 2026. **Status:** Independent starter recipe; not imported/tested in Power BI Desktop. Uses no JavaScript, iframes, external styles, or external fonts.

## Bindings

- Visual: **HTML Content Secure**, version **2.0**.
- Values: a DAX measure `[HTML Exception Tile]` that emits just one row's content.
- Context (internally stored as `sampling` in PBIR): `DimPayer[PayerKey]`, one distinct row per payer; renderable values must be in current filter/RLS context.
- Cross-filtering: turn on in formatting options and verify that clicking a tile selects the corresponding Context row. Do **not** infer cross-filtering solely from custom HTML event handlers.
- Report theme: theme CSS variables are exposed as `--pbi-theme-*`; test defaults and high contrast.

## DAX measure (illustrative)

```dax
HTML Exception Tile =
VAR PayerName = SELECTEDVALUE ( 'DimPayer'[PayerName], "Unknown" )
VAR SafeName =
    SUBSTITUTE (
        SUBSTITUTE (
            SUBSTITUTE ( PayerName, "&", "&amp;" ),
            "<", "&lt;"
        ),
        ">", "&gt;"
    )
VAR Rate = [Denial Rate]
VAR Valid = NOT ISBLANK ( Rate )
VAR RateText = IF ( Valid, FORMAT ( Rate, "0.0%" ), "No data" )
VAR State =
    IF ( NOT Valid, "unknown", IF ( Rate > 0.10, "critical", IF ( Rate <= 0.05, "good", "warning" ) ) )
RETURN
    "<div class='kpi-copy'>" &
    "<strong class='kpi-name'>" & SafeName & "</strong>" &
    "<div class='kpi-value'>" & RateText & "</div>" &
    "<span class='kpi-state'>" & State & "</span>" &
    "</div>"
```

Note: The demonstration escapes the most significant HTML delimiters in the payer label, but production pipelines should validate every inserted text field and add complete encoding policy (including attributes, if introduced). The 5% and 10% thresholds are **illustrative denial-rate thresholds**, not dynamically read from the KPI metadata; production must source thresholds from the governed definition.

## Visual formatting → Templates

**Row template** (one per Context row):

```html
<div class="kpi-tile">{{row}}</div>
```

**Body template** (once around all rows):

```html
<div class="kpi-grid">{{content}}</div>
```

## Visual formatting → Stylesheet

```css
#htmlContent .kpi-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
  gap: 10px;
  padding: 8px;
}
#htmlContent .kpi-tile {
  border: 1px solid var(--pbi-theme-fg-neutral-tertiary, #d6e3ef);
  border-radius: 8px;
  padding: 12px;
  background: var(--pbi-theme-bg, #ffffff);
  color: var(--pbi-theme-fg, #22334a);
}
#htmlContent .kpi-name { display:block; font-size:12px; }
#htmlContent .kpi-value { font-size:24px; font-weight:700; padding-top:4px; }
#htmlContent .kpi-state { display:block; font-size:12px; margin-top:6px; }
#htmlContent.pbi-theme-hc .kpi-tile {
  background: var(--pbi-theme-bg, #ffffff);
  color: var(--pbi-theme-fg, #000000);
  border-color: var(--pbi-theme-fg, #000000);
}
```

**Important:** The CSS variable names above were cross-checked against the [HTML Content 2.0 official theme-variable list](https://html-content.com/docs/theme-colors) on October 14, 2026. Fallback colors are explicit because the theme may not define every slot. High-contrast handling uses the documented `#htmlContent.pbi-theme-hc` class; let system forced-colors override normally. HTML/CSS rendering and Secure sanitization **still require validation inside Power BI**.

## Acceptance checks

1. Load at least 10 payers; visuals respond to slicer/tenant RLS and do not surface payer names that are not visible to the current user.
2. Check Secure sanitizer diagnostics: no unsafe tags/styles removed unintentionally. Test the separate Regular edition only with additional review.
3. Check keyboard focus, appropriate alt text for the container, and readable status without color cues.
4. Check visual exported to PDF/PowerPoint, at narrow desktop/mobile width, and under high-contrast themes.
5. Keep DAX result output small; consider native Matrix when many row cards or interactive filtering are required.

Sources: [HTML Content 2.0 release](https://html-content.com/blog/v2-release), [Visual Editions](https://html-content.com/docs/visual-editions), [PBIR authoring guide](https://html-content.com/docs/pbir-guide).
