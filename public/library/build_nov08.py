from pathlib import Path
import json,csv,math,random,datetime,collections,zipfile
P=Path(__file__).parent
J=json.loads((P/'PowerBI_Visual_UX_Catalog.json').read_text(encoding='utf-8'))
assert len(J['patterns'])==91 and len(J['technique_atoms'])==81
J['reviewed']='2026-11-08'
J['latest_additions']={
 'date':'2026-11-08',
 'summary':'Two distinct, previously uncataloged styles: (1) predictive-interval forecast fan with explicit confidence coverage (older visual grammar, new independent RCM starter) and (2) compact finance/operations statement grid with low-cardinality model feeds and visual-side layout, inspired by Timothy Osborn / BI Nexus MIT repository. Newly published on Nov 5: Cristóbal Salcedo vega-for-agents schema-derived Vega/Vega-Lite catalogs and pre-release CI checks, now recorded as an agent authoring QA tool, not miscounted as a visual. Original synthetic examples and specs included, but no Power BI Desktop/Service execution.',
 'patterns_added':['PBI-UX-092','PBI-UX-093'],
 'technique_atoms_added':['PBI-TIP-082','PBI-TIP-083','PBI-TIP-084','PBI-TIP-085']}
J['nov08_notes']={
 'freshness':'Research completed 2026-11-08. vega-for-agents article was published 2026-11-05; InsightfulAnalytics source is a repository discovery, not asserted to have been released Nov 8. Prior Nov 4 Week44 competition kickoff still not mistaken for chart challenge.',
 'comparative':'Fan ≠ three arbitrary forecast scenarios: bands need credible quantiles and calibration. Matrix ≠ existing finance waterfall; it is high-density, low-query-cardinality statement display. Existing native lines/matrix remain preferred when their behavior suffices.',
 'validation':'Synthetic forecast values obey P05 ≤ P25 ≤ Median ≤ P75 ≤ P95, have explicit Nov 2026 as-of boundary and three scenarios. Synthetic reconciliation grid ties NetCharges = GrossCharges − Adjustments, EndingAR = OpeningAR + NetCharges − Collections in each cohort. New Vega-Lite JSON files parse. Desktop performance/HTML browser accessibility/Power BI RLS/Embedded/export not tested.',
 'license':'Original specs and browser sketches are independently generated. InsightfulAnalytics templates are MIT; credit creators for upstream design. The recently published vega-for-agents catalogs MIT and source component licenses differ; no upstream code was copied.'}
