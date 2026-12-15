from pathlib import Path
import json,csv,random,math,statistics,html,zipfile,subprocess
from datetime import datetime
BASE=Path('/mnt/data/pbiux_2026-11-13'); BASE.mkdir(exist_ok=True)
JP=BASE/'PowerBI_Visual_UX_Catalog.json'
J=json.loads(JP.read_text())
assert len(J['patterns'])==95 and len(J['technique_atoms'])==90 and len(J['influencers'])==50
SRC_GALLERY='https://github.com/CodeWithBehnam/vegaviz'
SRC_TEMPLATES='https://github.com/avatorl/Deneb-Vega-Templates'
SRC_CHORD='https://github.com/PBI-David/Deneb-Showcase'
SRC_NATIVE='https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-conditional-formatting'
SRC_DENEB='https://deneb.guide/docs/interactivity-selection'

# Independent reproduction patterns, distinct from existing heatmap/sankey and marked with precise limits.
patterns=[
 dict(id='PBI-UX-096',pattern='Cohort-specific correlation matrix / upper-triangle co-movement grid',inspired_by='Andrzej Leszkiewicz / Power of BI, Deneb Vega correlation templates; CodeWithBehnam / vegaviz catalog',build='Precompute Pearson/Spearman correlations over explicitly paired payer-month observations; native Matrix with DAX color measure or Deneb Vega-Lite lower triangle with a diverging fixed [-1, 0, +1] domain, coefficient and sample size on hover.',duplicate='High for native Matrix; high for independent Deneb layout when input correlations are precomputed and validated',production_fit='A',best_use='Discover which operational KPIs change together and choose an evidence-backed diagnostic follow-up, without claiming causal relationships.',project_example='RCM: within each payer, compare monthly denial rate, rework rate, payment lag, days in AR, AR>120 share and NCR. Separate payer cohorts prevent pooled differences masquerading as within-payer correlations.',risk='Correlation is not causation. Avoid pooling payer cohorts with different baselines. Pair on same period/grain, check missingness, outlier influence, lag relationships, minimum sample N, temporal autocorrelation and multiple comparisons; never equate correlation to KPI driver.',source_url=SRC_TEMPLATES,preview='corrmatrix',priority='A — operational hypothesis triage',data_contract='Payer, MetricX, MetricY, Correlation, SampleN, IsLowerTriangle; one record for each within-payer metric pair, symmetric and diagonal validated. Precompute over month-grain same-cohort paired observations; N>=24 recommended for demo.',implementation_status='Independent Vega-Lite Deneb starter and synthetic 36-month/payer examples JSON-validated; visual not executed in Power BI Desktop or Service.',license_note='Independent composition; source examples are reference only. Source repository MIT license; verify license of individual imported community examples before reuse.',implementation_families=['Native core','Deneb / Vega(-Lite)'],preferred_implementation='Native core',comparison_types=['Correlation / association','Peer / cohort comparison','Diagnostic / outlier'],technique_classes=['Statistical method','Chart grammar','Validation / QA'],native_transformation=True),
 dict(id='PBI-UX-097',pattern='Circular relationship chord / mutual-composition ribbon',inspired_by='David Bacci (PBI-David) Deneb Showcase; CodeWithBehnam / vegaviz network inspiration; independent SVG browser sketch',build='Aggregate distinct entity pair weights (market × tour style, or practice × payer). Build a fixed node order and angle allocation; draw bezier ribbons in SVG/advanced Vega or use a certified custom chord visual. Provide a linked source/target Matrix or ranked bars for precise values.',duplicate='Medium to high for browser SVG or fixed-layout concept; medium/low for dynamic Power BI Deneb chord unless full Vega layout, data mapping and cross-filter behavior are implemented and tested',production_fit='B',best_use='Show concentration and cross-group relationships among small numbers of categories (ideally 4–10 nodes).',project_example='Travel: booking source market × tour-style mix, with one booking counted once. Executive storytelling: which markets are disproportionately tied to which itineraries. Alternative RCM practice × payer mix, with explicit claim grain.',risk='Beziers quickly become cluttered. Link-width comparisons are less accurate than a sorted Matrix; pair weighting and repeated transactions can inflate totals. Chords imply symmetric association and may obscure direction. Always show exact tabular alternative and limit nodes/links.',source_url=SRC_CHORD,preview='chord',priority='B — Travel executive storytelling; matrix primary for audit',data_contract='SourceGroup, TargetGroup, BookingCount (nonnegative integer), with exactly one pair allocation per booking in source data, source and target identities disjoint, and no duplicated reverse edges.',implementation_status='Independent browser SVG proof of concept and reconciled pair dataset; native Matrix equivalent described; no tested Power BI chord package or Deneb implementation supplied.',license_note='Reference only. The independent prototype contains no redistributed upstream visualization source, third-party images or PBIX assets.',implementation_families=['HTML/SVG','Deneb / Vega(-Lite)','Custom visual','Native core'],preferred_implementation='Native core',comparison_types=['Relationship / network','Composition / mix','Peer / cohort comparison'],technique_classes=['Chart grammar','Statistical method','Interaction / state'],native_transformation=False)
]
J['patterns'].extend(patterns)
J['influencers'].append(dict(name='CodeWithBehnam / VegaViz',style='Vega/Vega-Lite specs library, template schema and cross-source provenance to accelerate Deneb exploration',why_watch='Curated project self-reports ~270 charts from 10 community repositories and originals; one-stop inspiration and chart-spec search. README has an internal 269+/271 inconsistency, so treat counts as approximate pending independent inventory.',duplication='Gallery states MIT, but reused community contributions may have separate upstream terms: inspect per-spec source and license. Adapt dimensions/data independently, test Deneb runtime and interactions.',source=SRC_GALLERY,asset='https://codewithbehnam.github.io/vegaviz/'))
tips=[
 ('PBI-TIP-091','Correlation computed at stable cohort grain','Andrzej Leszkiewicz / Power of BI','Pair each metric by payer and reporting month before correlating; retain the same observation set, not separately aggregated totals.','Prevents Simpson’s paradox, look-ahead and mismatched date-domain correlations.','PBI-UX-096','Native/Deneb statistical QA'),
 ('PBI-TIP-092','Fixed-zero diverging correlation and n-aware cells','Independent report-pattern adaptation','Lock domain to -1/0/+1; suppress or flag cells below N threshold; show n, method and source dates in tooltip and text.','Makes association magnitude comparable across filters and discloses sample support.','PBI-UX-096','Native conditional formatting / Deneb'),
 ('PBI-TIP-093','Unique pair weights with matrix fallback','David Bacci / Deneb Showcase','Aggregate each source-target pair exactly once and reconcile weights to distinct bookings; put a sortable matrix adjacent to ribbons.','Avoids double-counting and supports exact comparisons not possible by estimating ribbon widths.','PBI-UX-097','Network layout / QA'),
 ('PBI-TIP-094','Chord visual geometry and category cap','Independent diagram engineering','Limit visible nodes to ~4–10; group long tail as Other; fix stable positions and direct labels; use focus highlighting.','Controls spaghetti clutter and preserves consistent categorical geography across selections.','PBI-UX-097','SVG / Vega geometry'),
 ('PBI-TIP-095','Provenance-preserving Deneb specification intake','CodeWithBehnam / VegaViz','Capture upstream repository, creator, original license, Vega/Deneb version, data roles and generated SVG image dependence before importing chart JSON; independently audit interactivity.','Turns an inspiration gallery into an enterprise-reviewed component supply chain.','PBI-UX-096','Agentic design-system governance')
]
for i,n,author,mechanism,effect,ref,domain in tips:
 J['technique_atoms'].append(dict(id=i,creator=author,domain=domain,name=n,source_title='Deneb source-gallery and Vega templates / official Deneb interaction docs',source_url=SRC_GALLERY if i.endswith('095') else (SRC_TEMPLATES if i.endswith(('091','092')) else SRC_CHORD),starts_from='Documented analytical question, data contract and source attribution',mechanism=[mechanism],effect=effect,reusable_with=[ref],comparison_types=['Correlation / association'] if ref.endswith('096') else ['Relationship / network'],difficulty='Medium' if ref.endswith('096') else 'Advanced',native=i.endswith(('091','092','093')),project_uses='RCM payer performance' if ref.endswith('096') else 'Travel tour source market and product style',risk='Requires source-grain audit and Power BI interaction / RLS validation.'))
