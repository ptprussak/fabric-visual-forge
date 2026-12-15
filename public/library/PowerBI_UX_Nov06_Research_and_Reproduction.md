# Power BI Visual UX Toolbox — Research and reproduction notes

**Research review:** Friday, November 6, 2026  
**Existing catalog:** 88 visual patterns / 73 technique atoms / 48 creators or source teams.  
**Updated catalog:** 91 visual patterns / 81 technique atoms / 50 creators or source teams.  
**Added:** PBI-UX-089–091, PBI-TIP-074–081, two additional source teams, and three independent Vega-Lite chart starters.

## Fresh discovery — a design brief, not a new visual launch

Workout Wednesday **Week 44 was posted November 4, 2026**. It does not introduce a normal recreate-this-chart challenge; it publicizes the **2027 Power BI Dataviz World Championships**. Microsoft's official **Round 1 investment challenge** appeared November 5, 2026 (verified November 6). The fictional Pillow & Key hotel business operates 165 hotels in four brands. Contestants choose one brand and must recommend at least three initiatives, including at least one growth initiative, fit a budget, show impacts through 2032 and explain risks. The official competition requires at least four built-in visuals; its Round 1 deadline is **November 18, 2026**.

* Official source: https://www.workout-wednesday.com/pbi-2026-w44/
* Official detailed rules and dataset links: https://community.fabric.microsoft.com/blog/community_blog/power-bi-dataviz-world-champs-2027--round-1/5390883
* **Caution:** The project-specific decision-board prototype in this package uses invented RCM project data. It is **not** based on the contest's datasets and does **not** qualify as a competition submission. No participant design is being claimed or duplicated.

The useful insight for our Power BI UX toolbox is a **decision-portfolio visual grammar**: simple analyses to understand the baseline, followed by a transparent budget-constrained choice and a view of excluded alternatives. This is a distinct analytical goal from ranking a list of KPIs.

## Three additions: analytical use, reproduction and trade-offs

| Pattern | Creator / evidence | What is different | Independent reproduction path | Project fit | Approval blockers |
|---|---|---|---|---|---|
| **PBI-UX-089: UpSet exact set intersection** | Samuel Gratzl's UpSet.js grammar, Power BI visual, and data role documentation | Instead of circles/Venn or summing denial categories, gives exact-combination counts and which binary reason sets define each bar | Pre-aggregate by distinct ClaimID and bitmask; Deneb vertically aligned bar + dot matrix; native Matrix + bar fallback | RCM claims with multiple reasons/edits; identify common rule bundles | Data grain and overlap/denominator QA; commercial license for using the original UpSet.js vendor visual |
| **PBI-UX-090: Censored payment survival curves** | Office Solution AI Labs cohort + Kaplan–Meier marketplace visualization | Adds right-censored open claims to time-to-event comparisons instead of paid-only average delay | Precompute Kaplan–Meier event-time series, render steps with Deneb; native line fallback if precomputed | RCM payer payment lag and claim-age analysis | Event semantics, censoring assumption, late-opened claims, reversals/partial pay, enough at-risk claims in the tail |
| **PBI-UX-091: Budget portfolio choice board** | November 5 official 2027 Dataviz World Champs investment brief by Microsoft / Shannon Lindsay | Moves from observational report to explicit what-if project selection under budget and growth constraints | Native parameter + cost/benefit scatter + selected-project list; optional scenario enumeration/optimization upstream; original browser demo | Fabric/Databricks/RCM modernization roadmap, PMO intake | NPV/discounting, risk, dependencies, exclusions, constraints, forecast evidence and board disclosure |

### Pattern PBI-UX-089: exact versus inclusive intersections

Vendor documentation: https://upset.js.org/integrations/powerbi/ (data roles *Elements*, *Sets*, *Attributes*). This original implementation is offered under AGPLv3 for private/academic use; its published terms direct **commercial use to a commercial license**. Microsoft Marketplace also identifies the Samuel Gratzl Venn/Euler visual as certified but warns that commercial UpSet.js use requires a commercial agreement: https://marketplace.microsoft.com/en-us/product/WA200002019.

The **Deneb file included here is an independently written basic Vega-Lite composition**, not a repackage or fork of UpSet.js. Do not assert that it inherits the upstream vendor's certification, cross-filtering or full functionality.

**Grain and reconciliation:** the synthetic claim table has 1,200 unique ClaimIDs with a set of 0–5 reasons. Every claim with one or more reasons belongs to exactly one *exact* intersection. The chart shows only the 12 largest combinations; the omitted combinations are counted separately. Summing each reason's *inclusive* claim total would double count overlapping claims. Since the aggregate repeats a combo count on each reason row, the top chart uses `max(ComboCount)` per ComboKey, never sum.

**Deneb field mapping:** `ComboKey` (sortable text) and `ComboCount` for the top bars; `Reason`, `Member`, `FirstMember`, `LastMember`, and `ComboLabel` for the lower matrix. One aggregate row per ComboKey × Reason. Attach fields to the Deneb `dataset` role. Plot marks currently do not implement Power BI cross-filter identity—test carefully before production.

