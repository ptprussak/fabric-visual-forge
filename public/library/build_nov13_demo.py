from pathlib import Path
import json,csv,html
base=Path('/mnt/data/pbiux_2026-11-13')
with (base/'PowerBI_RCM_Correlation_Pairs_Synthetic.csv').open() as f: corr=list(csv.DictReader(f))
with (base/'PowerBI_Travel_Source_TourStyle_Synthetic.csv').open() as f: links=list(csv.DictReader(f))
for a in corr:a['Correlation']=float(a['Correlation']);a['SampleN']=int(a['SampleN']);a['IsLowerTriangle']=int(a['IsLowerTriangle'])
for a in links:a['BookingCount']=int(a['BookingCount'])
s=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Power BI UX | Correlation & relationship visual A/B</title>
<style>
:root{{--ink:#213850;--muted:#617589;--blue:#296c8d;--teal:#2c8c88;--amber:#cd8765;--surface:#f4f7fb;--line:#dbe5ed}}
*{{box-sizing:border-box}} body{{margin:0;background:#e9eff5;font:15px/1.5 system-ui,-apple-system,Segoe UI,Arial;color:var(--ink)}}main{{max-width:1240px;margin:22px auto;padding:30px;background:white;border-radius:18px;box-shadow:0 10px 36px #172c4410}} h1{{font-size:clamp(29px,3vw,42px);line-height:1.12;margin:9px 0 14px}}h2{{font-size:22px}}h3{{font-size:17px;margin:3px 0 10px}}p{{margin:8px 0}} .eyebrow{{font-size:11px;letter-spacing:.13em;font-weight:bold;color:#537b95;text-transform:uppercase}}.intro{{color:#62788d;max-width:840px}} .tabs{{display:flex;gap:9px;flex-wrap:wrap;margin:22px 0}}button,select,input{{font:inherit}}.tabs button{{border:1px solid #a9c1d2;background:white;color:#30536d;border-radius:22px;padding:9px 18px;cursor:pointer}}.tabs button[aria-selected=true]{{background:#205774;color:white;border-color:#205774}} .controls{{display:flex;align-items:center;flex-wrap:wrap;gap:14px;margin:12px 0 22px}} .controls label{{font-weight:650;font-size:13px;display:inline-flex;gap:10px;align-items:center}}select{{background:white;padding:9px;border:1px solid #bfd0db;border-radius:8px;min-width:190px}}.grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}}.panel{{border:1px solid var(--line);border-radius:13px;padding:18px;min-width:0;background:white}}.panel.subtle{{background:#f9fbfd}}.subtitle{{font-size:13px;color:var(--muted)}}.stat{{font-weight:700;font-size:24px}}.kpis{{display:flex;gap:17px;margin:13px 0 16px;flex-wrap:wrap}}.kpi{{background:#f3f8fb;border-radius:9px;padding:10px 14px}}.kpi label{{display:block;font-size:11px;color:var(--muted)}}.chart{{width:100%;min-height:378px;overflow:auto}}.heat{{border-collapse:separate;border-spacing:3px;font-size:10px;margin-top:15px}}.heat th{{text-align:center;color:#577084;font-weight:650;font-size:10px;max-width:78px;min-width:53px;line-height:1.1}}.heat .rowh{{text-align:left;min-width:82px}}.heat td{{min-width:50px;height:42px;text-align:center;font-size:12px;font-weight:700;border-radius:4px;cursor:pointer}}.heat td.na{{background:none!important;cursor:default}}.heat td:focus-visible{{outline:3px solid #3b84c3;outline-offset:1px}}.notes{{border-left:4px solid #498aa4;background:#eff6fa;padding:15px 17px;margin-top:20px;border-radius:7px}}.details{{min-height:62px;border-top:1px solid var(--line);margin-top:15px;padding:12px 0;color:#44677c;font-size:13px}}svg{{display:block;max-width:100%}} #chordChart svg text,#chordChart svg circle{{pointer-events:none}} .matrix{{border-collapse:collapse;width:100%;font-size:12px}}.matrix th,.matrix td{{border:1px solid #dce6ed;padding:11px 6px;text-align:right}}.matrix th:first-child,.matrix td:first-child{{text-align:left}}.matrix th{{background:#eef4f8;white-space:nowrap}}.matrix .hot{{background:#d4e9ef;font-weight:bold}}.footer{{font-size:12px;margin-top:26px;padding-top:17px;border-top:1px solid var(--line);color:#65798b}}.focusline{{background:#eff8fc;padding:12px 14px;border-radius:8px}} .hidden{{display:none}}input[type=range]{{accent-color:#2b7d99}} @media(max-width:820px){{main{{padding:18px;margin:0}}.grid{{grid-template-columns:1fr}}.chart{{min-height:320px}}}}
</style></head><body><main>
<div class="eyebrow">Independent visual UX comparison · November 13, 2026 · synthetic data</div>
<h1>Can we reproduce the effect—and does it improve the decision?</h1>
<p class="intro">Two chart families absent from the previous toolbox: a correlation matrix to find KPI co-movement, and a circular chord view for market-to-product relationships. Every view includes a simple, auditable alternative.</p>
<div class="tabs" role="tablist" aria-label="Visual patterns"><button id="tabCorr" role="tab" aria-selected="true">KPI correlation</button><button id="tabChord" role="tab" aria-selected="false">Relationship chord</button></div>
<section id="secCorr"><div class="controls"><label>Fictional payer <select id="payer"></select></label><label>Fade |r| below <input id="strength" type="range" min="0" max="0.9" step="0.05" value="0.45"><output id="strengthVal">0.45</output></label><label><input id="values" type="checkbox" checked> Show values</label></div>
<div class="grid"><div class="panel"><div class="eyebrow">A · native Matrix benchmark</div><h3>Complete coefficient grid</h3><p class="subtitle">Simple to build, click-to-filter semantics familiar, exact values; redundant upper half consumes space.</p><div id="nativeHeat" class="chart"></div></div><div class="panel"><div class="eyebrow">B · Deneb reproduction direction</div><h3>Lower triangular matrix</h3><p class="subtitle">Fixed -1 to +1 scale, no redundant pairs and a stronger scanning pattern. This is an HTML mockup of the Deneb starter.</p><div id="denebHeat" class="chart"></div></div></div>
<div class="focusline"><strong>Cell inspection:</strong> <span id="corrDetail">Select any coefficient to see its exact interpretation.</span></div>
<div class="notes"><strong>Business decision:</strong> Which RCM metrics move together *within a payer* over 36 aligned months? Higher association suggests where to investigate, not what causes what. Paired observations, missing data, autocorrelation and common time trends must be checked before this is treated as evidence.</div></section>
<section id="secChord" class="hidden"><div class="controls"><label>Focus source market <select id="market"><option value="">All source markets</option></select></label><label><input id="matrixFirst" type="checkbox"> Prefer exact Matrix first</label></div>
<div class="kpis"><div class="kpi"><label>Fictional unique bookings</label><div class="stat" id="totalBookings"></div></div><div class="kpi"><label>Number of market-style pairs</label><div class="stat" id="totalLinks"></div></div></div>
<div class="grid"><div class="panel"><div class="eyebrow">A · relationship storytelling</div><h3>Circular chord-inspired links</h3><p class="subtitle">Hover lines to see each market-tour pairing. Ribbon width conveys connection weight but not exact comparisons.</p><div id="chordChart" class="chart" aria-label="Circular relationship visualization"></div></div><div class="panel"><div class="eyebrow">B · precise analytical alternative</div><h3>Native Matrix: bookings by source and tour style</h3><p class="subtitle">Correct at glance and screen-reader/table friendly. Values are fixed and no duplicate bookings are allowed.</p><div id="matrixChart" class="chart"></div></div></div>
<div class="focusline"><strong>Link inspection:</strong> <span id="chordDetail">Hover a relationship or select a market.</span></div>
<div class="notes"><strong>Business decision:</strong> For Travel, which source markets disproportionately choose a tour style? A chord is useful for presentation. Use a ranked matrix and normalized percentages for commercial decisions. When multiple tours occur per booking, define attribution before aggregating.</div></section>
<div class="footer">Prototype only. Browser SVG is original code and not a PBIX, certified custom visual, or proof of Desktop/Service/RLS behavior. All data is fictional. Sources: <a href="https://github.com/avatorl/Deneb-Vega-Templates">Power of BI templates</a> · <a href="https://github.com/PBI-David/Deneb-Showcase">PBI-David</a> · <a href="https://github.com/CodeWithBehnam/vegaviz">VegaViz</a>. Native and Deneb production acceptance gates are described in the companion research guide.</div>
</main>
<script>
const CORR={json.dumps(corr,separators=(',',':'))};
const LINKS={json.dumps(links,separators=(',',':'))};
const M={json.dumps(['Denial rate','Rework rate','Payment lag','Days in AR','AR 120+','NCR'])};
const PAYERS={json.dumps(['Northstar Health','MetroCare Plus','Harbor Select'])};
const CHANNELS={json.dumps(['North America','United Kingdom','Australia/NZ','Latin America'])};
const STYLES={json.dumps(['Discovery','Escorted','Adventure','Premium'])};
const NAMES=[...CHANNELS,...STYLES];
const COLORS=['#337b9a','#5da593','#b88a73','#8b8db5','#3f8bb4','#74ab8d','#aa80a5','#d4a369'];
function el(id){{return document.getElementById(id)}}
function colorFor(r){{const v=Math.max(-1,Math.min(1,r)); const a=v<0?[188,82,67]:[32,110,142];const f=Math.abs(v);const white=[250,250,252];return `rgb(${{white.map((x,i)=>Math.round(x+(a[i]-x)*f)).join(',')}})`}}
function luminanceText(r){{return Math.abs(r)>.62?'white':'#233d55'}}
function renderHeat(target,tri){{const payer=el('payer').value;const threshold=+el('strength').value;const show=el('values').checked;let h='<table class="heat" aria-label="Pairwise Pearson correlation"><thead><tr><th></th>'+M.map(v=>`<th>${{v.replace(' rate','%').replace('Payment','Pay').replace('Days in','Days').replace('AR 120+','120+')}}</th>`).join('')+'</tr></thead><tbody>';
for(let i=0;i<M.length;i++){{h+=`<tr><th class="rowh">${{M[i]}}</th>`;
for(let j=0;j<M.length;j++){{const item=CORR.find(r=>r.Payer===payer&&r.MetricX===M[j]&&r.MetricY===M[i]);const missing=tri && j>i;
if(missing){{h+='<td class="na"></td>';continue}}
const op=Math.abs(item.Correlation)<threshold?.33:1;h+=`<td tabindex="0" role="button" data-x="${{j}}" data-y="${{i}}" title="${{M[j]}} vs ${{M[i]}}; r=${{item.Correlation.toFixed(3)}}; n=${{item.SampleN}}" style="background:${{colorFor(item.Correlation)}};opacity:${{op}};color:${{luminanceText(item.Correlation)}}">${{show?item.Correlation.toFixed(2):''}}</td>`;
}}h+='</tr>'}}
h+='</tbody></table><div style="font-size:12px;color:#648095">Red = negative · White = ~0 · Blue = positive · fixed [-1,+1] scale · 36 paired months</div>';
el(target).innerHTML=h; el(target).querySelectorAll('td[data-x]').forEach(e=>{{const click=()=>{{let a=M[+e.dataset.x],b=M[+e.dataset.y];const v=CORR.find(r=>r.Payer===payer&&r.MetricX===a&&r.MetricY===b);el('corrDetail').textContent=`${{payer}}: ${{a}} vs ${{b}}, Pearson r = ${{v.Correlation.toFixed(3)}} over ${{v.SampleN}} same-month pairs. ${{a===b?'Diagonal = 1 by definition.':'Descriptive association only; no causal inference.'}}`}};e.addEventListener('click',click);e.addEventListener('keydown',ev=>{{if(ev.key==='Enter'||ev.key===' '){{ev.preventDefault();click()}}}})}});
}}
function showCorrelations(){{el('strengthVal').textContent=(+el('strength').value).toFixed(2);renderHeat('nativeHeat',false);renderHeat('denebHeat',true)}}
function point(angle,r,cx=255,cy=198){{return [cx+Math.cos(angle)*r,cy+Math.sin(angle)*r]}}
function svgArc(start,end,r,cx=255,cy=198){{const [x1,y1]=point(start,r,cx,cy),[x2,y2]=point(end,r,cx,cy);return `M${{x1.toFixed(1)}},${{y1.toFixed(1)}} A${{r}},${{r}} 0 0,1 ${{x2.toFixed(1)}},${{y2.toFixed(1)}}`}}
function renderChord(){{const focus=el('market').value,top=el('matrixFirst').checked;
const angles=NAMES.map((name,i)=>-Math.PI/2+i*2*Math.PI/8+0.12);
let svg='<svg viewBox="0 0 520 402" role="img" aria-label="Eight-node circular flow relationship drawing">';
LINKS.forEach((l,k)=>{{const si=CHANNELS.indexOf(l.SourceGroup),ti=STYLES.indexOf(l.TargetGroup)+4;
const [x1,y1]=point(angles[si],145),[x2,y2]=point(angles[ti],145); const chosen=(!focus||l.SourceGroup===focus);
const opacity=chosen?(top?.19:.30):.045,stroke=COLORS[si];
svg+=`<path class="edge" data-k="${{k}}" d="M${{x1.toFixed(1)}},${{y1.toFixed(1)}} Q255,198 ${{x2.toFixed(1)}},${{y2.toFixed(1)}}" stroke="${{stroke}}" stroke-width="${{(1.4+l.BookingCount/420*11).toFixed(1)}}" stroke-opacity="${{opacity}}" fill="none" stroke-linecap="round"><title>${{l.SourceGroup}} → ${{l.TargetGroup}}: ${{l.BookingCount}} bookings</title></path>`;
}});
angles.forEach((a,i)=>{{const rr=158; svg+=`<path d="${{svgArc(a-.29,a+.29,rr)}}" fill="none" stroke="${{COLORS[i]}}" stroke-width="14" stroke-linecap="round"/>`;
const [x,y]=point(a,193);const side=x<255?'end':'start'; const txt=NAMES[i].replace('North America','North Am.').replace('United Kingdom','United K.');
svg+=`<text x="${{x.toFixed(1)}}" y="${{y.toFixed(1)}}" text-anchor="${{side}}" font-size="12" fill="#35566e">${{txt}}</text>`;
}});svg+='<circle cx="255" cy="198" r="23" fill="#fff" stroke="#dce7ee"/><text x="255" y="203" text-anchor="middle" font-size="12" fill="#355b71">2,765</text></svg>';
el('chordChart').innerHTML=svg;
el('chordChart').querySelectorAll('.edge').forEach(edge=>edge.addEventListener('mouseenter',()=>{{const l=LINKS[+edge.dataset.k];el('chordDetail').textContent=`${{l.SourceGroup}} → ${{l.TargetGroup}}: ${{l.BookingCount.toLocaleString()}} unique fictional bookings`;edge.setAttribute('stroke-opacity','.95')}}));
el('chordChart').querySelectorAll('.edge').forEach(edge=>edge.addEventListener('mouseleave',()=>showChordHint()));
renderMatrix();
}}
function showChordHint(){{const focus=el('market').value; el('chordDetail').textContent=focus?`Focused on ${{focus}}. Hover each link for its count. Matrix remains the precision baseline.`:'Hover a relationship or select a market.';renderChordOpacity()}}
function renderChordOpacity(){{const focus=el('market').value,dim=el('matrixFirst').checked;el('chordChart').querySelectorAll('.edge').forEach(edge=>{{const l=LINKS[+edge.dataset.k];edge.setAttribute('stroke-opacity',(!focus||l.SourceGroup===focus)?(dim?.19:.30):.045)}})}}
function renderMatrix(){{const focus=el('market').value;let t='<table class="matrix"><thead><tr><th>Market</th>'+STYLES.map(v=>`<th>${{v}}</th>`).join('')+'<th>Total</th></tr></thead><tbody>';
CHANNELS.forEach(source=>{{const arr=STYLES.map(target=>LINKS.find(l=>l.SourceGroup===source&&l.TargetGroup===target).BookingCount),total=arr.reduce((a,b)=>a+b,0);
t+=`<tr style="opacity:${{focus&&focus!==source?.25:1}}"><th>${{source}}</th>`+arr.map(v=>`<td style="background:rgba(44,139,164,${{(.07+v/420*.3).toFixed(3)}})">${{v.toLocaleString()}}</td>`).join('')+`<td><strong>${{total.toLocaleString()}}</strong></td></tr>`;}});
t+='<tr><th><strong>Grand total</strong></th>'+STYLES.map(style=>`<td><strong>${{LINKS.filter(l=>l.TargetGroup===style).reduce((a,b)=>a+b.BookingCount,0).toLocaleString()}}</strong></td>`).join('')+'<td><strong>2,765</strong></td></tr></tbody></table>';el('matrixChart').innerHTML=t;}}
PAYERS.forEach(v=>el('payer').add(new Option(v,v)));CHANNELS.forEach(v=>el('market').add(new Option(v,v)));
['payer','strength','values'].forEach(v=>el(v).addEventListener('input',showCorrelations));
['market','matrixFirst'].forEach(v=>el(v).addEventListener('input',()=>{{renderChord();showChordHint()}}));
for(const [btn,sec,other,otherSec] of [['tabCorr','secCorr','tabChord','secChord'],['tabChord','secChord','tabCorr','secCorr']]){{el(btn).addEventListener('click',()=>{{el(btn).setAttribute('aria-selected','true');el(other).setAttribute('aria-selected','false');el(sec).classList.remove('hidden');el(otherSec).classList.add('hidden')}})}}
el('totalBookings').textContent=LINKS.reduce((a,b)=>a+b.BookingCount,0).toLocaleString();el('totalLinks').textContent=LINKS.length;showCorrelations();renderChord();
</script></body></html>'''
(base/'PowerBI_UX_Nov13_Comparison_Demo.html').write_text(s)
print('demo bytes',len(s))