J['patterns']+= [
 {'id':'PBI-UX-092','pattern':'Predictive-interval fan chart: historical actuals, median forecast and calibrated uncertainty bands',
  'inspired_by':'Forecast fan-chart visual vocabulary; related Vega/Deneb fan examples in CodeWithBehnam gallery; independent statistical and visual adaptation',
  'build':'Deneb / Vega-Lite layered actual line, forecast median and nested 50%/90% prediction-interval areas. Native line chart with high/low error-bar layers is a partial fallback; conventional line + separate range table is safest for simple models. One scenario selected at a time.',
  'duplicate':'Medium (original Vega-Lite starter with synthetic forecast quantiles; forecast calibration is out of scope)',
  'production_fit':'A',
  'best_use':'Show uncertainty, not merely optimistic/base/pessimistic lines, when budget, cash collection or operating forecast quality is a management decision.',
  'project_example':'RCM: monthly cash collections or days-in-AR forecasts: actual through Nov 2026, predictive median and 50%/90% future ranges. Compare a delayed-payer-remittance scenario and identify minimum cash headroom.',
  'risk':'Uncalibrated bands are decorative rather than honest probability intervals. Quantiles must come from a defensible predictive model or scenario ensemble; intervals are predictive, not confidence intervals around mean. Do not claim 90% coverage without backtesting. Absolute/negative dollars, selected scenario and tooltip units must be controlled.',
  'source_url':'https://www.visualizing.org/fan-chart',
  'data_contract':'One row per Scenario, Month; Actual (historical), Median, P05,P25,P75,P95 (future). Order P05≤P25≤Median≤P75≤P95; selected scenario only via slicer. Actual and projected phases do not overlap unless intended bridge. All values are synthetic.',
  'license_note':'Chart grammar independently implemented; no creator code, screenshot, data, or branded asset copied; creator aggregator only a discovery source, per-spec licenses must be checked.',
  'preview':'forecastfan','priority':'A — strategic forecasting pilot','implementation_status':'Independent Vega-Lite starter and 3-scenario monthly synthetic CSV generated and structurally checked; no validated predictive coverage or Desktop/Service execution.',
  'implementation_families':['Deneb / Vega(-Lite)','Native transformed / hack','Native core'],'preferred_implementation':'Deneb / Vega(-Lite)',
  'comparison_types':['Time trend / change','Target / threshold','Distribution / spread','Narrative / context'],
  'technique_classes':['Chart grammar','Statistical method','Validation / QA'], 'native_transformation':False},
 {'id':'PBI-UX-093','pattern':'Compact reconciled operating statement: financial/RCM grid with in-cell comparison bars',
  'inspired_by':'Timothy Osborn / InsightfulAnalytics BI Nexus — MIT Deneb P&L statements and showcase (source-backed visual architecture)',
  'build':'Feed a small, secured statement rowset with native DAX measures for base figures. Deneb renders fixed row order, values, targets, prior period, exception flags and compact in-cell comparison bars; native Matrix is fallback. For performance-optimized variant, move presentational row arithmetic/formatting into Vega, preserving semantic model control over security and core measure definitions.',
  'duplicate':'Medium–hard (independent small statement starter; performance variant requires model-specific row registry, secure aggregation and tie-out)',
  'production_fit':'A',
  'best_use':'Dense management scorecards where transaction-scale models meet many repeated calculations, subtotals, mixed formats and context-rich comparisons.',
  'project_example':'RCM: Gross charges → contractual/noncontractual adjustments → net charges → payments → closing AR; alongside target/prior and reconciled signed values. Dynamics GP→BC: close/consolidation P&L or AR bridge by COA.',
  'risk':'Repo author reports substantial Performance Analyzer improvements in a specific 74.9M-row model; results are NOT a general benchmark. Standard Power BI Matrix may be faster for simple layouts. Deneb visual-side calculations can create semantic inconsistencies, disable native accessibility/export conveniences and complicate RLS testing. Every subtotal must tie to model measures after slicer/RLS context.',
  'source_url':'https://github.com/InsightfulAnalytics/Deneb',
  'data_contract':'MetricID,RowOrder,Label,Category,Value,Prior,Target,BarShare,IsSubtotal,Unit; model-safe aggregate rowset per selected customer, period, role, and currency. Verify sign conventions and AR reconciliation with semantic measures.',
  'license_note':'Upstream repository MIT with designer credits, but our Deneb starter/fictional figures are independent. Preserve attribution for any upstream template reuse.',
  'preview':'statement','priority':'A — performance/accuracy A-B pilot','implementation_status':'Original reference source, claimed performance and PBIP showcase verified; independent compact visual starter and synthetic reconciled CSV prepared; no Power BI Desktop/Service benchmark executed.',
  'implementation_families':['Deneb / Vega(-Lite)','Native core','Native + DAX/SVG'],'preferred_implementation':'Deneb / Vega(-Lite)',
  'comparison_types':['Reconciliation / bridge','Prior period / baseline','Target / threshold','Exception / triage'],
  'technique_classes':['Semantic / hierarchy logic','Chart grammar','Validation / QA','Workflow / authoring'], 'native_transformation':False}
]

def atom(id,creator,domain,name,source_title,source_url,starts_from,mechanism,effect,reusable_with,comparison_types,difficulty,native,project_uses,risk):
 return dict(id=id,creator=creator,domain=domain,name=name,source_title=source_title,source_url=source_url,starts_from=starts_from,mechanism=mechanism,effect=effect,reusable_with=reusable_with,comparison_types=comparison_types,difficulty=difficulty,native=native,project_uses=project_uses,risk=risk)
