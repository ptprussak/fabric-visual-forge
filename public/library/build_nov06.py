from pathlib import Path
import random, json, csv, math, datetime, itertools, collections, html, subprocess
P=Path(__file__).parent
random.seed(20261106)

# Synthetic, grain-controlled test data for set intersections.
reasons=['Eligibility','Authorization','Coding','Timely filing','Duplicate']
all_claims=[]
for i in range(1200):
    # Intentionally correlated synthetic reasons, including zero-code claims.
    p=random.random()
    if p<.19: chosen=[]
    else:
        weights=[.38,.31,.33,.23,.13]
        chosen=[r for r,w in zip(reasons,weights) if random.random()<w]
        if not chosen: chosen=[random.choice(reasons)]
        if random.random()<.15 and 'Authorization' in chosen and 'Eligibility' not in chosen:chosen.append('Eligibility')
    chosen=sorted(set(chosen), key=reasons.index)
    all_claims.append({'ClaimID':f'SYN-{i+1:05d}','ExactReasons': '|'.join(chosen),'ReasonCount':len(chosen),**{r:int(r in chosen) for r in reasons}})
with open(P/'PowerBI_RCM_Intersection_Claims_Synthetic.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['ClaimID','ExactReasons','ReasonCount']+reasons);w.writeheader();w.writerows(all_claims)
counts=collections.Counter(r['ExactReasons'] for r in all_claims if r['ReasonCount']>0)
top=counts.most_common(12)
rows=[]
for rank,(key,count) in enumerate(top,1):
    chosen=set(key.split('|'))
    members=[i for i,r in enumerate(reasons) if r in chosen]
    for i,r in enumerate(reasons):
        rows.append({'ComboKey':f'{rank:02d}','ComboLabel':' + '.join(key.split('|')),'ComboRank':rank,'ComboCount':count,'Reason':r,'ReasonIndex':i,'Member':int(r in chosen),'FirstMember':reasons[min(members)],'LastMember':reasons[max(members)],'Primary':int(i==0)})
with open(P/'PowerBI_RCM_Upset_Intersections_Synthetic.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
set_counts={r:sum(c for k,c in counts.items() if r in k.split('|')) for r in reasons}
intersection_stats={'total_claims':len(all_claims),'no_codes':sum(r['ReasonCount']==0 for r in all_claims),'one_or_more':sum(counts.values()),'all_combos':len(counts),'top12_count':sum(c for _,c in top),'outside_top12':sum(counts.values())-sum(c for _,c in top),'reason_counts':set_counts}
assert intersection_stats['no_codes']+intersection_stats['one_or_more']==len(all_claims)

# KM time-to-first-payment; as-of date and censoring explicit. Fictional claims only.
asof=datetime.date(2026,11,6)
payers=['Horizon','Harbor','Summit']
base=[18,31,44]
claims=[]
for payer,avg in zip(payers,base):
    for i in range(360):
        age=random.randrange(6,198)
        claim_date=asof-datetime.timedelta(days=age)
        lag=max(1,round(random.weibullvariate(avg/1.07,1.45)))
        will_pay=random.random()<.87
        event=int(will_pay and lag<=age)
        dur=lag if event else age
        claims.append({'ClaimID':f'SYNP-{payers.index(payer)+1}-{i+1:04d}','Payer':payer,'SubmittedDate':claim_date.isoformat(),'AsOfDate':asof.isoformat(),'DurationDays':dur,'FirstPayerPayment':event,'Outcome':'First positive payment' if event else 'Right-censored'})
with open(P/'PowerBI_RCM_Payment_Survival_Claims_Synthetic.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(claims[0]));w.writeheader();w.writerows(claims)
km=[]
for payer in payers:
    pool=[r for r in claims if r['Payer']==payer]
    ev=sorted(set(r['DurationDays'] for r in pool if r['FirstPayerPayment']))
    surv=1.0
    km.append({'Payer':payer,'Day':0,'UnpaidProbability':1.0,'FirstPaymentCumulative':0.0,'AtRisk':len(pool),'Events':0,'Censored':0})
    prev=0
    for d in ev:
        risk=sum(r['DurationDays']>=d for r in pool)
        events=sum(r['DurationDays']==d and r['FirstPayerPayment']==1 for r in pool)
        cens=sum(prev<r['DurationDays']<=d and r['FirstPayerPayment']==0 for r in pool)
        assert risk>=events>0
        surv*=1-events/risk
        km.append({'Payer':payer,'Day':d,'UnpaidProbability':round(surv,8),'FirstPaymentCumulative':round(1-surv,8),'AtRisk':risk,'Events':events,'Censored':cens})
        prev=d
with open(P/'PowerBI_RCM_Payment_Survival_KM_Synthetic.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(km[0]));w.writeheader();w.writerows(km)
assert all(km[i]['UnpaidProbability']<=km[i-1]['UnpaidProbability']+1e-9 for i in range(1,len(km)) if km[i]['Payer']==km[i-1]['Payer'])

# Independent Deneb specifications; no upstream vendor code/artwork included.
upset={
 '$schema':'https://vega.github.io/schema/vega-lite/v6.json',
 'description':'Independent UpSet-like exact combination view. Dataset has one row per ComboKey x Reason. Bar aggregates max(ComboCount), not sum, to avoid duplicate counting.',
 'data':{'name':'dataset'},
 'spacing':3,
 'vconcat':[
   {'height':142,'mark':{'type':'bar','cornerRadiusTopLeft':3,'cornerRadiusTopRight':3,'color':'#256c86','tooltip':True},
    'encoding':{'x':{'field':'ComboKey','type':'ordinal','sort':'ascending','axis':{'labels':False,'ticks':False,'title':None}},'y':{'aggregate':'max','field':'ComboCount','type':'quantitative','title':'Claims (exact set)'},'tooltip':[{'field':'ComboLabel','type':'nominal','title':'Exact reasons'},{'aggregate':'max','field':'ComboCount','type':'quantitative','title':'Claims'}]}},
   {'height':155,'layer':[
     {'transform':[{'filter':'datum.Primary == 1'}], 'mark':{'type':'rule','color':'#a6c1cb','strokeWidth':2},'encoding':{'x':{'field':'ComboKey','type':'ordinal','sort':'ascending','axis':{'labels':True,'title':'Intersection rank'}},'y':{'field':'FirstMember','type':'nominal','sort':reasons,'title':'Reason'},'y2':{'field':'LastMember'}}},
     {'mark':{'type':'circle','size':72},'encoding':{'x':{'field':'ComboKey','type':'ordinal','sort':'ascending'},'y':{'field':'Reason','type':'nominal','sort':reasons},'color':{'condition':{'test':'datum.Member === 1','value':'#1c7489'},'value':'#d8e3e9'},'tooltip':[{'field':'ComboLabel','type':'nominal','title':'Exact reasons'},{'field':'Reason','type':'nominal'},{'field':'Member','type':'quantitative','title':'In intersection'},{'field':'ComboCount','type':'quantitative','title':'Claim count'}]}}
   ]}
 ],'resolve':{'scale':{'x':'shared'}},'config':{'background':'transparent','view':{'stroke':None},'font':'Segoe UI','axis':{'labelColor':'#405a6b','titleColor':'#405a6b'}}
}
(P/'PowerBI_Deneb_Exact_Intersections_Starter.json').write_text(json.dumps(upset,indent=2))
survival={
 '$schema':'https://vega.github.io/schema/vega-lite/v6.json',
 'description':'Right-censor aware Kaplan-Meier survival: proportion without FIRST positive payer payment by days since submission. Rows are precomputed at event days, including Day=0 baseline. Not percent of balance outstanding.',
 'data':{'name':'dataset'},'width':'container','height':310,
 'mark':{'type':'line','interpolate':'step-after','strokeWidth':3,'point':False},
 'encoding':{
 'x':{'field':'Day','type':'quantitative','title':'Days since claim submission','scale':{'zero':True}},
 'y':{'field':'UnpaidProbability','type':'quantitative','title':'Share without first payment','axis':{'format':'.0%'},'scale':{'domain':[0,1]}},
 'color':{'field':'Payer','type':'nominal','title':'Payer'},
 'order':{'field':'Day','type':'quantitative'},
 'tooltip':[{'field':'Payer'},{'field':'Day','type':'quantitative'},{'field':'UnpaidProbability','type':'quantitative','format':'.1%'},{'field':'AtRisk','type':'quantitative'},{'field':'Events','type':'quantitative'},{'field':'Censored','type':'quantitative'}]
 },'config':{'background':'transparent','view':{'stroke':None},'font':'Segoe UI','axis':{'labelColor':'#405a6b'}}
}
(P/'PowerBI_Deneb_Censored_Payment_Curve_Starter.json').write_text(json.dumps(survival,indent=2))
portfolio=[
 {'id':'A','name':'Denial edit automation','cost':2.1,'value':3.8,'risk':.22,'growth':False,'area':'RCM'},
 {'id':'B','name':'Payer contract intelligence','cost':1.45,'value':2.9,'risk':.25,'growth':False,'area':'RCM'},
 {'id':'C','name':'Data quality / reconciliation','cost':.95,'value':1.7,'risk':.15,'growth':False,'area':'Platform'},
 {'id':'D','name':'New specialty onboarding','cost':2.8,'value':5.3,'risk':.43,'growth':True,'area':'Growth'},
 {'id':'E','name':'Operational AI copilot pilot','cost':1.3,'value':2.5,'risk':.47,'growth':True,'area':'Growth'},
 {'id':'F','name':'Self-service analytics portal','cost':1.15,'value':2.0,'risk':.33,'growth':True,'area':'Growth'},
 {'id':'G','name':'CDC refresh modernization','cost':1.5,'value':2.1,'risk':.16,'growth':False,'area':'Platform'}
]
with open(P/'PowerBI_Investment_Portfolio_Synthetic.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(portfolio[0]));w.writeheader();w.writerows(portfolio)
portfolio_spec={
 '$schema':'https://vega.github.io/schema/vega-lite/v6.json','description':'Independent portfolio choice bubble chart of synthetic initiatives. Add native what-if budget and DAX scenario enumeration or upstream solver for optimization.',
 'data':{'name':'dataset'},'width':'container','height':320,'layer':[
 {'mark':{'type':'circle','opacity':.75,'stroke':'white','strokeWidth':1.5},'encoding':{
   'x':{'field':'cost','type':'quantitative','title':'Estimated five-year investment (fictional $M)'},
   'y':{'field':'value','type':'quantitative','title':'Estimated five-year value (fictional $M)'},
   'size':{'field':'risk','type':'quantitative','title':'Failure / underdelivery risk','scale':{'range':[110,650]}},
   'color':{'field':'area','type':'nominal'},
   'tooltip':[{'field':'name'},{'field':'cost'},{'field':'value'},{'field':'risk','format':'.0%'},{'field':'growth'}]}},
 {'mark':{'type':'text','dx':0,'dy':-14,'fontSize':12,'fontWeight':'bold'},'encoding':{'x':{'field':'cost','type':'quantitative'},'y':{'field':'value','type':'quantitative'},'text':{'field':'id','type':'nominal'},'color':{'value':'#1f3d55'}}}
 ],'config':{'view':{'stroke':None},'font':'Segoe UI'}
}
(P/'PowerBI_Deneb_Investment_Tradeoff_Starter.json').write_text(json.dumps(portfolio_spec,indent=2))

# Compact JSON data for the browser prototype, all fictional.
with open(P/'PowerBI_UX_Nov06_Comparison_Data.json','w') as f:
    json.dump({'intersections':[{'key':k,'count':v,'reasons':k.split('|')} for k,v in top], 'intersection_stats':intersection_stats,'km':km,'portfolio':portfolio},f,indent=2)

print('Generated',len(all_claims),'claim memberships;',len(rows),'UpSet cells;',len(claims),'payment claims;',len(km),'KM steps; latest',asof)
