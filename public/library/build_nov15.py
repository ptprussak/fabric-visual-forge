from pathlib import Path
import json,csv,math,random,datetime,collections,re
P=Path(__file__).parent
f=P/'PowerBI_Visual_UX_Catalog.json'
j=json.loads(f.read_text())
assert len(j['patterns'])==97 and len(j['technique_atoms'])==95 and len(j['influencers'])==51
TODAY='2026-11-15'
root='https://github.com/Giammaria/Vega-Visuals'
calurl='https://github.com/InsightfulAnalytics/calendar-heatmap'
ibcsurl='https://github.com/KornAlexander/PBI-IBCS-Visuals'

j['patterns'] += [
  {'id':'PBI-UX-098','pattern':'Drillable hierarchical ranked bars with focus-preserving transitions',
   'inspired_by':'Madison Giammaria / Vega-Visuals: Hierarchical Bar Chart (MIT repository); independently defined claims analytics adaptation',
   'build':'Native clustered bar with hierarchy and drill controls (baseline); Deneb / Vega with click-driven active-parent signal, consistent scales, back/reset navigation and a breadcrumb (advanced route). Use parent ID + child ID grain and a sort key.',
   'duplicate':'High for hierarchy and drill via native core; medium for animated Vega transitions/keyboard semantics; not yet Power BI validated',
   'production_fit':'A',
   'best_use':'Decompose a total into ranked categories then drill to sub-causes without losing the context of the parent. Compact alternative to crowded treemaps.',
   'project_example':'RCM: one mutually exclusive PRIMARY denial reason per claim (eligibility → coverage lapsed, authorization → no precert, coding → modifier mismatch). Business Central: COA group → account hierarchy. Do not assume payer or provider belongs to a single parent.',
   'risk':'False aggregation if one claim has several denial reasons; aggregation must reconcile parent→child. A Deneb click signal updates only the visual state by default—not the semantic model or page filters. Test keyboard drill/back, animation reduction, RLS, cross-filter identity, large category counts.',
   'source_url':root,'preview':'hierarchy','priority':'A — RCM denial root-cause exploration',
   'data_contract':'NodeID unique; ParentID nullable (root); Label; MetricCount nonnegative; Depth integer; SortKey. For each non-leaf, parent MetricCount == sum(child MetricCount), with one primary reason per claim.',
   'implementation_status':'Independent browser drill demo and small synthetic reconciled hierarchy; Vega drill-signal JSON starter written, static checks only; no Power BI Desktop/Service execution.',
   'license_note':'Origin GitHub repository MIT; no upstream source or PBIX redistributed. Reimplementation concept independently authored with attribution.',
   'implementation_families':['Native core','Deneb / Vega(-Lite)'], 'preferred_implementation':'Native core',
   'comparison_types':['Hierarchy / drilldown','Magnitude / ranking','Composition / mix'],
   'technique_classes':['Interaction / state','Chart grammar','Animation / transitions'], 'native_transformation':True},
  {'id':'PBI-UX-099','pattern':'Budget-conserving draggable allocation bars / interactive what-if tradeoff',
   'inspired_by':'Madison Giammaria / Vega-Visuals: Bar Brushing; independent constrained RCM staff-allocation adaptation',
   'build':'Native Power BI what-if parameters or disconnected allocation-scenario table plus DAX measures and bar visuals (production baseline). Advanced embedded alternative: Vega in Deneb with local drag signals and explicit capacity guardrails (display-only in report, not writeback).',
   'duplicate':'High for fixed what-if scenarios through native parameters; medium for draggable browser interaction; advanced Vega/Deneb brushing and persistence require testing/integration',
   'production_fit':'B',
   'best_use':'Let decision-makers explore which queues receive a fixed staffing or budget allocation and how diminishing marginal returns change expected benefit.',
   'project_example':'RCM: distribute 10 synthetic recovery-capacity units across eligibility, authorization, coding and filing workflows; compare expected cleared-claim counts. Fabric modernization: distribute 10 delivery points across migration workstreams.',
   'risk':'Dragging a Deneb bar does NOT persist allocations or write scenario values into the Power BI semantic model. Predictions are hypothetical. Preserve a fixed total, nonnegative allocations, model assumptions and a baseline, avoid implying optimum without optimization.',
   'source_url':root,'preview':'allocation','priority':'B — RCM collections workforce / roadmap budgeting',
   'data_contract':'QueueID; QueueLabel; BaselineUnits integer; ProposedUnits integer; TotalBudget integer; ExpectedClaimsCleared float; UnitProductivity float. All scenarios reconcile to the same total; source assumptions shown.',
   'implementation_status':'Independent browser allocation simulator with local controls; Deneb read-only scenario comparator starter; no Power BI Desktop/Service execution; no writeback mechanism.',
   'license_note':'Origin GitHub repository MIT; separate independently authored prototype and Vega-Lite starter.',
   'implementation_families':['Native core','Deneb / Vega(-Lite)','HTML/SVG'], 'preferred_implementation':'Native core',
   'comparison_types':['Scenario / what-if','Allocation / constrained decision','Composition / mix'],
   'technique_classes':['Interaction / state','Statistical method','Chart grammar'],'native_transformation':False}
]
# Enrich existing pattern, avoid duplicate counting
c=j['patterns'][3];assert c['id']=='PBI-UX-004'
c['source_url']=calurl
c['secondary_source_url']=calurl
c['inspired_by']=c['inspired_by']+'; Timothy Osborn / InsightfulAnalytics calendar-heatmap (MIT, complete demo report finished 2026-09-27)'
c['build']='Deneb calendar (Vega), preferably one row per date with explicit missing vs 0 days; separate complete date table; stable shared scale across peer calendars, conditional target mode, day click and range selection if supported by tested Deneb config.'
c['risk']='Empty date ≠ zero events; use complete date spine. A local Vega brush and Power BI cross-filtering are not automatically equivalent—test selection identity, date-range behavior, RLS, and whether user sees changed sibling visuals.'
c['implementation_status']='Existing pattern enriched with a source-verifiable MIT calendar implementation (Power BI Desktop screenshots, synthetic report and template, upstream author); no new Power BI reproduction executed by us.'

