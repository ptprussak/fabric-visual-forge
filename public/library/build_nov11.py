from pathlib import Path
import json, csv, math, random, calendar, datetime, textwrap
from collections import defaultdict
HERE=Path(__file__).parent
SOURCE_WOW='https://www.workout-wednesday.com/pbi-2026-w45/'
SOURCE_CARD='https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-card'
SOURCE_DATA='https://github.com/Imba456/Workout-Wednesday-for-Power-BI'
J=json.loads((HERE/'PowerBI_Visual_UX_Catalog.json').read_text(encoding='utf-8'))
assert len(J['patterns'])==93 and len(J['technique_atoms'])==85
families=['Native core','Native + DAX/SVG','Deneb / Vega(-Lite)']
J['patterns'].extend([
 dict(id='PBI-UX-094',pattern='Polarity-aware comparable-period KPI mosaic (CY/PY, MTD and YTD)',inspired_by='Robbin Vernooij / Workout Wednesday Power BI Week 45 (published November 11, 2026); independently adapted for RCM',build='Prefer one GA native Card visual containing multiple values, reference labels and category sections; DAX creates current versus exactly matched prior-period values, favorable-direction status, readable labels, and period coverage note. Alternative is multiple native Cards + KPI/area/bar visuals assembled into a grid; Deneb only if an irreducible layout is required.',duplicate='High for visual, Medium for correct semantic time/intensity logic',production_fit='A',best_use='Executive metric pages where different KPIs have opposite desirable directions and side-by-side current/prior comparisons must honor the same elapsed days.',project_example='RCM payer scorecard: Collections (higher favorable) and Denial Rate / Days in AR (lower favorable), each with MTD vs same elapsed period last year and YTD matched to the as-of date; include denominators and DOS/DOP context.',risk='A positive delta is not universally favorable. Compare identical elapsed-date windows; partial-month MTD must not be matched with all of prior month; rates must be recomputed from denominators. Native Card multi-value may lower per-visual overhead, but must be benchmarked in the client model. Preserve RLS and as-of disclosure.',source_url=SOURCE_WOW,preview='periodkpi',priority='A — RCM executive / payer scorecard',data_contract='MetricKey, Date, Payer, Numerator, Denominator where relevant; single model Date dimension, materialized refresh as-of, metric polarity metadata; current and PY MTD/YTD at equal coverage, no cross-entity double counts.',implementation_status='Synthetic daily payer data, aligned-period DAX recipe, browser side-by-side design demo; not validated in Power BI Desktop/Service.',license_note='Week 45 design requirements and public starter/solution are cited; original UI sketch, code and fictitious RCM data created independently; original PBIX not redistributed.',implementation_families=families,preferred_implementation='Native core',comparison_types=['Prior period / baseline','Time trend / change','Target / threshold','Exception / triage'],technique_classes=['Semantic / hierarchy logic','Interaction / state','Validation / QA','Chart grammar'],native_transformation=True),
 dict(id='PBI-UX-095',pattern='Matched-day cumulative CY/PY gap plot (signed difference area and direct endpoints)',inspired_by='Robbin Vernooij / Workout Wednesday Week 45 running-total CY/PY Sales section; independently adapted for collections',build='Native line chart for cumulative CY and prior-year matched-day series; optional Deneb layered area between aligned cumulative lines and direct endpoint labels. Precompute or calculate each daily cumulative aggregate over one selected payer and selected as-of horizon; label $ and coverage.',duplicate='High for native paired lines; Medium for Deneb shaded gap and aligned data contract',production_fit='A',best_use='Determine when a cash/operations performance gap widened or recovered, not just the current total delta.',project_example='RCM: days 1–315 of 2026 versus days 1–315 of 2025 collections by payer, highlighting when payments fell behind. Align on calendar day-of-year or financial/business days according to contract; in leap years explicitly choose alignment.',risk='Cumulative lines are autocorrelated, can conceal day-to-day volatility and are sensitive to posting lags, leap dates and calendar/business-day alignment. Do not infer causality from the gap; show exact amount and period context. Deneb cannot automatically cross-filter from drawn custom marks without interaction setup.',source_url=SOURCE_WOW,preview='cumgap',priority='A — revenue-cycle collections / cutover reconciliation',data_contract='SelectedPayer, DayIndex, DateCY, DatePY, CumCY, CumPY, Gap, AsOf. Payer is a single-select external slicer (including All must be materialized/filtered exclusively). One record per aligned day per payer; no future data.',implementation_status='Independent Vega-Lite specification and synthetic pre-aggregated aligned-day CSV structurally validated; not tested in Power BI Desktop/Service.',license_note='Independent reproduction inspired by publicly described comparison grammar; no third-party PBIX code or visual assets copied.',implementation_families=['Native core','Deneb / Vega(-Lite)'],preferred_implementation='Native core',comparison_types=['Time trend / change','Prior period / baseline','Variance / change','Reconciliation / bridge'],technique_classes=['Chart grammar','Statistical method','Validation / QA'],native_transformation=False)
])

