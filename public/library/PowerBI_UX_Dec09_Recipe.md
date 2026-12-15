# Dec 9, 2026 | Dynamic semantic SVGs

## Research
- Santhanalakshmi Ponnurasan, Workout Wednesday Week 49, posted December 8 (home archive): https://www.workout-wednesday.com/2026-week-49-power-bi-countdown-to-christmas/ . Original solution linked from challenge. An SVG measure draws 25 numbered ornaments; a disconnected real-time or preview switch changes the active day. Independent artwork and business adaptation included, not the original PBIX.
- Microsoft Card documentation, checked Dec 9: https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-card . Separate default and hover image sources; shared TrendSVG DAX UDF example adds labels and shading on hover. This is documented capability, not proof of a new December feature. Use built-in trend charts for ordinary trends; use generated image variants only for meaningful extra context. Keep essential details accessible without hover.
- Native Image visual: https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-image-visual .
- PBIR authoring reference: https://github.com/InsightfulAnalytics/PBI_Agentic_Dev/blob/main/plugins/pbip/skills/pbir-format/references/how-to/svg-in-visuals.md . Useful for agent-generated measure bindings and checking visual types, not a guarantee of runtime compatibility.

## Decision grammar
PBI-UX-079 enriched with countdown state. PBI-UX-117 is a semantic status board: item locations have stable domain meaning, unlike a linear sequence or arbitrary equal-unit chart. No connectors are drawn because the dataset does not establish dependencies. Only verified done events change completion state. Due count is not a planned percent of effort; status counts are unweighted and the denominator is the authorized scope. Completed early tasks may make done exceed due. At end of Dec 9, 10 due, 8 done, 2 overdue and 2 not due out of 12. At end of Dec 3, 2 due, 2 done (one early), 1 overdue. The historical sample assumes fixed task inventory, immutable deadlines, no reopens, and observed done days only through the snapshot. Real replay requires versioned scope, plan and status histories.

| Route | Strength | Limitation | Priority |
|---|---|---|---|
| Native Matrix with conditional icons | Drill, exact values, keyboard navigation | Less distinctive shape | A |
| Native Image + DAX SVG | Domain-shaped fixed geometry, no additional custom visual | SVG marks lack native independent selection and tooltips | B |
| Deneb | Mark-level interaction possible with proper identity and data contract | Additional spec and governance | B |
| Native Card default/hover images | Compact glance-to-detail without bookmarks | Hover unavailable on touch; export may omit hovered state | B |

## Project uses
- Fabric: validate data ingestion, transformation, model and release gates; use event evidence for state, not age.
- Business Central: map entity migration, reconciliations, owner approvals; weight only if weight definition is governed.
- Travel: map mastered entities to source systems; show approved data contracts / unresolved exceptions.
- AI agents: evaluation evidence across task families, security, tool reliability and economics; distinguish untested from failed, and don't use completion as proof of quality.

## Acceptance gates
1. Reconcile mark count to distinct authorized TaskID and native detail table. Compare due, done and overdue at day 1, 3, 9; no leakage of future completion date in replay. No scope removal by DAX ALL; verify two real RLS personas and embedded identity. Data category Image URL and supported visual binding must be verified in Desktop/Service/Embedded. Confirm date rollover and multi-selection behavior. Due policy end-of-day inclusive.
2. Preserve fixed mark positions under filters, label missing vs out of scope explicitly. Verify keyboard, touch, high-contrast and export; provide exact-value native table independently of image. Test long/escaped labels and XML/URI payload in production; no externally fetched SVG assets for starter. SVG cannot write back data or individually filter report.
3. Compare median time to find incomplete model gates and accuracy with the native Matrix baseline; use both layouts on same tasks, randomize order, record mistaken completion judgments. Measure report query/render timings using Performance Analyzer for 12/100/500 authorized tasks before selecting scale limit. Not tested here.
4. For hover cards, test initial state, hover, pointer exit, keyboard and touch, export, missing values and consistent scale; do not hide material metric status behind hover. Use Microsoft's linked implementation rather than invent unsupported PBIR paths. The hover design is a documented technique, not part of the executed browser demo.

## Contents and status
The offline HTML renders both the countdown (preview slider) and the business board (snapshot/historical replay switch). The DAX starter includes independent measures for both; not evaluated in DAX engine. CSV and prior cumulative package preserved. No creator art or commercial visual redistributed. Browser and archive checks are not Power BI runtime certification.