**Native fallback:** separate sorted exact-combination horizontal bars and Matrix (rows = reasons, columns = combination ranks) using conditional formatting and a tooltip. Less visually cohesive; easier for production maintenance, export and accessibility.

### Pattern PBI-UX-090: right-censored first-payment curve

Vendor inspiration (freemium/paid custom visual): https://marketplace.microsoft.com/en-us/product/officesolution1640276900203.cohort-retention-heatmap. Its combined heatmap/curve functionality is the inspiration; no vendor implementation has been copied.

**Estimand:** `S(t) = P(first positive payer payment not yet observed by elapsed day t)`. At event day `t`: `S(t) = S(t-) × (1 − d_t/n_t)`, with `d_t` observed first payments and `n_t` submitted claims still at risk immediately before the event. A claim with no first payment by November 6, 2026 is right-censored at its observed age. **This is neither percent of unpaid AR dollars nor probability of final claim settlement.**

**Precomputed data contract:** `Payer, Day, UnpaidProbability, FirstPaymentCumulative, AtRisk, Events, Censored`. The starter Deneb Vega-Lite visual uses `step-after` line interpolation, with percentage scale and at-risk/tooltips. The accompanying 1,080-claim fictional event dataset is only a way to reproduce aggregate calculation.

**Power BI architecture:** prefer precomputed survival aggregates in Databricks/Fabric/Synapse or an import model over running expensive risk-set iterations as a measure across hundreds of millions of transactions. Validate the claim-event table, time zone and after-period adjustment windows, claim status, reversals and eligibility for payment. For meaningful comparisons, stratify or adjust for specialty, payer mix, charge size and patient/insurance responsibility. Do not imply the illustrative survival differences are real.

### Pattern PBI-UX-091: portfolio constrained decision view

Original public brief: https://community.fabric.microsoft.com/blog/community_blog/power-bi-dataviz-world-champs-2027--round-1/5390883. The fictional example in this toolbox is **for RCM/Fabric investment planning**, not the contest's hotel project.

**Question:** given a budget and mandatory future-growth component, which set of projects gives the strongest risk-adjusted expected outcome under documented assumptions? A single scatterplot does not make the decision. It must be paired with cost utilization, selected/omitted projects, future growth coverage, material dependencies, optimistic/base/downside cases and the assumptions that affect the ranking.

**Standalone demo:** seven fictional initiatives, adjustable budget, at least three investments, optional growth condition, and exhaustive enumeration of 128 subsets. Toy objective is `Σ(value × (1 − risk))`; **not NPV**, does not include timing, mutually exclusive options, causal evidence, resource constraints, dependencies or scenario correlations. Therefore it is only a reproducible *UX prototype*.

**Native Power BI plan:** one disconnected initiative/selection dimension, what-if budget parameter, cost/estimated-value scatter, selected-initiative table and an upstream precomputed scenario table or solver-produced feasible portfolio set. Build a `PortfolioScenario` table with candidate subset, expected NPV, cost, resource utilization, benefit by year, minimum investment constraints and growth flag. Use an agent to document every modeling assumption, not to invent results.

## Tested versus not tested

**Validated by code locally:** 91 unique visual IDs, 81 unique technique IDs; source claim counts; UpSet exact-combination subtotals; 1,080 unique first-payment synthetic claim events; survival probabilities within [0,1] and nonincreasing per payer; 7 initiatives; Vega-Lite JSON parses; HTML/JS syntax static checks; contents of the ZIP.

**Not executed:** Deneb inside Power BI Desktop/Service, actual cross-filter/cross-highlight behavior, keyboard access and screen readers, PDF/PowerPoint export, large datasets, Direct Lake/DirectQuery performance, production Power BI Embedded environments, RLS or accessibility audit. The browser demo represents the analytical visual idea, **not a PBIP/Power BI export**.

## Reproducible assets

* `PowerBI_UX_Nov06_Visual_Compare_Demo.html` — independent interactive browser comparison (exact overlap, payer survival, budget scenario).
* `PowerBI_Deneb_Exact_Intersections_Starter.json` and two `PowerBI_RCM_Intersection_*.csv` files.
* `PowerBI_Deneb_Censored_Payment_Curve_Starter.json` and two `PowerBI_RCM_Payment_Survival_*.csv` files.
* `PowerBI_Deneb_Investment_Tradeoff_Starter.json`, `PowerBI_Investment_Portfolio_Synthetic.csv`.
* `PowerBI_Visual_UX_Catalog.html`, `.json` and `PowerBI_Visual_UX_Patterns.csv` — updated full catalog.

## Production recommendation in our project portfolio

1. **RCM payer analytics:** pilot exact denial intersections first. This is high-actionability and aligns naturally with both FactCharges/encounter relationships and denial-code mapping; verify whether the target grain is claim, encounter, claim line or remittance adjustment before counting anything.
2. **RCM time to payment:** prototype Kaplan–Meier second, with a validated event model and censoring model before UI polishing. Compare against naïve paid-only median lag to quantify selection bias.
3. **Fabric / Databricks roadmap:** portfolio decision board third, because its primary value is prioritization transparency across architecture investments. Prioritize a trustworthy source of cost, risk and long-run benefit over animated layout.

This is a living research index, not a set of ready-to-ship production Power BI custom visuals.