J['technique_atoms'] += [
 atom('PBI-TIP-082','Independent implementation; forecast fan visual vocabulary','Statistical chart grammar','Nest predictive quantile bands behind a median line', 'Forecast fan chart explanation','https://www.visualizing.org/fan-chart','Separate historical line plus forecast median and quantiles',['render P05–P95 behind P25–P75','use identical month scale for actual and forecast','draw median over translucent bands','carry interval meaning and horizon in tooltip'], 'Shows plausible result ranges without replacing point estimates.', ['PBI-UX-092'],['Time trend / change','Distribution / spread'], 'Medium',False,'RCM cash receipts, days-in-AR scenario forecasts, Fabric capacity demand ranges.','Do not label percentiles as confidence in the mean; ensure predictive quantile ordering and calibration.'),
 atom('PBI-TIP-083','Independent implementation; predictive-statistics QA','Model QA','Backtest uncertainty-band coverage and disclose forecast cut date','Forecast fan chart explanation','https://www.visualizing.org/fan-chart','Quantile time series that might look precise but is not yet validated',['hold out historical origins','measure empirical P05–P95 coverage and interval width','compare by payer/specialty/horizon','disclose forecast as-of and scenario definition'], 'Makes visual uncertainty meaningful rather than decorative.', ['PBI-UX-092'],['Time trend / change','Distribution / spread'], 'Hard',False,'Report payer collections forecast uncertainty with empirical coverage and scope.','Small samples, nonstationarity and correlated residuals can cause apparent coverage to be misleading.'),
 atom('PBI-TIP-084','Timothy Osborn / BI Nexus architectural pattern','Performance-aware visual grammar','Query a small row registry instead of an expensive cell-by-cell statement','InsightfulAnalytics Deneb templates','https://github.com/InsightfulAnalytics/Deneb','Dense mixed-format Matrix and repeated SWITCH/calculation-group cells',['query only secure base measures for compact statement rows','format and render rows/columns in Vega','keep row registry and sign rules versioned','time both alternatives under the same workload'], 'Potentially lower redundant model-query work for some complex statement reports.', ['PBI-UX-093'],['Reconciliation / bridge','Target / threshold'], 'Hard',False,'RCM revenue/adjustment/payments/AR statements and GP→BC COA consolidation.', 'Not universally faster; author-only benchmark requires independent measurement and security-tieout.'),
 atom('PBI-TIP-085','Cristóbal Salcedo / CSalcedo DataBI','Agentic authoring QA','Select schema-pinned Vega/Vega-Lite vocabulary and run CI before import','vega-for-agents release (2026-11-05)','https://csalcedodatabi.com/blog/vega-for-agents/','Agent-generated Deneb JSON with plausible but nonexistent properties',['resolve correct $schema version','validate mark/encoding/transform vocabulary against pinned schema','run pre-release check_repo.py on candidate specs','retain runtime render test and Deneb-specific field-binding tests'], 'Reduces syntax hallucinations and schema-version mixing in generated visuals.', ['PBI-UX-092','PBI-UX-093'],['Navigation / selection'], 'Medium',False,'Integrate with VS Code visual-authoring agent; reject malformed specs before PBIR packaging.','v0.2.0 pre-release: catalogs/checks functioning, skills/plugin drafts; schema validation does not prove rendering or Power BI interoperability.')
]
J['component_authoring_tools'].append({
 'name':'CSalcedoDataBI vega-for-agents (2026-11-05)', 'type':'Agentic Vega/Vega-Lite schema QA; pre-release', 'license':'MIT for project; upstream Vega components have separate licenses',
 'source':'https://github.com/CSalcedoDataBI/vega-for-agents', 'what':'Pinned Vega and Vega-Lite v5/v6 language catalogs from upstream schemas, plus CI checks for invalid properties/expressions. Published Nov 5, 2026; v0.2.0 pre-release.',
 'use':'Pin a release and run source-schema checks after producing Deneb JSON, then separately import/render in Desktop. Do not confuse pure Vega schema validity with Deneb integration.',
 'status':'Author article and GitHub link verified 2026-11-08; not installed, CI not run here; plugin/skills still drafts per author.'})
J['component_authoring_tools'].append({
 'name':'InsightfulAnalytics / BI Nexus Deneb templates & PBIP showcase','type':'Source-backed report-component and performance-test reference', 'license':'MIT, attribution applies',
 'source':'https://github.com/InsightfulAnalytics/Deneb','what':'21 Vega/Deneb templates, synthetic sample CSVs, preview images, generated PBIP showcase, headless spec checks and 3 benchmarked P&L matrices according to maintainer.',
 'use':'Import the PBIP showcase locally for layout/formatting lessons; independently compare high-cost native Matrix versus Deneb with DAX Studio/Performance Analyzer and RLS tests.',
 'status':'README and maintainer-reported Performance Analyzer medians verified 2026-11-08; no local Desktop replication, numbers are not independently established.'})