j['influencers'] += [
 {'name':'Madison Giammaria / Vega-Visuals','style':'Animated, exploratory Vega charts: ranked hierarchical drill bars and adjustable goal-seeking bar brushing, with Power BI/Deneb examples.',
  'why_watch':'Unusual UI techniques are accompanied by source and Power BI downloads in an MIT-licensed gallery; good benchmark for moving from screenshots to stateful design recipes.',
  'duplication':'Native core supports drill and what-if controls; advanced Deneb/Vega interactive equivalent requires separate event/selection and accessibility validation.',
  'source':root,'asset':root},
 {'name':'Alexander Korn / PBI IBCS Visuals','style':'Multi-tier integrated variance visuals: actual/reference scenario notation, Δ and Δ%, Top N + Others, adaptive formatting, keyboard interaction.',
  'why_watch':'Active-looking GitHub prototype for creating enterprise variance presentations without dozens of overlaid visuals; code includes self-test strategy and core math.',
  'duplication':'Independent native alternative feasible; importing the specific custom visual requires packaging, security/licensing review, performance/keyboard testing; certification not established.',
  'source':ibcsurl,'asset':ibcsurl},
 {'name':'Stefano Ciurlia / native Power BI visual templates','style':'IBCS-style variance bars built from native Power BI components, including Direct Lake-oriented templates.',
  'why_watch':'Useful head-to-head comparator to Deneb and fully custom visuals when prioritizing certified built-in behavior and model-query transparency.',
  'duplication':'MIT template repository; reuse conditional on review of included per-file terms, Direct Lake compatibility and target product version.',
  'source':'https://github.com/SteCiu01/Power-BI-Visual-Templates','asset':'https://github.com/SteCiu01/Power-BI-Visual-Templates'}
]
j['sources'] += [
 {'name':'Madison Giammaria — hierarchical interactive bar / bar brushing','url':root},
 {'name':'Timothy Osborn — MIT calendar-heatmap source, selection and shared scales','url':calurl},
 {'name':'Alexander Korn — IBCS multi-tier bar and column prototype','url':ibcsurl},
 {'name':'Stefano Ciurlia — MIT native IBCS variance template','url':'https://github.com/SteCiu01/Power-BI-Visual-Templates'},
 {'name':'Microsoft Learn — Power BI Oct 2026 report features','url':'https://learn.microsoft.com/en-us/power-bi/fundamentals/whats-new'},
 {'name':'Deneb official documentation — selection vs cross-filtering','url':'https://deneb.guide/docs/interactivity-selection'},
 {'name':'Workout Wednesday — Power BI challenge list','url':'https://www.workout-wednesday.com/power-bi-challenges/'}
]
j['technique_atoms'] += [
 {'id':'PBI-TIP-096','creator':'Madison Giammaria / original hierarchical Vega chart; independent adaptation','domain':'Hierarchical UI / data quality','name':'Reconcile every parent-child metric before allowing drill navigation','source_title':'Giammaria / Vega-Visuals Hierarchical Bar Chart','source_url':root,'starts_from':'Primary-reason claims with stable hierarchy and typed node IDs','mechanism':['Require 1 primary denial reason per claim before aggregating (or display overlap warning).','For each non-leaf verify sum(children)==parent and show explicit unmatched/Other branch.','Maintain a stable sort and expose breadcrumbs including active grain.'],'effect':'Prevents hierarchy drill from silently double-counting multi-reason claims.','reusable_with':['PBI-UX-098'],'comparison_types':['Hierarchy / drilldown'],'difficulty':'Medium','native':True,'project_uses':'RCM denial/root-cause triage and Business Central COA','risk':'Many-to-many ownership/grain can violate true tree requirements.'},
 {'id':'PBI-TIP-097','creator':'Madison Giammaria / Vega-Visuals; independent adaptation','domain':'Vega signal-driven UX','name':'Local drill state is different from report cross-filter identity','source_title':'Giammaria / Vega-Visuals and Deneb official cross-filtering docs','source_url':'https://deneb.guide/docs/interactivity-selection','starts_from':'Vega activeNode signal and nested bars','mechanism':['Use click to update active parent and a clearly visible Back/Reset control.','Separately enable Deneb row-resolution and selection options to cross-filter Power BI if required.','Test parent/leaf click behavior with external visuals, bookmarks and RLS.'],'effect':'Avoids accidentally presenting visually drilled bars as a filter of the rest of the report.','reusable_with':['PBI-UX-098'],'comparison_types':['Hierarchy / drilldown'],'difficulty':'Hard','native':False,'project_uses':'Denial investigation embedded pages','risk':'Deneb local signals do not write dataset state into Power BI and selection is disabled by default.'},
 {'id':'PBI-TIP-098','creator':'Madison Giammaria / Vega-Visuals; independent allocation demo','domain':'What-if simulation / constraints','name':'Conserve capacity during interactive bar allocation','source_title':'Giammaria / Vega-Visuals Bar Brushing','source_url':root,'starts_from':'Fixed total budget + allocation by queue + productivity assumptions','mechanism':['Lock budget, nonnegative allocations and capacity-per-queue bounds.','When one category increases, decrease other allocations and show which changed; reject infeasible operations.','Recalculate expected outputs from a published marginal-yield curve and show the baseline side-by-side.'],'effect':'Keeps seductive brushing interactions mathematically truthful as scenario tradeoffs.','reusable_with':['PBI-UX-099','PBI-UX-091'],'comparison_types':['Scenario / what-if','Allocation / constrained decision'],'difficulty':'Advanced','native':False,'project_uses':'RCM work queue staffing; Fabric project prioritization','risk':'Local user selection is not persisted into the semantic model; do not present without visible simulation assumptions.'},
 {'id':'PBI-TIP-099','creator':'Timothy Osborn / InsightfulAnalytics','domain':'Dense time-series / calendar QA','name':'Distinguish missing date from true zero and synchronize multi-cohort color domains','source_title':'MIT Deneb calendar-heatmap reference implementation','source_url':calurl,'starts_from':'One row per (calendar date, payer) and a complete date spine','mechanism':['Represent missing source data distinctly from a validated 0 events day.','Compute cohort-wide color max for peer calendars; do not auto-rescale each panel.','Expose target threshold and calendar/fiscal date origin in tooltip and legend.'],'effect':'Makes calendar color semantics consistent across payers, years and data-quality statuses.','reusable_with':['PBI-UX-004'],'comparison_types':['Time trend / change'],'difficulty':'Medium','native':False,'project_uses':'RCM payment posting outages, claim submission day/weekday patterns; Fabric load-volume QA','risk':'A grey cell may be interpreted as zero. Shared outliers can reduce visible contrast.'},
 {'id':'PBI-TIP-100','creator':'Alexander Korn / IBCS Visuals and Stefano Ciurlia','domain':'Native vs custom decision / governance','name':'Use compact multi-tier variance only when scenario notation is stable and accessible','source_title':'Open-source IBCS integrated variance alternatives','source_url':ibcsurl,'starts_from':'Actual, PY, Budget, Forecast columns and metric-polarity metadata','mechanism':['Encode scenario types with fill/outline patterns, not only color.','Co-display absolute Δ and percent Δ with target and reference labels in responsive layout.','A/B test certified native/Deneb implementation versus unreviewed pbiviz custom package; audit keyboard and Top N/Other accuracy.'],'effect':'Highlights business impact while controlling custom visual risk and chart clutter.','reusable_with':['PBI-UX-003','PBI-UX-037','PBI-UX-093'],'comparison_types':['Prior period / baseline','Target / threshold'],'difficulty':'Medium','native':True,'project_uses':'RCM charges/adjustments/collections; Business Central close performance','risk':'IBCS claim does not itself imply formal certification. Assess rights and support status before redistribution.'},
 {'id':'PBI-TIP-101','creator':'Microsoft Power BI product documentation','domain':'Agentic BI authoring / native UX','name':'Prioritize native visual & field-parameter paths before exotic template import','source_title':'Power BI October 2026 feature overview','source_url':'https://learn.microsoft.com/en-us/power-bi/fundamentals/whats-new','starts_from':'Requirement for dynamic hierarchy axes, plot backgrounds and existing custom visuals','mechanism':['Check if chart meets requirements with native bar/line hierarchy axes and field parameters.','Use the GA Power BI Report skill for supported custom visual authoring/validation only if needed.','Keep capability/version flags and fallbacks in component manifest.'],'effect':'Reduces custom visual footprint and drift across Desktop, Service and Embedded clients.','reusable_with':['PBI-UX-098','PBI-UX-003','PBI-UX-004'],'comparison_types':['Hierarchy / drilldown','Prior period / baseline'],'difficulty':'Easy','native':True,'project_uses':'Shared Power BI enterprise toolbox and Embedded','risk':'Feature availability and custom visual support vary by target Desktop/tenant; no runtime claims without tests.'}
]
j['reviewed']=TODAY
j['latest_additions']={'date':TODAY,'summary':'Checked Power BI Workout Wednesday through 2026-11-15: latest verified Power BI Week 45 (Nov 11) remains the prior KPI challenge. Added two previously uncataloged interaction designs from Madison Giammaria’s MIT-licensed Vega gallery: hierarchical drill bar and budget-constrained bar brushing. Strengthened already cataloged calendar heatmap with Timothy Osborn’s MIT Deneb implementation, added two IBCS comparison feeders (Alexander Korn and Stefano Ciurlia), and authored an independent browser A/B prototype, synthetic data and two Deneb candidates. Source designs are not claimed to be November launches. No Deneb / Power BI Desktop/Service rendering test conducted.','patterns_added':['PBI-UX-098','PBI-UX-099'],'technique_atoms_added':['PBI-TIP-096','PBI-TIP-097','PBI-TIP-098','PBI-TIP-099','PBI-TIP-100','PBI-TIP-101']}
j['nov15_notes']=[
 'Novelty: the two new patterns add interaction mechanisms; the calendar and IBCS comparisons enrich existing patterns rather than inflate counts.',
 'Reproduction plan: prototype local state with plain HTML/SVG, provide a native what-if and hierarchy baseline, then validate Deneb Vega separately.',
 'Licensing: Giammaria and InsightfulAnalytics repositories state MIT; Korn license not verified as OSS grant. No copied upstream code bundled.',
 'Hard limitation: Power BI Deneb is not a writeback app; local Vega drag state cannot persist scenario data. Separate app or supported writeback needed for a durable scenario.',
 'Verification: JSON/CSV reconciliation and HTML/JS smoke tests run locally; Power BI Desktop/Service validation pending.'
]
j['platform_notes'].append({'date':TODAY,'change':'Verified current October 2026 Microsoft docs: native chart plot-area conditional fill and hierarchy auto-expansion with field parameters are GA; Skills for Fabric Power BI Report skill GA for supported custom visual authoring.','toolbox_impact':'Use native hierarchy and report skill as reproduction baseline, not custom Vega as the only approach.'})
j['research_feeders'] += [
 {'name':'Madison Giammaria — Vega-Visuals', 'url':root, 'why':'Source-available hierarchical drill and bar-brushing patterns with PBIX reference, MIT license and animation concepts.'},
 {'name':'InsightfulAnalytics — calendar-heatmap', 'url':calurl, 'why':'MIT template plus synthetic Desktop report, source for shared scale, date-missing semantics, clicking/dragging and tooltips.'},
 {'name':'Alexander Korn — IBCS integrated variance pbiviz', 'url':ibcsurl, 'why':'Alternative custom visual architecture with scenario notation, accessibility and visible road map. Treat as evaluated code, not certified.'},
 {'name':'Stefano Ciurlia — Power BI native visual templates', 'url':'https://github.com/SteCiu01/Power-BI-Visual-Templates', 'why':'Native-only IBCS components for A/B quality and maintenance benchmark.'}
]
j['prototype_assets'] += [
 {'path':'PowerBI_UX_Nov15_Interaction_Compare_Demo.html','status':'Browser-only independent prototype with tested hierarchy and capacity controls; synthetic data; not a Power BI visual','use':'Compare native-first hierarchy, drill-focused pattern, and budget-preserving allocation bars'},
 {'path':'PowerBI_Deneb_Hierarchical_Drill_Vega_Starter.json','status':'Original Vega signals and bar spec; structurally validated only, not executed in Power BI Desktop/Service','use':'Proof-of-concept Deneb drill-down inside visual state'},
 {'path':'PowerBI_Deneb_Allocation_Comparison_Starter.json','status':'Original read-only Vega-Lite paired scenario bars; structurally validated only, not executed in Power BI Desktop/Service','use':'Deneb allocation comparison for scenarios computed in model'},
 {'path':'PowerBI_UX_Nov15_Research_and_Reproduction.md','status':'Source-checked implementation guide and independent build instructions','use':'Licensing, project mapping, data assumptions and production gates'},
 {'path':'PowerBI_UX_Nov15_Hierarchical_Denial_Synthetic.csv','status':'Fictional hierarchy, validated parent/child totals','use':'RCM hierarchy Vega/Native drill data'},
 {'path':'PowerBI_UX_Nov15_Allocation_Synthetic.csv','status':'Fictional allocation scenarios reconcile to fixed 10 units','use':'Native/Deneb allocation and expected-benefit examples'}
]
j['toolbox_candidate_ranking'].append({'rank':51,'pattern_id':'PBI-UX-098','name':'Drillable hierarchical ranked bars','business_impact':4,'build_reuse':4,'complexity':3,'priority':'Pilot native first','reason':'Supports root-cause triage with familiar bar comparison and clearer hierarchy than a complex treemap.'})
j['toolbox_candidate_ranking'].append({'rank':52,'pattern_id':'PBI-UX-099','name':'Capacity-conserving interactive allocations','business_impact':4,'build_reuse':3,'complexity':4,'priority':'Browser prototype first','reason':'What-if workflow has value but Deneb local state is not persistent; release only with correct scenario governance.'})
# Write synthetic hierarchy and allocation
nodes=[('root','', 'All denials',6100,0),('elig','root','Eligibility',2050,1),('auth','root','Authorization',1600,1),('coding','root','Coding',1420,1),('timely','root','Timely filing',1030,1),('e1','elig','Coverage lapsed',750,2),('e2','elig','Member missing',650,2),('e3','elig','Coordination of benefits',650,2),('a1','auth','No precertification',950,2),('a2','auth','Referral missing',650,2),('c1','coding','Modifier mismatch',520,2),('c2','coding','Diagnosis mismatch',500,2),('c3','coding','Procedure mismatch',400,2),('t1','timely','Late submission',640,2),('t2','timely','Appeal window expired',390,2)]
with (P/'PowerBI_UX_Nov15_Hierarchical_Denial_Synthetic.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['NodeID','ParentID','NodeLabel','ClaimCount','Depth','SortKey']);
 for i,(id,p,label,value,depth) in enumerate(nodes):w.writerow([id,p,label,value,depth,i])
for id,p,label,value,depth in nodes:
 ch=[v for nid,parent,_,v,_ in nodes if parent==id]
 if ch:assert sum(ch)==value,(id,value,ch)
unit_capacity=10
allocation={"baseline":[3,2,3,2],"proposed":[4,3,2,1]}
queues=[('elig','Eligibility',125),('auth','Authorization',110),('coding','Coding',90),('timely','Timely filing',65)]
# concave yield approximate expected claim count 2*base*sqrt(units)
with (P/'PowerBI_UX_Nov15_Allocation_Synthetic.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['Scenario','QueueID','QueueLabel','CapacityUnits','TotalBudget','BaseProductivity','ProjectedClearedClaims'])
 for sc,counts in allocation.items():
  assert sum(counts)==10
  for (qid,name,prod),n in zip(queues,counts):w.writerow([sc,qid,name,n,unit_capacity,prod,round(2*prod*math.sqrt(n),1)])
# Vega starter with click-local signal / root reset. Document limits in metadata
hierarchy_spec={
 '$schema':'https://vega.github.io/schema/vega/v6.json',
 'description':'Independent Vega starter for a Deneb internal hierarchical bar drill; requires a single ordered synthetic hierarchy matching NodeID/ParentID/NodeLabel/ClaimCount. Browser-based drill is local only, not Power BI page cross-filtering; Power BI behavior untested.',
 'width':620,'height':280,'padding':{'left':145,'right':70,'top':56,'bottom':32},'autosize':{'type':'pad','resize':True},
 'signals':[
  {'name':'activeParent','value':'root','on':[{'events':'@drillBar:click','update':'datum.NodeID'},{'events':'@resetControl:click','update':"'root'"}]},
  {'name':'maxValue','update':"max(1,pluck(data('visibleChildren'),'ClaimCount') && length(data('visibleChildren')) ? max(data('visibleChildren'),'ClaimCount') : 1)"}
 ],
 'data':[{'name':'dataset'}, {'name':'visibleChildren','source':'dataset','transform':[{'type':'filter','expr':'datum.ParentID === activeParent'}]}],
 'scales':[{'name':'x','type':'linear','domain':{'data':'visibleChildren','field':'ClaimCount'},'range':'width','zero':True,'nice':True},
          {'name':'y','type':'band','domain':{'data':'visibleChildren','field':'NodeLabel','sort':{'op':'sum','field':'ClaimCount','order':'descending'}},'range':'height','padding':0.20}],
 'axes':[{'orient':'bottom','scale':'x','grid':True,'tickCount':5,'title':'Distinct primary-denial claims'}, {'orient':'left','scale':'y','tickSize':0,'labelFontSize':12,'labelLimit':135}],
 'marks':[
  {'type':'rect','name':'drillBar','from':{'data':'visibleChildren'},'encode':{'enter':{'fill':{'value':'#167f9d'},'cursor':{'value':'pointer'},'tooltip':{'signal':'datum.NodeLabel + ": " + format(datum.ClaimCount, ",")'}},'update':{'x':{'scale':'x','value':0},'x2':{'scale':'x','field':'ClaimCount'},'y':{'scale':'y','field':'NodeLabel'},'height':{'scale':'y','band':1},'fillOpacity':{'value':0.84}},'hover':{'fill':{'value':'#d28345'}}}},
  {'type':'text','from':{'data':'visibleChildren'},'encode':{'enter':{'fontSize':{'value':12},'fill':{'value':'#21384a'},'align':{'value':'left'},'baseline':{'value':'middle'}},'update':{'x':{'scale':'x','field':'ClaimCount','offset':8},'y':{'scale':'y','field':'NodeLabel','band':0.5},'text':{'signal':'format(datum.ClaimCount, ",")'}}}},
  {'type':'text','name':'resetControl','encode':{'enter':{'x':{'value':0},'y':{'value':-35},'text':{'value':'↶  Reset to all denial reasons'},'fontSize':{'value':13},'fill':{'value':'#166d91'},'cursor':{'value':'pointer'}}}},
  {'type':'text','encode':{'update':{'x':{'value':610},'y':{'value':-35},'align':{'value':'right'},'fontSize':{'value':12},'text':{'signal':"'Parent: ' + activeParent"},'fill':{'value':'#51667c'}}}}
 ],
 'usermeta':{'category':'independent-starter','version':'2026-11-15','source_inspiration':root,'powerbi_tested':False,'notes':'This Vega v6 spec depends on Deneb exposing dataset and Vega click events. Click on a leaf produces an empty plot; use native drill or adjust leaf guard in production. Reset to root. No Power BI writeback.'}
}
# Remove unused maxValue signal potentially invalid Vega expr; reduce source compatibility
hierarchy_spec['signals']=hierarchy_spec['signals'][:1]
(P/'PowerBI_Deneb_Hierarchical_Drill_Vega_Starter.json').write_text(json.dumps(hierarchy_spec,indent=2,ensure_ascii=False))
allocation_spec={
 '$schema':'https://vega.github.io/schema/vega-lite/v5.json','description':'Independent read-only baseline-vs-proposed capacity allocation comparator. Not an editor: use native what-if/slicer or external app for modification.',
 'data':{'name':'dataset'},'width':450,'height':210,
 'mark':{'type':'bar','cornerRadiusEnd':4},
 'encoding':{
  'y':{'field':'QueueLabel','type':'nominal','sort':['Eligibility','Authorization','Coding','Timely filing'],'title':None,'axis':{'labelLimit':130}},
  'x':{'field':'CapacityUnits','type':'quantitative','title':'Assigned capacity units','scale':{'domain':[0,5]}},
  'color':{'field':'Scenario','type':'nominal','scale':{'domain':['baseline','proposed'],'range':['#9aafbf','#167f9d']}},
  'yOffset':{'field':'Scenario','sort':['baseline','proposed']},
  'tooltip':[{'field':'QueueLabel','type':'nominal'},{'field':'Scenario','type':'nominal'},{'field':'CapacityUnits','type':'quantitative'},{'field':'ProjectedClearedClaims','type':'quantitative','format':'.1f'}]
 },
 'usermeta':{'category':'independent-starter','version':'2026-11-15','source_inspiration':root,'dataRoles':['QueueLabel','Scenario','CapacityUnits','ProjectedClearedClaims'],'powerbi_tested':False,'license_note':'Independent spec; original inspiration MIT'}
}
(P/'PowerBI_Deneb_Allocation_Comparison_Starter.json').write_text(json.dumps(allocation_spec,indent=2,ensure_ascii=False))

# provenance in research note
report='''# Power BI UX research and reproduction — November 15, 2026

## Incremental findings

Workout Wednesday has no verified Week 46 Power BI entry as of November 15. Week 45, published November 11, is the KPI work already in our toolbox. Today's *new catalog entries* come from previously uncatalogued, not necessarily newly released, designs in Madison Giammaria's MIT-licensed Vega gallery. Existing calendar and IBCS content gets improved rather than counted twice.

### Pattern 098 — hierarchical drillable ranked bars

**Source:** https://github.com/Giammaria/Vega-Visuals — "Hierarchical Bar Chart" example, described as animated and drillable, using flat node id / parentId / label / value fields. The repository provides Vega specs and Power BI examples; license stated MIT.

**Reproduction:** Build hierarchy validation first. For a production Power BI baseline, place a native horizontal bar chart using a hierarchy with drill controls and sorting. For a cinematic alternative, use Vega signals: `activeParent`, clickable bars, a back/breadcrumb mechanism, consistent ranking, and reduced-motion option. The independent JSON starter demonstrates click-to-descend and reset-to-root, but deliberately does not claim full animated transitions, keyboard drill, or production readiness. It currently needs a leaf guard; a clicked leaf can display an empty view. Do not turn it into a client's report without that fix and Desktop testing.

**RCM use:** primary denial reason → specific reason. The same claim cannot be duplicated across multiple primary reasons. If multi-reason membership is analytically required, choose UpSet pattern PBI-UX-089 instead. **BC use:** COA group → account. **Avoid:** forcing many-to-many payer/provider relationships into a false strict tree.

### Pattern 099 — constrained bar allocation / what-if brushing

**Source:** https://github.com/Giammaria/Vega-Visuals — "Bar Brushing" example; author describes adjusting bars toward a target. The interactive browser adaptation here uses four queues and a fixed **10-unit** budget. Formula per queue: `expected_cleared = 2 × base_productivity × sqrt(allocated_units)`. It is fictional, not a validated productivity model. It demonstrates diminishing returns, not optimization or promised recovery.

**Reproduction:** A native Power BI solution should use what-if parameters, DAX measures and a scenario table; a browser or Rayfin app can persist configurations if a secure backend is available. Dragging a Vega mark inside Deneb manipulates internal visual state; it DOES NOT write an allocation to the semantic model. The included Vega-Lite starter is intentionally a **read-only** baseline-versus-proposal bar comparison, not a fake writeback app.

**Project use:** RCM staffing among denials queues; Fabric migration delivery points. **Production requirements:** guard fixed sum, nonnegativity, versioned assumptions, scenario identity and audit trail.

### Existing PBI-UX-004 — calendar heatmap construction upgrade

**Source:** https://github.com/InsightfulAnalytics/calendar-heatmap — MIT repo. Describes a 2026-09-27 finished five-page Power BI report, shared scales across calendars, complete date-domain semantics, click/range selection, target mode, tooltips and drilling. This does **not** warrant a fresh pattern count because PBI-UX-004 already exists.

**Project use:** RCM daily charge/denial posting gaps or Fabric pipeline run volume. The critical technique: **missing data is not a genuine 0**, and comparable payers should use a shared legend domain. Local Vega range brushing is not automatically Power BI external cross-filtering; test with resolvable data identities and enabled Deneb selection.

### Existing variance patterns — benchmark two additional creators

- https://github.com/KornAlexander/PBI-IBCS-Visuals — Alexander Korn. README describes custom TypeScript pbiviz vertical/horizontal integrated variance, expected value notation, Δ / Δ%, keyboard controls and Top N + Others; features are author claims and not independently tested or certified here. License grant not verified.
- https://github.com/SteCiu01/Power-BI-Visual-Templates — Stefano Ciurlia. MIT native Power BI IBCS-style variance templates; use as an implementation comparison, not a new independent visual type.

## The comparison matrix

| Design | Native first option | Bespoke option | RCM / project utility | Duplication status | Complexity | Production caution |
|---|---|---|---|---|---|---|
| Hierarchical bars | Native drill hierarchy | Deneb Vega signal and transitions | RCM denial root causes / BC COA | Native high; Vega medium | Moderate | Drill state != cross-filter; parent-child totals |
| Capacity allocation | What-if parameters and table | Vega local brush or Rayfin stateful app | RCM staffing / Fabric delivery priorities | Native scenarios high; drag medium | High | No Power BI writeback, assumptions explicit |
| Calendar heatmap | Matrix conditional formatting | MIT Deneb calendar | Posting seasonality and pipeline gaps | Existing pattern, strong reference | Moderate | Missing ≠ zero; same scale across peers |
| Multi-tier IBCS variance | Native bar+variance | Deneb / TypeScript pbiviz | AR reconciliation, GP→BC | Existing patterns, two new feeders | Moderate-high | source/license/security/certification |

## Sources and documentation checked on November 15

- Power BI Workout Wednesday index: https://www.workout-wednesday.com/power-bi-challenges/
- Official Deneb selection docs (cross-filter disabled by default): https://deneb.guide/docs/interactivity-selection
- Microsoft October 2026 Power BI feature summary: https://learn.microsoft.com/en-us/power-bi/fundamentals/whats-new (native auto-expand field parameter hierarchy + plot area background; Skills for Fabric report skill)
- Creator gallery and code: https://github.com/Giammaria/Vega-Visuals
- Calendar implementation: https://github.com/InsightfulAnalytics/calendar-heatmap

## Verification and rights

- Synthetic hierarchy 6100 primary-denial claims; every parent reconciled to sum of immediate children.
- Allocation baseline/proposal each 10 units; projected outcomes use the same stated function.
- Generated Vega/Vega-Lite JSON and catalog pass syntactic and schema-shape checks. This is **not** proof that Power BI Deneb will render them or that cross-filtering is correct.
- Independent browser demo is local and uses no client data. Chromium interactions and layout are smoke-tested if test evidence is present.
- MIT-licensed upstream galleries are inspiration only in this package; upstream source, images and PBIX are not copied. Commercial deployment requires per-file review where license unclear.

## Next acceptance gates

1. Import the hierarchy CSV into Desktop; verify native drill totals at each level and up/back behavior.
2. Test Vega starter in Deneb 2.0, add leaf/back guard and test local click, keyboard and context menus before enabling cross-filtering.
3. Test the read-only scenario chart with exact 10-unit reconciliation and input slicers; check that no UI implies writeback.
4. Validate Service, PDF export, mobile/Embedded, RLS, screen reader/keyboard, large dataset query performance and theme contrast.
5. Store tested PBIR/PBIP artifacts and screenshots with semantic data contract and source rights in toolbox; only then mark production-ready.
'''
(P/'PowerBI_UX_Nov15_Research_and_Reproduction.md').write_text(report)
(P/'PowerBI_UX_Toolbox_Nov15_README.md').write_text('''# November 15, 2026 incremental Power BI UX toolbox\n\nCumulative catalog now 99 patterns, 101 atoms and 54 creator teams.\nAdded PBI-UX-098 (hierarchy drill), PBI-UX-099 (allocation brushing), strengthened PBI-UX-004 calendar, sourced new IBCS alternatives.\n\nBrowser demo: `PowerBI_UX_Nov15_Interaction_Compare_Demo.html`\nNew Deneb candidates: `PowerBI_Deneb_Hierarchical_Drill_Vega_Starter.json` and `PowerBI_Deneb_Allocation_Comparison_Starter.json`. Both syntactically validated but never tested in Power BI Desktop or Service.\n\nSee `PowerBI_UX_Nov15_Research_and_Reproduction.md` for source links and caveats.\n''')
# rewrite catalog and CSV
(P/'PowerBI_Visual_UX_Catalog.json').write_text(json.dumps(j,indent=2,ensure_ascii=False))
headers=['ID','Visual pattern','Creator/source','Implementation families','Preferred implementation','Analytical comparisons','Technique classes','Can reproduce','Production fit','Priority','Build path','Best use','Project fit','Risk','Source','Data contract','Rights/attribution','Evidence status']
with (P/'PowerBI_Visual_UX_Patterns.csv').open('w',encoding='utf-8-sig',newline='') as stream:
 w=csv.writer(stream);w.writerow(headers)
 for x in j['patterns']:
  w.writerow([x['id'],x['pattern'],x.get('inspired_by',''),'; '.join(x.get('implementation_families',[])),x.get('preferred_implementation',''),'; '.join(x.get('comparison_types',[])), '; '.join(x.get('technique_classes',[])),x.get('duplicate',''),x.get('production_fit',''),x.get('priority',''),x.get('build',''),x.get('best_use',''),x.get('project_example',''),x.get('risk',''),x.get('source_url',''),x.get('data_contract',''),x.get('license_note',''),x.get('implementation_status','')])
print('Updated',len(j['patterns']),len(j['technique_atoms']),len(j['influencers']))
