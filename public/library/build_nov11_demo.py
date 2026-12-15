from pathlib import Path
import csv,json
h=Path(__file__).parent
rows=list(csv.DictReader((h/'PowerBI_RCM_Daily_KPI_Synthetic.csv').open()))
compact=[[r['Date'],r['Payer'],int(r['CollectionsUSD']),int(r['Claims']),int(r['DeniedClaims'])] for r in rows]
js=json.dumps(compact,separators=(',',':'))
markup=r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Power BI UX Lab — Native KPI design comparison</title>
<style>
:root{--bg:#edf3f6;--ink:#17364d;--mut:#58748b;--border:#d6e3e9;--blue:#126f91;--orange:#ce7d48;--good:#157768;--bad:#b3513b;--white:#fff}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:1260px;padding:24px;margin:0 auto}.top{background:linear-gradient(112deg,#09283e,#176585);border-radius:18px;color:white;padding:28px 32px;box-shadow:0 12px 35px #093a551c}
h1{margin:8px 0 10px;font-size:clamp(26px,3vw,38px);line-height:1.14}.top p{max-width:880px;color:#d9e9ee}.eyebrow{text-transform:uppercase;letter-spacing:.12em;font-size:11px;font-weight:800;color:#80c5db}.top .eyebrow{color:#b6dfea}
.controls{display:flex;flex-wrap:wrap;gap:12px;padding:16px;background:#fff;border:1px solid var(--border);border-radius:14px;margin:20px 0}
.controls label{display:flex;flex-direction:column;font-size:12px;color:var(--mut);gap:4px;min-width:175px;flex:1}
select{border:1px solid #c9d9e1;border-radius:9px;background:#f7fafb;padding:11px 10px;color:var(--ink);font:600 14px system-ui;min-height:42px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px}.panel{background:white;border:1px solid var(--border);border-radius:16px;padding:21px;box-shadow:0 3px 18px #163e5008}
h2{margin:0 0 4px;font-size:21px}.caption{color:var(--mut);font-size:13px;margin:0 0 17px}.basic{min-height:235px;border:1px solid #dbe4ea;padding:25px;border-radius:12px}
.big{font-size:clamp(31px,3.8vw,46px);font-weight:800;font-variant-numeric:tabular-nums;letter-spacing:-.04em;line-height:1.12}.sub{color:var(--mut);font-size:13px}
.metriclabel{text-transform:uppercase;letter-spacing:.06em;font-size:12px;font-weight:800;color:var(--mut)}.semantic{min-height:235px;padding:19px;border:1px solid #cae0e9;border-radius:12px;background:linear-gradient(120deg,#f9fcfe,#f0f7f9)}
.head{display:flex;justify-content:space-between;gap:12px}.status{border-radius:50px;padding:4px 10px;font-size:12px;font-weight:750;white-space:nowrap;background:#e1f3ee;color:var(--good)}
.status.bad{color:var(--bad);background:#fff0ea}.status.neutral{background:#e9eff2;color:var(--mut)}.compare{display:flex;align-items:end;gap:15px;justify-content:space-between;margin:15px 0}
.ref{padding:7px 12px;background:white;border:1px solid var(--border);border-radius:9px;min-width:140px}.meta{font-size:12px;color:var(--mut);margin-top:10px;border-top:1px dashed #c4d5df;padding-top:9px}
.data{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.minicell{border:1px solid var(--border);border-radius:8px;background:#fff;padding:8px}.minicell div{color:var(--mut);font-size:11px}.minicell strong{font-size:16px}
#chart{width:100%;height:280px;display:block;border:1px solid #e0e9ee;border-radius:8px;background:#fbfdfe}.legend{display:flex;gap:18px;flex-wrap:wrap;color:var(--mut);font-size:12px}
.legend i{display:inline-block;width:22px;height:3px;background:var(--blue);vertical-align:middle;margin-right:6px}.legend i.prior{background:var(--orange)}.insights{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:18px}.insights .panel{padding:18px}
.verdict{font-size:13px;line-height:1.65;color:#415e70}.mini{font-size:11px;color:var(--mut)}footer{font-size:12px;color:var(--mut);padding:24px 0}.wide{grid-column:1/-1}
@media(max-width:800px){.grid,.insights{grid-template-columns:1fr}.top{padding:22px}.wide{grid-column:auto}}
</style></head><body><main>
<header class="top"><div class="eyebrow">Power BI Visual UX Toolbox · November 11, 2026</div><h1>How should a KPI tell us what changed?</h1><p>Two independently built design sketches inspired by Workout Wednesday Week 45. Same fictional payer data, different information density. The running comparison shows when the prior-year gap appeared.</p></header>
<div class="controls"><label for="payer">Payer or cohort<select id="payer"><option value="All">All three payers</option><option>Northstar Health Plan</option><option>MetroCare PPO</option><option>Coastal Alliance</option></select></label><label for="metric">Metric & favorable direction<select id="metric"><option value="Collections">Collections · higher favorable</option><option value="DenialRate">Denial rate · lower favorable</option></select></label><label for="period">Matched period<select id="period"><option value="MTD">MTD · Nov 1–11</option><option value="YTD" selected>YTD · Jan 1–Nov 11</option></select></label></div>
<section class="grid"><article class="panel"><div class="eyebrow">A · Standard native card</div><h2>Just the number</h2><p class="caption">Lowest design effort, but the reader must infer comparison and direction.</p><div class="basic"><div class="metriclabel" id="a-title">Collections, YTD</div><div class="big" id="a-value"></div><div class="sub" id="a-prev"></div><div class="sub" style="margin-top:28px">Prior year may be complete, partial or matched. Is a rise always good?</div></div></article>
<article class="panel"><div class="eyebrow">B · Native Card collage + semantic references</div><h2>Decision-ready KPI</h2><p class="caption">One visual container can hold value, reference labels and context. The model—not the color picker—defines favorable direction.</p><div class="semantic"><div class="head"><div class="metriclabel" id="b-title">Collections</div><div class="status" id="b-status">Favorable</div></div><div class="compare"><div><div class="big" id="b-value"></div><div class="sub">Current period</div></div><div class="ref"><div class="mini">Matched prior year</div><strong id="b-prev"></strong><div class="mini" id="b-delta"></div></div></div><div class="data"><div class="minicell"><div id="c1-title">Difference</div><strong id="c1"></strong></div><div class="minicell"><div>Current claims</div><strong id="c2"></strong></div><div class="minicell"><div>Prior claims</div><strong id="c3"></strong></div></div><div class="meta" id="periodtext"></div></div></article>
<article class="panel wide"><div class="eyebrow">C · Aligned time series</div><h2 id="charttitle">Matched-day cumulative collections</h2><p class="caption" id="chartsub">Shaded area = distance between current and prior trajectories. Native two-line chart is the maintainable baseline; Deneb is an optional overlay.</p><svg id="chart" viewBox="0 0 1140 280" role="img" aria-label="Cumulative comparison chart" preserveAspectRatio="none"></svg><div class="legend" style="margin-top:11px"><span><i></i>2026 through as-of date</span><span><i class="prior"></i>2025 same elapsed window</span><span>All data fictional · day-index aligned</span></div></article></section>
<section class="insights"><div class="panel"><h2>Which should we reproduce?</h2><p class="verdict"><strong>Default:</strong> the native GA Card collage with explicit reference label and identical date coverage. It is more reusable for external Power BI Embedded reports than an HTML-only composition. Add Deneb only when we need the signed gap region or specialized interactions.</p></div><div class="panel"><h2>Questions to validate</h2><p class="verdict">Did we compare Nov 1–11 to Nov 1–11? Was denial rate recomputed from counts rather than averaging daily rates? Does negative denial-rate movement receive favorable styling? Is Collections based on posting/DOP date? Do RLS, export, keyboard and mobile still work?</p></div></section>
<footer>Design research: <a href="https://www.workout-wednesday.com/pbi-2026-w45/">Robbin Vernooij, Workout Wednesday Week 45 (Nov 11, 2026)</a> · <a href="https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-card">Microsoft Card visual documentation</a>. Independent concept/demo; not a Power BI Desktop or Service-validated component. Dataset uses generated fictional payers and figures.</footer>
</main><script>
const ROWS=__ROWS__;
const DATA={};for(const r of ROWS){if(!DATA[r[0]])DATA[r[0]]={};DATA[r[0]][r[1]]={c:r[2],n:r[3],d:r[4]}}
const payers=['Northstar Health Plan','MetroCare PPO','Coastal Alliance'];
const fmtDollar=n=>'$'+Math.round(n).toLocaleString('en-US');const fmtPerc=n=>(n*100).toFixed(2)+'%';const fmtCount=n=>Math.round(n).toLocaleString('en-US');
function day(year,index,period){let d=new Date(Date.UTC(year,period==='MTD'?10:0,1));d.setUTCDate(d.getUTCDate()+index);return d.toISOString().slice(0,10)}
function makeSeries(year,period,payer){const n=period==='MTD'?11:315;const vals=[];let sums={c:0,n:0,d:0};for(let i=0;i<n;i++){
 let dayKey=day(year,i,period);let daily=DATA[dayKey]||{};for(const name of (payer==='All'?payers:[payer])){const val=daily[name];if(val){sums.c+=val.c;sums.n+=val.n;sums.d+=val.d}}
 vals.push({...sums,date:dayKey,index:i+1});
}return vals}
function metricValue(d,metric){return metric==='DenialRate'? (d.n?d.d/d.n:0):d.c}
function format(n,metric){return metric==='DenialRate'?fmtPerc(n):fmtDollar(n)}
function esc(s){return String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')}
function render(){const payer=document.getElementById('payer').value,metric=document.getElementById('metric').value,period=document.getElementById('period').value;
 const cy=makeSeries(2026,period,payer),py=makeSeries(2025,period,payer),a=cy.at(-1),b=py.at(-1),v=metricValue(a,metric),prior=metricValue(b,metric),delta=v-prior;
 const favorable=(metric==='Collections'?delta:-delta);const status=Math.abs(delta)<1e-8?'No change':favorable>0?'Favorable':'Unfavorable';const s=document.getElementById('b-status');s.textContent=status;s.className='status '+(status==='Unfavorable'?'bad':status==='No change'?'neutral':'');
 const metricTitle=metric==='Collections'?'Cash collections':'Claim denial rate';const signed=metric==='Collections'?((delta>=0?'+':'−')+fmtDollar(Math.abs(delta))):((delta>=0?'+':'−')+Math.abs(delta*100).toFixed(2)+' pp');
 document.getElementById('a-title').textContent=metricTitle+' · '+period;document.getElementById('a-value').textContent=format(v,metric);document.getElementById('a-prev').textContent='Prior year: '+format(prior,metric);
 document.getElementById('b-title').textContent=metricTitle+' · '+period;document.getElementById('b-value').textContent=format(v,metric);document.getElementById('b-prev').textContent=format(prior,metric);document.getElementById('b-delta').textContent=signed+' · '+(metric==='DenialRate'?'percentage points':'USD');
 document.getElementById('c1-title').textContent=metric==='Collections'?'Collections gap':'Denial-rate gap';document.getElementById('c1').textContent=signed;document.getElementById('c2').textContent=fmtCount(a.n);document.getElementById('c3').textContent=fmtCount(b.n);
 const dates=period==='MTD'?'Nov 1–11':'Jan 1–Nov 11';document.getElementById('periodtext').textContent=dates+', 2026 vs '+dates+', 2025 · as of Nov 11, 2026 · '+(metric==='Collections'?'posting/DOP-date assumption':'eligible-claim decision date assumption')+(payer==='All'?' · aggregated all fictional payers':' · '+payer);
 document.getElementById('charttitle').textContent=(metric==='Collections'?'Cumulative collections':'Running cumulative denial rate')+' · '+period;
 document.getElementById('chartsub').textContent=metric==='Collections'?'Compare the two cumulative payment trajectories using exactly the same number of elapsed days.':'Each point recomputes denied claims / eligible claims from the start of the selected window; it is not an average of daily rates.';
 drawChart(cy.map(d=>metricValue(d,metric)),py.map(d=>metricValue(d,metric)),metric,cy.length)
}
function drawChart(curr,prior,metric,n){const svg=document.getElementById('chart');const w=1140,h=280,l=74,r=27,t=24,b=42,all=[...curr,...prior],minv=metric==='Collections'?0:Math.max(0,Math.min(...all)*.94),maxv=Math.max(...all)*1.055+1e-10;
 const X=i=>l+(w-l-r)*i/Math.max(1,n-1),Y=v=>t+(h-t-b)*(1-(v-minv)/Math.max(1e-9,maxv-minv));
 const p1=curr.map((v,i)=>`${i?'L':'M'}${X(i).toFixed(2)},${Y(v).toFixed(2)}`).join(' '),p2=prior.map((v,i)=>`${i?'L':'M'}${X(i).toFixed(2)},${Y(v).toFixed(2)}`).join(' ');
 const band=p1+' '+prior.map((v,i)=>`L${X(n-1-i).toFixed(2)},${Y(prior[n-1-i]).toFixed(2)}`).join(' ')+' Z';
 let htm=`<rect x="0" y="0" width="1140" height="280" fill="#fbfdfe"/>`;
 for(let i=0;i<=4;i++){const val=minv+(maxv-minv)*i/4,yy=Y(val);htm+=`<line x1="${l}" y1="${yy}" x2="${w-r}" y2="${yy}" stroke="#e5edf2"/><text x="${l-8}" y="${yy+4}" fill="#607889" text-anchor="end" font-size="12">${esc(metric==='Collections'?'$'+(val/1e6).toFixed(1)+'M':(val*100).toFixed(1)+'%')}</text>`}
 htm+=`<path d="${band}" fill="#80b9ce" opacity=".22"/><path d="${p2}" fill="none" stroke="#ce7d48" stroke-width="3" stroke-dasharray="8 6"/><path d="${p1}" fill="none" stroke="#126f91" stroke-width="4"/><circle cx="${X(n-1)}" cy="${Y(curr.at(-1))}" r="6" fill="#126f91" stroke="white" stroke-width="2"/><circle cx="${X(n-1)}" cy="${Y(prior.at(-1))}" r="6" fill="#ce7d48" stroke="white" stroke-width="2"/><text x="${l}" y="264" fill="#607889" font-size="12">Start</text><text x="${w-r}" y="264" fill="#607889" font-size="12" text-anchor="end">Day ${n} · Nov 11</text>`;
 svg.innerHTML=htm;svg.setAttribute('aria-label',`${metric==='Collections'?'Cumulative collections':'Running denial rates'}: 2026 ${format(curr.at(-1),metric)}, aligned 2025 ${format(prior.at(-1),metric)} over ${n} days`)
}
document.querySelectorAll('select').forEach(el=>el.addEventListener('change',render));render();
</script></body></html>'''
(h/'PowerBI_UX_Nov11_Comparative_KPI_Demo.html').write_text(markup.replace('__ROWS__',js),encoding='utf-8')
print('browser bytes', (h/'PowerBI_UX_Nov11_Comparative_KPI_Demo.html').stat().st_size)
