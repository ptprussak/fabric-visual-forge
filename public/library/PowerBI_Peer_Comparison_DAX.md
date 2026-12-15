# Native Power BI / Deneb benchmark comparison recipe

**Pattern:** PBI-UX-047. **Status:** independent DAX starter, not run in Desktop, AAS or Fabric. The accompanying dataset is completely synthetic. All gap measures are **percentage points**, not percentage growth.

## Contract and security

Use an existing trusted `[Denial Rate]` measure at the business-defined claim grain and `[Eligible Claim Count]` for denominator/low-volume flags. `DimPayer[PayerKey]` must be unique. The separate benchmark selection dimension must be properly RLS-filtered; **do not** simply materialize a disconnected all-customer payer list that could leak names outside a customer's scope. Preserve all client/security filters while replacing only the payer facet. `REMOVEFILTERS` does not override RLS, but verify expected results under effective identities before release.

A safe approach is a security-aware disconnected comparison table, or a controlled peer-group table scoped to customer before selection. A selected benchmark payer unavailable under the current client filters must yield BLANK with an explanatory message.

## DAX measures

```dax
-- Existing business measures; define precisely in the semantic layer:
-- [Denial Rate] = DIVIDE([Denied Eligible Claims], [Eligible Claims])
-- [Eligible Claim Count] = DISTINCTCOUNT(FactClaim[ClaimKey])  -- only if claim grain/eligibility supports this

Selected Benchmark Payer Key =
SELECTEDVALUE ( 'Benchmark Payer'[PayerKey] )

Selected Benchmark Denial Rate =
VAR SelectedPayer = [Selected Benchmark Payer Key]
RETURN
IF (
    NOT ISBLANK ( SelectedPayer ),
    CALCULATE (
        [Denial Rate],
        REMOVEFILTERS ( 'DimPayer' ),
        TREATAS ( { SelectedPayer }, 'DimPayer'[PayerKey] )
    )
)

Denial Gap pp =
VAR ReferenceRate = [Selected Benchmark Denial Rate]
VAR CurrentRate = [Denial Rate]
RETURN
IF (
    NOT ISBLANK ( ReferenceRate ) && NOT ISBLANK ( CurrentRate ),
    ( CurrentRate - ReferenceRate ) * 100
)

Low Volume Flag =
IF ( [Eligible Claim Count] < 500, "Low volume", "" )
```

**Validation:** reference payer itself must show 0.00 pp; moving slicer should update every payer; client filters remain effective; unselected/out-of-scope benchmark shows no misleading 0; no zero/blank denominator; conditional color means positive is worse for **denial rate** but invert for NCR; performance at 10, 100, 500 payers; export to PDF and cross-filter behavior in Power BI Service.

## Deneb visual binding

Bind the fields exactly as `Payer`, `Denial Rate`, `Claims`, `Delta pp`, `Low Volume` in the Deneb **Values** role; bind `[Denial Gap pp]` aliased to `Delta pp` (precomputed in DAX, **not** recomputed in Vega). This is a Vega-Lite 5 specification designed for Deneb; it has only been JSON-syntax checked offline.

For a reference baseline that uses a payer ID field, the payer name displayed by the chart must still have a stable key in the model. If a visual element needs to cross-filter other visuals, explicitly enable Deneb's Power BI interactivity settings and validate selection handling; this starter does not claim verified cross-filtering.

**Sources:** [Workout Wednesday 2026 W25](https://www.workout-wednesday.com/pbi-2026-w25/), [Deneb v2 release](https://deneb.guide/blog/2-0-release).