J['reviewed']='2026-11-13'
J['latest_additions']=dict(date='2026-11-13',summary='Checked Power BI Workout Wednesday releases through 2026-11-13: latest Week 45 remains Nov 11 and is already cataloged. Added two previously missing designs based on independently verified evergreen sources: cohort-specific correlation triangle and constrained circular relationship chord. Also evaluated CodeWithBehnam/VegaViz, a curated approximately 270-example Vega gallery, as a candidate agent authoring feeder; references are older or undated, not asserted newly published this week. Built synthetic data, correlation Deneb starter, browser compare, and license/QA guidance. Power BI Desktop/Service execution remains outstanding.',patterns_added=['PBI-UX-096','PBI-UX-097'],technique_atoms_added=[x[0] for x in tips])
J['nov13_notes']=dict(freshness='2026-11-13 review: Power BI Workout Wednesday Week 45 published November 11 and already captured in prior catalog. New source resource newly discovered, release date not confirmed.',comparison='096 is distinct from existing bivariate density and volume×rate heatmaps because it maps every KPI pair to correlation after equal-time cohort pairing. 097 is distinct from Sankey because it emphasizes undirected mutual relationships on a circle and requires matrix fallback for precision.',qa='Synthetic 36-month per payer KPI source and correlation tables reconciled by standard Pearson calculation. Chord weights are fictional and sum across unique source-market × tour-style pair allocations. Vega-Lite JSON parses; Power BI rendering and interactivity unverified.',license='MIT claimed by VegaViz gallery and Andrzej source repository. Individual community specs require separate provenance and license inspection. No third-party code or design assets copied into new starter.')
J['sources'].extend([dict(name='CodeWithBehnam — VegaViz gallery (self-reported ~270 specs)',url=SRC_GALLERY),dict(name='Andrzej Leszkiewicz — Deneb Vega templates',url=SRC_TEMPLATES),dict(name='Official Deneb docs — cross filtering',url=SRC_DENEB)])
J['component_authoring_tools'].append(dict(name='VegaViz / CodeWithBehnam',type='Curated Vega/Vega-Lite specification discovery',license='MIT for gallery; upstream community spec licenses must be individually verified',source=SRC_GALLERY,what='Maintainer reports roughly 270 charts, Deneb-oriented usermeta and data-field placeholders with source attribution.',use='Inspiration/index only until we implement package provenance, semantic data contracts, static Vega schema checks and Desktop/Service regression tests.',status='Reviewed upstream README on Nov 13; not installed or executed; reported chart totals internally inconsistent (269+ vs 271).'))
J['prototype_assets'].extend([dict(path='PowerBI_Deneb_Cohort_Correlation_Matrix_Starter.json',status='Independent Vega-Lite spec syntactically validated, untested in Power BI Desktop/Service',use='Correlation matrix with fixed [-1,1] scale and per-payer filters'),dict(path='PowerBI_UX_Nov13_Comparison_Demo.html',status='Standalone independent HTML/SVG interactive concept, not Power BI',use='Toggle correlation cohorts/threshold; view relationship chord vs more precise Matrix')])
JP.write_text(json.dumps(J,indent=2,ensure_ascii=False)+'\n')