def tip(n,creator,name,mechanism,effect,reuse,source,starts,project,difficulty='Medium',native=True,risk=''):
 return dict(id=f'PBI-TIP-{n:03}',creator=creator,domain='Visual construction / semantic correctness',name=name,source_title='Workout Wednesday 2026 Week45; native Card documentation',source_url=source,starts_from=starts,mechanism=mechanism,effect=effect,reusable_with=reuse,comparison_types=['Prior period / baseline','Time trend / change','Target / threshold'],difficulty=difficulty,native=native,project_uses=project,risk=risk)
J['technique_atoms'].extend([
 tip(86,'Robbin Vernooij / independent RCM adaptation','Create KPI polarity metadata before conditional formatting',['store metric direction high-good/low-good in one disconnected metric mapping','compute semantic delta in natural units and favorability delta using direction','render arrows, both sign and color with accessible text'],'Prevents misleading green increases when the metric is Denial Rate or Days in AR.',['PBI-UX-094'],SOURCE_WOW,'Mixed scorecard with high-good and low-good metrics','RCM NCR/collections vs denial rate, Days in AR, payment lag.','Medium',True,'Use signed absolute delta and relative percent-point delta correctly; avoid double-negating displayed movement.'),
 tip(87,'Robbin Vernooij / independent RCM adaptation','Align MTD and YTD prior-period windows by elapsed-date coverage',['bind a single date as-of from pipeline/refresh or a user date parameter','derive CY MTD/YTD and corresponding PY ranges ending on same shifted calendar day','explicitly handle leap dates, selected fiscal calendars, late postings and blank ranges'],'Stops half a current month from being compared with a complete prior month.',['PBI-UX-094','PBI-UX-095'],SOURCE_WOW,'One slicer changes all KPI time comparisons','Collections/denials matched-period measures and transparent date context.','Hard',True,'DATEADD/SAMEPERIODLASTYEAR semantics vary with date-table/calendar mode; demonstrate on actual fiscal calendar.'),
 tip(88,'Microsoft Power BI Card product team','Consolidate multi-metric cards with GA Card reference labels',['put multiple measures in one Card visual','use reference labels and per-card callout/category section layouts','verify performance with Performance Analyzer and test selection focus order'],'Potentially improves query and layout maintainability versus many overlaid shapes/cards, subject to model tests.',['PBI-UX-094','PBI-UX-002','PBI-UX-024'],SOURCE_CARD,'Many tiny cards, KPI symbols and text boxes','Standard executive scorecards and Power BI Embedded layouts.','Easy',True,'Not all bespoke offsets or element interactions are supported; check Service/export/mobile accessibility.'),
 tip(89,'Robbin Vernooij / independent comparative grammar','Shade the cumulative CY-versus-PY gap without distorting the primary scale',['aggregate to one unique row per comparable calendar day','layer area from CumCY to CumPY behind two aligned lines','direct-label endpoints and include exact gap in tooltip'],'Shows when a cumulative gap opened, closed or reversed rather than presenting a single final variance.',['PBI-UX-095'],SOURCE_WOW,'Cumulative current/prior line comparison','RCM collections, Fabric cutover reconciliation counts, campaign progress.','Medium',False,'Area can over-emphasize cumulative accumulation; supplement with weekly differences and explicit $ gap.'),
 tip(90,'Independent KPI UX QA design','Attach denominator, as-of and data-date semantics to every compact KPI',['expose as-of and period start/end in a visible secondary label','show rate numerator/denominator and define posting vs service date','ensure tooltip duplicates non-hover accessible text for essential caveats'],'Makes compact KPIs auditable and prevents rate/date-semantic drift across tiles.',['PBI-UX-094','PBI-UX-095'],SOURCE_CARD,'Compact multi-KPI executive summary','Medical billing payer metrics and multi-specialty embedded external users.','Medium',True,'Tooltip-only caveats fail on touch/keyboard and should not carry critical context.')
])
J['reviewed']='2026-11-11'
J['latest_additions']={'date':'2026-11-11','summary':'The November 11 Workout Wednesday Power BI Week 45 challenge by Robbin Vernooij is a fresh, primary-source-backed collection of native Card/KPI compositions, CY/PY, MTD and YTD time comparisons, color-state measures and cumulative sales comparisons. Cataloged two distinct independently reproducible patterns: metric-polarity-aware, matched-date KPI mosaics and matched-day CY/PY cumulative gap plots, plus five construction/validation technique atoms. A standalone fictional-RCM comparison and Deneb starter are included; no third-party PBIX redistributed. Native Card documented GA; runtime Power BI testing outstanding.','patterns_added':['PBI-UX-094','PBI-UX-095'],'technique_atoms_added':[f'PBI-TIP-{n:03}' for n in range(86,91)]}
J['nov11_notes']={'freshness':'2026-11-11: Workout Wednesday 2026 Week45 published 2026-11-11. Challenge includes published starter and solution PBIX; files are not redistributed. New GA Card features from official Microsoft documentation are background, not claimed launched today.','comparison':'The 094 mosaic distinguishes from existing KPI hero card PBI-UX-002 by coordinated, equal elapsed period semantics and semantic good/bad metric direction. 095 differs from generic PBI-UX-005 focus band by cumulative matched-day gap under synchronized as-of data contract.','qa':'All included fictional daily data 2025-01-01 to 2026-11-11. Period arithmetic matched through Nov 11 across 2025/2026; numerator/denominator denial rates; gap computed from cumulative values. DAX guidance is a starter, not executed in Power BI. Deneb Vega-Lite spec JSON parses; Power BI/Desktop/Service untested.','license':'Independent sketches/Code/fictional RCM data only. Reference source files linked, not repackaged.'}
J['sources'].extend([{'name':'Workout Wednesday 2026 W45 – Robbin Vernooij: Big Numbers and Key Point Indicators (2026-11-11)','url':SOURCE_WOW},{'name':'Microsoft Learn – GA Card visual, multiple cards/reference labels and performance considerations','url':SOURCE_CARD}])
J['platform_notes'].append({'date':'2026-11-11 checked','change':'Microsoft Learn now documents GA Card visual supporting multiple measures, reference labels, categories, collage layouts, fixed size and hover images; source is product documentation rather than a launch date claim.','toolbox_impact':'Prefer one well-configured native Card visual for a KPI mosaic before using many text boxes or HTML/SVG. Validate same-context model-query time, accessibility and embedded behavior.'})
J['prototype_assets'] += [
 {'path':'PowerBI_UX_Nov11_Comparative_KPI_Demo.html','status':'Independent interactive browser demo with deterministic fictional payer values; not a Power BI visual.','use':'Compare plain KPI cards vs semantic mosaic vs cumulative gap and switch payer/metric/period.'},
 {'path':'PowerBI_Deneb_Aligned_Cumulative_Gap_Starter.json','status':'Independent structurally valid Vega-Lite starter; not executed in Power BI.','use':'Render comparable cumulative CY/PY collections lines with gap fill.'},
 {'path':'PowerBI_UX_Nov11_DAX_Measures.md','status':'Implementation recipe; not Desktop tested.','use':'Copy/adapt measure patterns for aligned MTD/YTD, semantic good/bad colors and as-of labeling.'},
 {'path':'PowerBI_RCM_Daily_KPI_Synthetic.csv','status':'Synthetic teaching data.','use':'Payer daily collections/claim counts/denials through Nov 11 for DAX testing.'},
 {'path':'PowerBI_RCM_Aligned_Cumulative_Synthetic.csv','status':'Synthetic teaching data, one row per payer/day index; one payer per Deneb visual.','use':'Pair 2026 vs 2025 cumulative collections and validate cumulative gap.'}
]
J['toolbox_candidate_ranking'].extend([
 {'rank':49,'pattern_id':'PBI-UX-094','name':'Period-aligned, polarity-aware KPI mosaic','business_impact':5,'build_reuse':5,'complexity':2,'priority':'Build now','reason':'Correct direction, matched date coverage and readable denominators improve every RCM metric overview without a custom visual.'},
 {'rank':50,'pattern_id':'PBI-UX-095','name':'Aligned CY/PY cumulative gap plot','business_impact':4,'build_reuse':4,'complexity':2,'priority':'Pilot','reason':'Pinpoints date when payer collections diverged; stronger operational question than final YTD difference alone.'},
])
assert len(J['patterns'])==95 and len(J['technique_atoms'])==90
(HERE/'PowerBI_Visual_UX_Catalog.json').write_text(json.dumps(J,indent=2,ensure_ascii=False),encoding='utf-8')