J['research_feeders'].append({'name':'BI Nexus / InsightfulAnalytics 21 Deneb templates and generated PBIP showcase','url':'https://github.com/InsightfulAnalytics/Deneb','why':'High-density financial statement components with source/data/README and a reproducible PBIP showcase; inspect for model performance patterns.'})
J['research_feeders'].append({'name':'CSalcedoDataBI Vega-for-agents','url':'https://github.com/CSalcedoDataBI/vega-for-agents','why':'Follow schema-aligned Vega/Vega-Lite authoring checks and updated draft skills to reduce invalid agent-generated Deneb specs.'})
J['sources'] += [
 {'name':'2026-11-05 CSalcedoDataBI vega-for-agents explanation (pre-release)','url':'https://csalcedodatabi.com/blog/vega-for-agents/'},
 {'name':'CSalcedoDataBI MIT vega-for-agents repo','url':'https://github.com/CSalcedoDataBI/vega-for-agents'},
 {'name':'InsightfulAnalytics / Timothy Osborn 21 MIT Deneb visual templates, generated PBIP and claimed matrix benchmark','url':'https://github.com/InsightfulAnalytics/Deneb'},
 {'name':'Andrzej Leszkiewicz MIT advanced Vega examples, includes fan-chart graphics','url':'https://github.com/avatorl/DataViz-Vega'},
 {'name':'Forecast fan-chart form and interval interpretation','url':'https://www.visualizing.org/fan-chart'}]
J['toolbox_candidate_ranking'] += [
 {'rank':47,'pattern_id':'PBI-UX-092','name':'Predictive-interval forecast fan','business_impact':5,'build_reuse':4,'complexity':4,'priority':'Pilot','reason':'Uncertainty bands expose cash collection forecasting risk; demand quantile calibration before rollout.'},
 {'rank':48,'pattern_id':'PBI-UX-093','name':'High-density reconciled operating statement grid','business_impact':5,'build_reuse':5,'complexity':4,'priority':'Pilot','reason':'Potentially improves dense RCM/ERP statement readability, but gains depend on model and a tie-out.'}]