# Generate synthetic reproducible 36-month observations with intentional common latent patterns.
r=random.Random(11313)
payers=['Northstar Health','MetroCare Plus','Harbor Select']
features=['Denial rate','Rework rate','Payment lag','Days in AR','AR 120+','NCR']
monthly=[]
for pi,payer in enumerate(payers):
 for m in range(36):
  latent=math.sin(m*0.35+pi*.3)*.62 +r.gauss(0,.37)
  season=math.cos(m*.48+pi*.4)
  monthly.append(dict(Payer=payer,Month=f'{2024+m//12}-{m%12+1:02d}',
   **{'Denial rate':round(7.5+pi*1.2+2.6*latent+r.gauss(0,.85),3),
      'Rework rate':round(10+pi*.9+2.2*latent+r.gauss(0,1.1),3),
      'Payment lag':round(28+pi*3+3.6*latent+2*season+r.gauss(0,2.2),3),
      'Days in AR':round(41+pi*4+4.7*latent+1.3*season+r.gauss(0,2.1),3),
      'AR 120+':round(19+pi*2+1.7*latent+1.1*season+r.gauss(0,1.3),3),
      'NCR':round(96-pi*2-1.85*latent+r.gauss(0,.65),3)}))
with (BASE/'PowerBI_RCM_KPI_Monthly_Synthetic.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['Payer','Month']+features);w.writeheader();w.writerows(monthly)
def corr(xs,ys):
 mx=sum(xs)/len(xs);my=sum(ys)/len(ys)
 den=math.sqrt(sum((x-mx)**2 for x in xs)*sum((y-my)**2 for y in ys))
 return sum((x-mx)*(y-my) for x,y in zip(xs,ys))/den
rows=[]
for payer in payers:
 pr=[v for v in monthly if v['Payer']==payer]
 for i,a in enumerate(features):
  for j,b in enumerate(features):
   z=corr([x[a] for x in pr],[x[b] for x in pr]);rows.append(dict(Payer=payer,MetricX=a,MetricY=b,Correlation=round(z,5),SampleN=len(pr),IsLowerTriangle=int(i<=j),AbsCorrelation=round(abs(z),5)))
with (BASE/'PowerBI_RCM_Correlation_Pairs_Synthetic.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

channels=['North America','United Kingdom','Australia/NZ','Latin America']
styles=['Discovery','Escorted','Adventure','Premium']
counts=[[420,210,155,108],[280,310,80,145],[145,175,245,62],[95,115,165,55]]
connections=[]
for i,src in enumerate(channels):
 for j,tgt in enumerate(styles): connections.append(dict(SourceGroup=src,TargetGroup=tgt,BookingCount=counts[i][j]))
with (BASE/'PowerBI_Travel_Source_TourStyle_Synthetic.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['SourceGroup','TargetGroup','BookingCount']);w.writeheader();w.writerows(connections)

# A full copy/paste Vega-Lite starter; Power BI external payer slicer determines the chosen cohort.
vl={
 '$schema':'https://vega.github.io/schema/vega-lite/v5.json',
 'usermeta':{'deneb':{'build':'1.8.0','metaVersion':1,'provider':'vegaLite','providerVersion':'5'},
             'interactivity':{'tooltip':True,'contextMenu':True,'selection':False,'highlight':False},
             'information':{'name':'Independent cohort correlation triangle','description':'Precomputed within-payer metric pairs, N-aware. One payer should be selected with a Power BI slicer.','author':'Independent enterprise visual UX toolbox'}},
 'data':{'name':'dataset'},
 'transform':[{'filter':'datum.IsLowerTriangle == 1 && datum.SampleN >= 24'}],
 'width':360,'height':360,
 'layer':[
 {'mark':{'type':'rect','stroke':'white','strokeWidth':1.5,'cornerRadius':2},'encoding':{
  'x':{'field':'MetricX','type':'nominal','sort':features,'axis':{'labelAngle':-40,'title':None,'labelLimit':95}},
  'y':{'field':'MetricY','type':'nominal','sort':features,'axis':{'title':None,'labelLimit':100}},
  'color':{'field':'Correlation','type':'quantitative','scale':{'domain':[-1,0,1],'range':['#b45747','#f7f9fc','#236e8b']},'legend':{'title':'Pearson r'}},
  'tooltip':[{'field':'Payer','title':'Payer'},{'field':'MetricX','title':'Metric 1'},{'field':'MetricY','title':'Metric 2'},{'field':'Correlation','type':'quantitative','format':'.2f','title':'Pearson r'},{'field':'SampleN','type':'quantitative','title':'Paired months'}]
 }},
 {'mark':{'type':'text','fontSize':10,'fontWeight':'bold'},'encoding':{
  'x':{'field':'MetricX','type':'nominal','sort':features},'y':{'field':'MetricY','type':'nominal','sort':features},
  'text':{'field':'Correlation','type':'quantitative','format':'.2f'},
  'color':{'condition':{'test':'abs(datum.Correlation) >= 0.62','value':'white'},'value':'#25445a'}
 }}],
 'config':{'view':{'stroke':None},'font':'Segoe UI','axis':{'labelFont':'Segoe UI','labelFontSize':11},'legend':{'labelFont':'Segoe UI'}}
}
(BASE/'PowerBI_Deneb_Cohort_Correlation_Matrix_Starter.json').write_text(json.dumps(vl,indent=2))

# Source-linked research, decision matrix and steps. Clearly distinguish source age vs review date.
report=f'''# Power BI UX Toolbox — November 13, 2026 research / reproduction

## Freshness check
Checked [Workout Wednesday Power BI listings](https://www.workout-wednesday.com/power-bi-challenges/) on 2026-11-13. The latest verified Power BI challenge is **2026 Week 45, published November 11**, and the KPI design principles from it were cataloged in the previous run. **No new Week 46 challenge was identified.** This update adds *previously uncataloged* designs from earlier sources rather than inventing new releases.

## Two distinct patterns and their strongest use cases

| ID | Visual | Reference creator | Primary use | Native substitute | Deneb/custom trade-off | Production priority |
|---|---|---|---|---|---|---|
| PBI-UX-096 | Cohort-specific pairwise correlation matrix | Andrzej Leszkiewicz / Power of BI | RCM payer KPI hypothesis triage | Matrix + field-value or diverging conditional background color | Fixed-scale lower triangle and direct labels | **A pilot** |
| PBI-UX-097 | Circular relationship chord | David Bacci / PBI-David | Travel source market × tour style | Matrix and sorted bars | More dramatic topology, but weaker exact reading and challenging interactions | **B, storytelling only** |

### Correlation matrix reproduction

**Data contract:** one row per `Payer, MetricX, MetricY` pair. `Correlation` must be Pearson r over equal-grain, pairwise aligned observations; `SampleN` denotes *paired* months, and `IsLowerTriangle` controls triangular display. The synthetic CSV here contains 36 months × 3 fictional payers × 6 KPIs. All values are fictional.

1. In Fabric / warehouse or Python, produce a wide monthly KPI observation per payer, with the date domain, measure lineage, missingness, and units pinned.
2. Validate grouping. Derive pairwise r; exclude periods with missing pairs consistently. Compute n after exclusions and flag n below approved reliability threshold. For time-series, assess autocorrelation and seasonality before drawing policy conclusions.
3. Native version: Power BI Matrix with MetricY rows and MetricX columns; map r as the numeric measure and background color via a fixed centered (-1, 0, 1) diverging scale. Keep matrix upper-triangle blank and add visible N/method context.
4. Deneb version: add fields `Payer, MetricX, MetricY, Correlation, SampleN, IsLowerTriangle` (use one payer slicer), then import `PowerBI_Deneb_Cohort_Correlation_Matrix_Starter.json`. The JSON expects exactly these field names. **A slicer should select a single payer; do not overlay three payer matrices.**
5. Audit expected pairwise coefficients independently, filter interactions, labels and tooltips. Correlation reveals association, not causal drivers; a timed intervention or hypothesis test is needed for causal inference.

**Reproduction:** independently authored starter; structurally checked, **not Power BI runtime-tested**. It uses precomputed coefficients rather than calculating over report-filtered fact rows inside Vega. At most 36 cells/payer, so visual size is controlled.

### Relationship chord reproduction

**Data contract:** a distinct-booking `SourceGroup, TargetGroup, BookingCount` mapping. If a booking can occupy multiple product categories, choose a deliberate one-booking allocation or document weighted attribution. Do not silently repeat the same booking across categories.

1. Aggregate source market × tour-style counts, reconcile to unique booking total. Use the included `PowerBI_Travel_Source_TourStyle_Synthetic.csv` (fictional counts, not client data).
2. Build the native Matrix benchmark first, with ranked totals and conditional background.
3. For presentation, fix the 8 nodes in an order and build SVG arc ribbons, one per source-target pair, with thickness derived from counts. Add focus-on-hover and direct value disclosure; browser prototype demonstrates the interaction.
4. For a *true dynamic* Power BI reproduction, implement chord layout in Vega/Deneb or review an approved custom visual and bind Power BI selection identities. The HTML prototype **cannot be pasted into Deneb as a fully functional chord**. Rendering a static SVG measure does not confer native cross-filtering.
5. Limit nodes, audit RTL/keyboard/contrast and test Embedded/security/external export. Prefer Matrix for operational audits.

## New source feeder: CodeWithBehnam / VegaViz

[Gallery repository]({SRC_GALLERY}) describes roughly 270 Vega/Vega-Lite specs with Deneb `usermeta` blocks and `__FieldName__` placeholders, aggregated from 10 community repositories. The README is internally inconsistent (269+ vs 271 total; original vs imported counts also vary), so **this is a maintainer-reported approximate inventory, not a validated count**. It is newly identified in *our* catalog; its first publication date was not established.

**Do not blindly copy specs into client projects.** Although the gallery itself reports MIT, imported examples keep source attribution and may have different upstream licensing. Intake should capture original author and repo, license, chart ID, schema/runtimes, visual roles, output screenshot, and QA proof. A gallery is a retrieval/indexing resource, not a validation or security authority.

## Technique atoms added
PBI-TIP-091 stable paired cohort grain; 092 fixed-zero diverging color / N labels; 093 distinct-pair weight QA; 094 node/edge cap & stable angular order; 095 provenance-safe Vega template intake.

## Acceptance gates

| Gate | Native Matrix | Deneb correlation | Chord concept |
|---|---|---|---|
| Semantic reconciliation | Required | Required | Required |
| Power BI Desktop/Service execute | Required | **Not performed** | **No Power BI implementation yet** |
| RLS / tenant-isolation | Required | Required | Required |
| Cross-filter selections | Native | Disabled in starter; enable only after [Deneb identity resolution](https://deneb.guide/docs/interactivity-selection) | Unverified |
| Keyboard / tooltip / screen reader | Required | Required | Required |
| Export / Embedded / mobile | Test | Test | Test |
| Licensing / attribution | Microsoft native | Independent Vega spec | Review each upstream visual package |

## Primary source links
- Workout Wednesday Week 45: https://www.workout-wednesday.com/pbi-2026-w45/ (2026-11-11)
- Workout Wednesday challenge feed: https://www.workout-wednesday.com/power-bi-challenges/
- Andrzej Leszkiewicz, Deneb Vega template catalog (MIT): {SRC_TEMPLATES}
- David Bacci, Deneb visual showcase: {SRC_CHORD}
- VegaViz authored collection (MIT gallery claim): {SRC_GALLERY}
- Microsoft native conditional formatting: {SRC_NATIVE}
- Official Deneb selection behavior: {SRC_DENEB}

## Recommended next test
Implement **PBI-UX-096 native Matrix first** against reconciled payer-month synthetic KPI rows, then A/B against Deneb. Assess time-window alignment, N visibility, minimum interpretable cell size, color-blind accessibility, query plan/CU consumption, and any embedded tenant data leakage. Chord should remain an optional presentation pattern until matrix results and cross-filter needs justify it.
'''
(BASE/'PowerBI_UX_Nov13_Research_and_Reproduction.md').write_text(report)
(BASE/'PowerBI_UX_Toolbox_Nov13_README.md').write_text('''# Power BI UX Toolbox — November 13, 2026\n\nCumulative catalog: **97 visual patterns / 95 technique atoms / 51 creators/source teams**.\n\nLatest new patterns: correlation matrix and circular relationship chord.\nLatest new creator/tool feeder: CodeWithBehnam / VegaViz (approximately 270 charts, source-reported).\n\nRun `python render_powerbi_catalog.py` from this folder to regenerate HTML from the catalog JSON. Open `PowerBI_UX_Nov13_Comparison_Demo.html` for independent interactive examples; it is NOT Power BI. See the research report for reproduction and production validation limitations.\n\nAll underlying data is entirely synthetic and not customer data.\n''')

# Structural basic validations.
assert len(J['patterns'])==97 and len(J['technique_atoms'])==95 and len(J['influencers'])==51
for key,ns in [('patterns','id'),('technique_atoms','id')]:assert len(set(z[ns] for z in J[key]))==len(J[key])
assert len(monthly)==108 and len(rows)==108 and sum(d['BookingCount'] for d in connections)==sum(map(sum,counts))
for payer in payers:
 rrs=[v for v in rows if v['Payer']==payer]
 lookup={(v['MetricX'],v['MetricY']):v['Correlation'] for v in rrs}
 assert all(abs(v['Correlation']-lookup[(v['MetricY'],v['MetricX'])])<1e-4 for v in rrs)
 assert all(abs(lookup[(f,f)]-1)<1e-4 for f in features)
assert len(vl['layer'])==2 and vl['data']['name']=='dataset'
print('Catalog and synthetic checks:',len(J['patterns']),len(J['technique_atoms']),len(J['influencers']),'KPI obs',len(monthly),'corr rows',len(rows),'chord total',sum(d['BookingCount'] for d in connections))