# Preserve CSV's existing fields and data structure; add new records via DictWriter.
with (HERE/'PowerBI_Visual_UX_Patterns.csv').open(newline='',encoding='utf-8-sig') as f:
 reader=csv.DictReader(f); headings=reader.fieldnames; existing=list(reader)
print('CSV headers:',headings)
for p in J['patterns'][-2:]:
 row={}
 for h in headings:
  v=p.get(h,'')
  if isinstance(v,list):v=' | '.join(v)
  row[h]=v
 existing.append(row)
with (HERE/'PowerBI_Visual_UX_Patterns.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=headings,extrasaction='ignore');w.writeheader();w.writerows(existing)

rng=random.Random(11062026)
rows=[]
start=datetime.date(2025,1,1);end=datetime.date(2026,11,11)
payers=['Northstar Health Plan','MetroCare PPO','Coastal Alliance']
for n in range((end-start).days+1):
 d=start+datetime.timedelta(days=n)
 for pi,p in enumerate(payers):
  weekday=d.weekday()<5
  season=1+0.07*math.sin((d.timetuple().tm_yday+pi*23)/365*math.tau)
  baseline=[24000,15500,8000][pi]
  monthcurve=1.02 if d.month in (3,6,9,12) else 0.99
  jump=1.04 if d.year==2026 else 1
  if d.year==2026 and pi==1 and d>=datetime.date(2026,7,1):jump*=0.925
  collection=max(0,int(baseline*season*monthcurve*jump*(0.31 if not weekday else 1)*(0.91+.18*rng.random())))
  claims=int([160,118,74][pi]*(0.38 if not weekday else 1)*(0.88+.2*rng.random()))
  denialpct=[.079,.095,.064][pi] + (.012 if d.year==2026 and pi==1 and d.month>=7 else -.003 if d.year==2026 else 0)
  denied=max(0, min(claims,round(claims*denialpct+(rng.random()-.5)*4)))
  rows.append(dict(Date=d.isoformat(),Payer=p,CollectionsUSD=collection,Claims=claims,DeniedClaims=denied))
cols=['Date','Payer','CollectionsUSD','Claims','DeniedClaims']
with (HERE/'PowerBI_RCM_Daily_KPI_Synthetic.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)

bydate=defaultdict(dict)
for r in rows:bydate[r['Date']][r['Payer']]=r
aligned=[];cum={p:{'cy':0,'py':0} for p in payers}
asof=datetime.date(2026,11,11)
for idx in range(1, (asof-datetime.date(2026,1,1)).days+2):
 cy=datetime.date(2026,1,1)+datetime.timedelta(days=idx-1)
 py=datetime.date(2025,1,1)+datetime.timedelta(days=idx-1)
 for p in payers:
  cum[p]['cy']+=bydate[cy.isoformat()][p]['CollectionsUSD']
  cum[p]['py']+=bydate[py.isoformat()][p]['CollectionsUSD']
  aligned.append(dict(Payer=p,DayIndex=idx,DateCY=cy.isoformat(),DatePY=py.isoformat(),CumCY=cum[p]['cy'],CumPY=cum[p]['py'],Gap=cum[p]['cy']-cum[p]['py'],AsOf=asof.isoformat()))
with (HERE/'PowerBI_RCM_Aligned_Cumulative_Synthetic.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.DictWriter(f,fieldnames=['Payer','DayIndex','DateCY','DatePY','CumCY','CumPY','Gap','AsOf']);w.writeheader();w.writerows(aligned)

def totals(p,year,period):
 d0=(datetime.date(year,11,1) if period=='MTD' else datetime.date(year,1,1))
 d1=datetime.date(year,11,11)
 vals=[bydate[(d0+datetime.timedelta(days=j)).isoformat()][p] for j in range((d1-d0).days+1)]
 return (sum(v['CollectionsUSD'] for v in vals),sum(v['Claims'] for v in vals),sum(v['DeniedClaims'] for v in vals))
summary=[]
for p in payers:
 for period in ['MTD','YTD']:
  cy=totals(p,2026,period);py=totals(p,2025,period)
  summary.append(dict(Payer=p,Period=period,AsOf='2026-11-11',CurrentCollections=cy[0],PriorAlignedCollections=py[0],CollectionDelta=cy[0]-py[0],CurrentClaims=cy[1],PriorClaims=py[1],CurrentDenied=cy[2],PriorDenied=py[2],CurrentDenialRate=round(cy[2]/cy[1],6),PriorDenialRate=round(py[2]/py[1],6),DenialRateDeltaPP=round(100*(cy[2]/cy[1]-py[2]/py[1]),4)))
with (HERE/'PowerBI_RCM_Aligned_KPI_Summary.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)

spec={
 '$schema':'https://vega.github.io/schema/vega-lite/v5.json',
 'title':{'text':'Collections: matched-day cumulative gap','subtitle':'As-of date must be controlled by the model; one payer selected; fictional demo data'},
 'data':{'name':'dataset'},
 'width':'container','height':270,
 'transform':[{'filter':'isValid(datum.CumCY) && isValid(datum.CumPY)'}],
 'layer':[
  {'mark':{'type':'area','opacity':0.20,'color':'#5B9BC0','clip':True},'encoding':{'x':{'field':'DayIndex','type':'quantitative','title':'Calendar day of year'},'y':{'field':'CumCY','type':'quantitative','title':'Cumulative collections (USD)','scale':{'zero':True}},'y2':{'field':'CumPY'},'tooltip':[{'field':'DateCY','type':'nominal','title':'Current date'},{'field':'DatePY','type':'nominal','title':'Comparison date'},{'field':'CumCY','type':'quantitative','format':'$,.0f'},{'field':'CumPY','type':'quantitative','format':'$,.0f'},{'field':'Gap','type':'quantitative','format':'+$,.0f'}]}},
  {'mark':{'type':'line','strokeWidth':3,'color':'#146A96','clip':True},'encoding':{'x':{'field':'DayIndex','type':'quantitative'},'y':{'field':'CumCY','type':'quantitative'},'tooltip':[{'field':'DateCY','type':'nominal'},{'field':'CumCY','type':'quantitative','format':'$,.0f'}]}},
  {'mark':{'type':'line','strokeWidth':2,'strokeDash':[6,4],'color':'#D28A45','clip':True},'encoding':{'x':{'field':'DayIndex','type':'quantitative'},'y':{'field':'CumPY','type':'quantitative'},'tooltip':[{'field':'DatePY','type':'nominal'},{'field':'CumPY','type':'quantitative','format':'$,.0f'}]}}
 ],'config':{'view':{'stroke':None},'axis':{'labelFontSize':11,'titleFontSize':12},'background':'#ffffff'}
}
(HERE/'PowerBI_Deneb_Aligned_Cumulative_Gap_Starter.json').write_text(json.dumps(spec,indent=2),encoding='utf-8')
print('Patterns',len(J['patterns']),'Techniques',len(J['technique_atoms']),'Creators',len(J['influencers']),'Rows',len(rows),'Aligned',len(aligned))
print('Summary:',summary)