J['prototype_assets'] += [
 {'path':'PowerBI_Deneb_Collection_Forecast_Fan_Starter.json','status':'Independent Vega-Lite JSON starter / not run in Desktop','use':'Nested 50%/90% future collection forecast intervals; connect one selected scenario to the field well.'},
 {'path':'PowerBI_RCM_Collections_Forecast_Synthetic.csv','status':'Synthetic / quantile ordering verified','use':'18-month actual and predictive intervals for three fictional scenarios.'},
 {'path':'PowerBI_Deneb_Reconciled_Statement_Starter.json','status':'Independent Vega-Lite JSON starter / not run in Desktop','use':'Six-row operating statement with value/target comparison dots and status encoding.'},
 {'path':'PowerBI_RCM_Reconciled_Statement_Synthetic.csv','status':'Synthetic / arithmetic tieout verified','use':'Compact financial metric values for 3 fictional client cohorts.'},
 {'path':'PowerBI_UX_Nov08_Visual_Compare_Demo.html','status':'Independent self-contained browser demo; JavaScript syntax checked; no Power BI Desktop import','use':'Switch forecast scenarios and compare native vs Deneb approaches and a reconciled operating statement.'},
 {'path':'PowerBI_UX_Nov08_Research_and_Implementation.md','status':'Dated research and implementation blueprint','use':'Source links, reported performance, licensing, QA gates and project bindings.'}
]
# reproducible month data
scenarios=['Baseline','Payer remittance delay','Faster reconciliation']
months=[datetime.date(2026+(7-1+i)//12,((7-1+i)%12)+1,1) for i in range(18)]
forecast=[]
for scen in scenarios:
 for i,d in enumerate(months):
  base=1.12e6+0.07e6*math.sin(i*.63)+13000*i
  if i<=4: # Jul-Nov 2026
   actual=round(base+(i%3-1)*25000)
   med=p05=p25=p75=p95=''
  else:
   actual=''
   h=i-4
   effect=({'Baseline':0,'Payer remittance delay':-65000-9000*h,'Faster reconciliation':48000+3500*h})[scen]
   med=round(base+effect)
   wide=85000*math.sqrt(h)
   p05=round(med-wide);p25=round(med-wide*.46);p75=round(med+wide*.46);p95=round(med+wide)
   assert p05<=p25<=med<=p75<=p95
  forecast.append({'Scenario':scen,'Month':d.isoformat(),'Actual':actual,'Median':med,'P05':p05,'P25':p25,'P75':p75,'P95':p95,'Period':'Actual' if i<=4 else 'Forecast'})
with (P/'PowerBI_RCM_Collections_Forecast_Synthetic.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.DictWriter(f,fieldnames=list(forecast[0]));w.writeheader();w.writerows(forecast)
assert len(forecast)==54
fan={
 '$schema':'https://vega.github.io/schema/vega-lite/v6.json',
 'description':'Original Vega-Lite forecast fan starter. Filter Scenario to one value using a Power BI slicer. Future P05-P95 and P25-P75 are SYNTHETIC predictive percentiles, not estimated confidence intervals.',
 'data':{'name':'dataset'}, 'width':'container','height':310,
 'layer':[
  {'transform':[{'filter':'isValid(datum.P05) && isValid(datum.P95)'}],'mark':{'type':'area','interpolate':'monotone','color':'#87b9c2','opacity':0.30},'encoding':{'x':{'field':'Month','type':'temporal','title':'Month'},'y':{'field':'P95','type':'quantitative','title':'Monthly collections ($)'},'y2':{'field':'P05'},'tooltip':[{'field':'Scenario'},{'field':'Month','type':'temporal'},{'field':'P05','type':'quantitative','format':',.0f'},{'field':'P95','type':'quantitative','format':',.0f'}]}},
  {'transform':[{'filter':'isValid(datum.P25) && isValid(datum.P75)'}],'mark':{'type':'area','interpolate':'monotone','color':'#2e8292','opacity':0.32},'encoding':{'x':{'field':'Month','type':'temporal'},'y':{'field':'P75','type':'quantitative'},'y2':{'field':'P25'},'tooltip':[{'field':'Scenario'},{'field':'Month','type':'temporal'},{'field':'P25','type':'quantitative','format':',.0f'},{'field':'P75','type':'quantitative','format':',.0f'}]}},
  {'transform':[{'filter':'isValid(datum.Median)'}],'mark':{'type':'line','color':'#145d78','strokeWidth':3,'strokeDash':[6,3],'point':True},'encoding':{'x':{'field':'Month','type':'temporal'},'y':{'field':'Median','type':'quantitative'},'tooltip':[{'field':'Month','type':'temporal'},{'field':'Median','type':'quantitative','format':',.0f'}]}},
  {'transform':[{'filter':'isValid(datum.Actual)'}],'mark':{'type':'line','color':'#263b51','strokeWidth':3,'point':True},'encoding':{'x':{'field':'Month','type':'temporal'},'y':{'field':'Actual','type':'quantitative'},'tooltip':[{'field':'Month','type':'temporal'},{'field':'Actual','type':'quantitative','format':',.0f'}]}}
 ],'resolve':{'scale':{'y':'shared'}},'config':{'background':'transparent','view':{'stroke':None},'font':'Segoe UI','axis':{'labelColor':'#435a6f','titleColor':'#435a6f','gridColor':'#d9e5eb'}}}
(P/'PowerBI_Deneb_Collection_Forecast_Fan_Starter.json').write_text(json.dumps(fan,indent=2),encoding='utf-8')
# Statement: opening + net charges - collections = ending. Values positive for deductions with explicit sign in waterfall contract.
statement=[]
for c,(op,gross,contractual,other,paid) in enumerate([(4300000,1750000,410000,90000,1130000),(5050000,2100000,550000,140000,1300000),(3600000,1480000,300000,60000,950000)]):
 cohort=['Office','Radiology','Anesthesia'][c];net=gross-contractual-other;closing=op+net-paid
 tuples=[('Opening AR',op,op*.96),('Gross charges',gross,gross*.98),('Contractual adjustments',-contractual,-contractual*1.06),('Other adjustments',-other,-other*.90),('Net charges',net,net*.98),('Collections',-paid,-paid*1.05),('Closing AR',closing,closing*.99)]
 for rank,(name,v,target) in enumerate(tuples):
  statement.append({'Cohort':cohort,'RowOrder':rank,'MetricID':name.replace(' ','_'),'Label':name,'Value':v,'Target':round(target),'AbsValue':abs(v),'BarShare':round(abs(v)/max(op,gross,closing),5),'IsSubtotal':int(name in ('Net charges','Closing AR')),'Unit':'USD','SignRole':'Subtract' if v<0 else 'Add','Status':'On plan' if abs(v-target)<100000 else 'Review'})
 assert closing==op+gross-contractual-other-paid
with (P/'PowerBI_RCM_Reconciled_Statement_Synthetic.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.DictWriter(f,fieldnames=list(statement[0]));w.writeheader();w.writerows(statement)
assert len(statement)==21
# This spec shows one cohort at a time; native Matrix is the control. Text labels and point target fit within cell domain.
# Vega-Lite text values and bars stacked via hconcat with shared y? Avoid separate y axes alignment complications via one layered chart.
stmt={
 '$schema':'https://vega.github.io/schema/vega-lite/v6.json',
 'description':'Independent compact 7-row RCM financial statement. Filter Cohort to a single value in Power BI. Negative amounts mean deductions from AR; status is synthetic and not a financial audit.',
 'data':{'name':'dataset'},'width':'container','height':265,
 'layer':[
  {'mark':{'type':'bar','opacity':0.20,'color':'#95b5c4','height':25},'encoding':{'x':{'field':'BarShare','type':'quantitative','scale':{'domain':[0,1]},'axis':{'format':'.0%','title':'Magnitude relative to cohort max'}},'y':{'field':'Label','type':'ordinal','sort':{'field':'RowOrder','op':'min','order':'ascending'},'title':None},'tooltip':[{'field':'Cohort'},{'field':'Label'},{'field':'Value','type':'quantitative','format':',.0f'},{'field':'Target','type':'quantitative','format':',.0f'}]}},
  {'mark':{'type':'point','filled':True,'size':75},'encoding':{'x':{'field':'BarShare','type':'quantitative'},'y':{'field':'Label','type':'ordinal','sort':{'field':'RowOrder','op':'min','order':'ascending'}},'color':{'field':'Status','type':'nominal','scale':{'domain':['On plan','Review'],'range':['#27877a','#bb6e4e']},'legend':{'title':'Status'}}}},
  {'mark':{'type':'text','align':'left','dx':8,'fontSize':11,'fontWeight':600,'color':'#304d60'},'encoding':{'x':{'field':'BarShare','type':'quantitative'},'y':{'field':'Label','type':'ordinal','sort':{'field':'RowOrder','op':'min','order':'ascending'}},'text':{'field':'Value','type':'quantitative','format':'+,.0f'}}}
 ],'config':{'background':'transparent','view':{'stroke':None},'font':'Segoe UI','axis':{'labelColor':'#3f5a6c'}}}
(P/'PowerBI_Deneb_Reconciled_Statement_Starter.json').write_text(json.dumps(stmt,indent=2),encoding='utf-8')
# link spec/data and source assets
J['prototype_assets'].append({'path':'PowerBI_UX_Nov08_README.md','status':'Updated instructions','use':'Quickstart and project-grade verification checklist.'})
# curated CSV matches previous header
headers=['ID','Visual pattern','Creator/source','Implementation families','Preferred implementation','Analytical comparisons','Technique classes','Can reproduce','Production fit','Priority','Build path','Best use','Project fit','Risk','Source','Data contract','Rights/attribution','Evidence status']
with (P/'PowerBI_Visual_UX_Patterns.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(headers)
 for p in J['patterns']:
  w.writerow([p['id'],p['pattern'],p['inspired_by'],'; '.join(p.get('implementation_families',[])),p.get('preferred_implementation'),' ; '.join(p.get('comparison_types',[])),'; '.join(p.get('technique_classes',[])),p['duplicate'],p['production_fit'],p.get('priority',''),p['build'],p['best_use'],p['project_example'],p['risk'],p.get('source_url'),p.get('data_contract'),p.get('license_note'),p.get('implementation_status')])
(P/'PowerBI_Visual_UX_Catalog.json').write_text(json.dumps(J,indent=2,ensure_ascii=False),encoding='utf-8')
print('patterns',len(J['patterns']),'atoms',len(J['technique_atoms']),'creators',len(J['influencers']),'forecast rows',len(forecast),'statement rows',len(statement))
