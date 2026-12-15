# Dependency adjacency and coverage calendar — December 11, 2026

## Provenance and comparison
- [Mike Bostock, Les Misérables (April 10, 2012)](https://bost.ocks.org/mike/miserables/): reorderable symmetric co-occurrence matrix. Our adaptation is **directed**, not symmetric.
- [David Bacci, Deneb Showcase, Force Direct Graph](https://github.com/PBI-David/Deneb-Showcase/blob/main/README.md): node-link pan, zoom, drag and directional arrows. Reference only; our browser graph uses fixed layout, not Bacci's force engine.
- [Ghoniem, Fekete and Castagliola, 2005](https://journals.sagepub.com/doi/10.1057/palgrave.ivs.9500092): controlled graph readability study; matrix advantages depend on task and density. Path tracing still calls for a node-link companion.
- [Beth Haysom / Lorna Brown, Dec 8 2026](https://www.workout-wednesday.com/2026w49tab/): Tableau calendar scaffold; adapt the expected-date principle, not the Tableau constant-join implementation.
- [Microsoft Show items with no data](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-show-items-no-data), [conditional formatting](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-conditional-table-formatting), [lineage scope](https://learn.microsoft.com/en-us/power-bi/collaborate-share/service-data-lineage), [Deneb dataset](https://deneb.guide/docs/dataset).

## Native matrix — PBI-UX-118
Import `PowerBI_UX_Dec11_Dependency_Cells.csv` as `Dependency Cells`. One row per directed authorized pair; text fields must not be summarized. Sort Source by SourceOrder and Target by TargetOrder; rows Source, columns Target. Turn off row/column subtotals and grand totals. Use these measures (separate measures, not one combined query):

```dax
Cell Mark = SELECTEDVALUE('Dependency Cells'[Mark], "")
```
```dax
Cell Fill =
SWITCH(SELECTEDVALUE('Dependency Cells'[State]),
 "Direct edge", "#137C80", "No direct edge", "#E8EEF2",
 "Unknown", "#F0C575", "Not applicable", "#C6D1D9", "#FFFFFF")
```
```dax
Cell Font = IF(SELECTEDVALUE('Dependency Cells'[State]) = "Direct edge", "#FFFFFF", "#213E50")
```
```dax
Direct Edges = CALCULATE(COUNTROWS('Dependency Cells'), KEEPFILTERS('Dependency Cells'[State] = "Direct edge"))
```
```dax
Unknown Pairs = CALCULATE(COUNTROWS('Dependency Cells'), KEEPFILTERS('Dependency Cells'[State] = "Unknown"))
```
Bind Cell Mark as Values, conditional background/font color by field value. Legend and directions must be labeled. Source and Target are distinct roles. Use separate scoped slicers if required; use the CSV for first pilot, not a tenant-wide Cartesian product. In production, define pair authorization before generating the grid (including metadata/RLS), use immutable IDs, snapshot timestamp, coverage provenance per outgoing source and scoped absence; multiple evidence records must be deduped before joining. Do not infer transitive edges from direct cells. Use graph traversal separately for impact analysis, with cycle handling and incomplete discovery warning. Native matrix is the simplest audit view; Deneb offers precise glyph geometry. Node-link is preferable for tracing paths.

## Deneb starter
Bind Source, Target, SourceDomain, TargetDomain, State, Mark (all Don't summarize) to Values; paste `PowerBI_Deneb_Dec11_Adjacency.json` as Vega-Lite. The dataset name is `dataset`. Explicit sort arrays reflect this synthetic model; replace with the new domain order for other models. Test field names, visual row limits, filter identity, tooltips, exports, keyboard navigation and RLS. Power BI runtime not executed; no promise of interactive selection or identical formatting.

## Calendar scaffold — enrich PBI-UX-004
Import `PowerBI_UX_Dec11_Calendar.csv` as `Coverage Calendar`; Week and DayOrder integer, Date date, Runs nullable integer. Sort Weekday by DayOrder. Matrix rows Week, columns Weekday; value = display measure, conditional color = state fill. In production, construct entity × expected date rows only for authorized applicable entities, join one aggregated observation per expected grain and maintain ingestion completeness independent of event count. A complete monitoring day with no events can legitimately be zero; an incomplete day must remain unknown. A schedule is not telemetry. Do not turn missing rows into zeros with COALESCE until completeness is established. Show Items with No Data alone is not a substitute for a schedule/evidence model; check relation path, field ordering, performance.

```dax
Day Mark =
VAR st = SELECTEDVALUE('Coverage Calendar'[State])
RETURN SWITCH(st,
 "Observed activity", FORMAT(SELECTEDVALUE('Coverage Calendar'[Runs]), "0"),
 "Observed zero", "0", "Missing telemetry", "?", "Not scheduled", "—", BLANK())
```
```dax
Day Fill = SWITCH(SELECTEDVALUE('Coverage Calendar'[State]),
 "Observed activity", "#137C80", "Observed zero", "#DCECF0",
 "Missing telemetry", "#F0C575", "Not scheduled", "#E8EEF2", "#FFFFFF")
```
```dax
Scheduled Days = CALCULATE(COUNTROWS('Coverage Calendar'), KEEPFILTERS('Coverage Calendar'[State] <> "Not scheduled"))
```
```dax
Observed Days = CALCULATE(COUNTROWS('Coverage Calendar'), KEEPFILTERS('Coverage Calendar'[State] IN {"Observed activity", "Observed zero"}))
```
```dax
Telemetry Coverage = DIVIDE([Observed Days], [Scheduled Days])
```
With multiple entities these are entity-days, not distinct dates. Set coverage measure percent format; zero denominator remains blank. Use matching font color conditional formatting (white only for observed activity); disable totals.

## Acceptance gates
Synthetic baseline: 10 nodes, 100 ordered pairs, 13 direct edges, 68 scoped absent, 9 unknown, 10 excluded self-pairs. Audit report has two incoming observed edges and 9 unknown outgoing pairs. No reverse edge invented. Calendar: 28 dates, 20 scheduled, 17 observed (14 activity, 3 zero), 3 missing, 8 not scheduled, coverage 85%. Filter and reorder should not change direct edge count or reverse directions. Missing and zero must stay distinguishable without color. Validate RLS in Desktop and Service for both endpoint roles; no unauthorized node labels, pair or totals. Performance gate: compare native Matrix vs Deneb for selected 10/50/100-node scopes, record render/query time and row truncation; never build tenant-wide N² without explicit limits. Test exports and accessible names, mobile, Embedded and actual source scan semantics. No deployments or charges.

## Actual execution
See `test_dec11.py` and `PowerBI_UX_Dec11_Test_Results.txt`. Browser comparison is independent offline HTML, not PBIX/PBIR or a validated DAX execution. Creator code/artwork not copied. Judgments A/B are pilot suitability, not production certification.
