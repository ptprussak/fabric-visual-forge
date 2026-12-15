from pathlib import Path
import csv,json,html
P=Path(__file__).parent
bins=list(csv.DictReader(open(P/'PowerBI_RCM_Density_Bins_Synthetic.csv')))
for b in bins:
 for k in ['DaysFrom','DaysTo','AmountFrom','AmountTo','ClaimCount']:b[k]=int(b[k])
js=json.dumps(bins,separators=(',',':'))
s='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Scatter sampling vs count-preserving density · Power BI UX Lab</title>
<style>
:root{--text:#122539;--muted:#607083;--teal:#176c8c;--bg:#eaf0f5;--line:#d5e0e9}*{box-sizing:border-box}body{margin:0;font:15px/1.48 system-ui,Segoe UI,Arial;background:var(--bg);color:var(--text)}main{max-width:1280px;margin:28px auto;background:white;border-radius:18px;padding:28px;box-shadow:0 10px 40px #18365416}.top{background:linear-gradient(110deg,#173954,#166c80);border-radius:14px;padding:25px 27px;color:white}h1{margin:3px 0 10px;font-size:clamp(24px,3vw,36px);line-height:1.1}.top p{color:#d3e7f3;margin:0;max-width:870px}.kpis{display:flex;gap:10px;flex-wrap:wrap;margin:18px 0}.kpi{background:#e8f2f7;border-radius:8px;padding:9px 13px;min-width:140px}.kpi strong{display:block;font-size:22px}.kpi span{font-size:12px;color:#4b697e}.controls{display:flex;gap:14px;flex-wrap:wrap;align-items:center;padding:14px 0}select{border:1px solid #a9c1d3;background:white;padding:8px;border-radius:6px;font:inherit}.twocol{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:17px}.plot{border:1px solid var(--line);padding:12px;border-radius:11px;background:#fff}.plot h2{margin:0 0 3px;font-size:17px}.plot p{margin:0 0 8px;color:var(--muted);font-size:12px}.plot canvas{width:100%;height:auto;aspect-ratio:800/480;display:block;max-height:400px;background:#fff}#tip{min-height:19px;color:#385f76;font-size:12px;margin-top:5px}.note{padding:15px;background:#eef6f9;border-left:4px solid #39839e;margin-top:19px;border-radius:5px;font-size:14px}.note strong{color:#174960}table{border-collapse:collapse;width:100%;font-size:13px}th,td{border-bottom:1px solid #e2eaf1;text-align:left;padding:8px}th{background:#f0f6fa}h3{margin:26px 0 9px}a{color:#146e9f}@media(max-width:790px){main{margin:0;padding:12px}.twocol{grid-template-columns:1fr}.top{padding:20px}}</style></head><body><main><section class="top"><div style="font-size:12px;letter-spacing:.07em">POWER BI UX TOOLBOX · ORIGINAL CONCEPT DEMO · 2026-11-04</div><h1>When a scatterplot hides the density</h1><p>A simulated visual-reduction comparison using <strong>18,000 fictional claims</strong> and the same preaggregated 2D bin counts. The right chart is count-preserving; the left displays an illustrative subsample. This is not a reproduction of Power BI's proprietary high-density sampling algorithm.</p></section>
<div class="kpis"><div class="kpi"><strong id="total">18,000</strong><span>Eligible synthetic claims</span></div><div class="kpi"><strong id="shown">3,500</strong><span>Displayed dots (illustrative)</span></div><div class="kpi"><strong id="pct">19.4%</strong><span>Rows represented as marks</span></div><div class="kpi"><strong id="nb">309</strong><span>Occupied bins (all source claims)</span></div></div>
<div class="controls"><label for="sample">Illustrative dot rendering:</label><select id="sample"><option value="3500" selected>3,500 marks</option><option value="10000">10,000 marks</option><option value="18000">All 18,000 marks</option></select><span style="color:var(--muted);font-size:12px">Move over the heatmap to see exact bin counts.</span></div>
<div class="twocol"><div class="plot"><h2>Scatter — point positions</h2><p>Sampled dots show patterns, not the actual population count in each bin.</p><canvas id="scatter" width="800" height="480" role="img" aria-label="Scatter sample of payment days versus charge amount"></canvas></div><div class="plot"><h2>Binned heatmap — complete counts</h2><p>Every synthetic claim contributes to exactly one count bin; color indicates frequency.</p><canvas id="heat" width="800" height="480" role="img" aria-label="Full count density heatmap by 10-day payment lag and $2,000 billed amount bins"></canvas><div id="tip" role="status">Hover to inspect a bin.</div></div></div>
<div class="note"><strong>Analytical decision:</strong> for operational density and workload concentration, the right-hand design is preferable. But binned aggregation trades away individual record locations. Retain a drill-through table, an exact total-count reconciliation and RLS-safe binning. Do not interpret color-intensity across different filtering windows without a consistent scale.</div>
<h3>Highest-frequency synthetic bins</h3><table id="top"><thead><tr><th>Days-to-pay interval</th><th>Claim amount band</th><th>Claim count</th><th>Share of eligible claims</th></tr></thead><tbody></tbody></table>
<p style="font-size:12px;color:#607083">Construction: original synthetic data and browser code, created for UX evaluation—not a Power BI visual or a claim about how Microsoft samples points. Read <a href="https://kerrykolosko.com/a-matter-of-scatter/">Kerry Kolosko's article</a> for the source discussion. The linked JSON starter reproduces the right-hand analytical grammar in Deneb.</p></main>
<script>
const bins=__DATA__;
const total=bins.reduce((a,b)=>a+b.ClaimCount,0);
let seed=20261104;function rnd(){seed=(1664525*seed+1013904223)>>>0;return seed/4294967296;}
let dots=[];for(const b of bins)for(let j=0;j<b.ClaimCount;j++)dots.push([b.DaysFrom+10*rnd(),b.AmountFrom+2000*rnd()]);
for(let i=dots.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[dots[i],dots[j]]=[dots[j],dots[i]];}
const m={l:83,r:22,t:24,b:53},W=800,H=480;
const px=x=>m.l+(x/180)*(W-m.l-m.r),py=y=>H-m.b-(y/60000)*(H-m.t-m.b);
function axes(ctx){ctx.fillStyle='#fff';ctx.fillRect(0,0,W,H);ctx.strokeStyle='#d8e3ee';ctx.lineWidth=1;ctx.fillStyle='#5b7080';ctx.font='19px Segoe UI,Arial';
 for(let x=0;x<=180;x+=30){const xx=px(x);ctx.beginPath();ctx.moveTo(xx,m.t);ctx.lineTo(xx,H-m.b);ctx.stroke();ctx.fillText(String(x),xx-10,H-24);}
 for(let y=0;y<=60000;y+=10000){const yy=py(y);ctx.beginPath();ctx.moveTo(m.l,yy);ctx.lineTo(W-m.r,yy);ctx.stroke();ctx.fillText(y===0?'$0':`$${y/1000}k`,24,yy+6);}
 ctx.fillStyle='#375168';ctx.font='21px Segoe UI';ctx.fillText('Days to payment',W/2-68,H-3);ctx.save();ctx.translate(17,H/2+80);ctx.rotate(-Math.PI/2);ctx.fillText('Charge amount',0,0);ctx.restore();}
const cs=document.getElementById('scatter'),ch=document.getElementById('heat'),ss=cs.getContext('2d'),sh=ch.getContext('2d');
function interpolate(a,b,t){return a.map((v,i)=>Math.round(v+(b[i]-v)*t))};function color(c){let t=Math.min(1,Math.sqrt(c/260));const col=interpolate([232,243,249],[22,89,127],t);return `rgb(${col.join(',')})`}
function render(n){axes(ss);ss.fillStyle='rgba(24,93,136,.20)';for(let i=0;i<n;i++){const d=dots[i];ss.beginPath();ss.arc(px(d[0]),py(d[1]),2.1,0,Math.PI*2);ss.fill();}
 axes(sh);for(const b of bins){const x=px(b.DaysFrom),y=py(b.AmountTo),w=px(b.DaysTo)-x,h=py(b.AmountFrom)-y;sh.fillStyle=color(b.ClaimCount);sh.fillRect(x,y,w+0.4,h+0.4)}
 document.getElementById('shown').textContent=n.toLocaleString();document.getElementById('pct').textContent=(100*n/total).toFixed(1)+'%';}
const input=document.getElementById('sample');input.addEventListener('change',()=>render(Number(input.value)));render(3500);
const map=new Map(bins.map(b=>[b.DaysFrom+'|'+b.AmountFrom,b]));
ch.addEventListener('mousemove',ev=>{const r=ch.getBoundingClientRect(),x=(ev.clientX-r.left)/r.width*W,y=(ev.clientY-r.top)/r.height*H;
 const lag=Math.floor(((x-m.l)/(W-m.l-m.r)*180)/10)*10,amt=Math.floor(((H-m.b-y)/(H-m.t-m.b)*60000)/2000)*2000;const bin=map.get(lag+'|'+amt);const out=document.getElementById('tip');
 if(lag<0||lag>=180||amt<0||amt>=60000)out.textContent='Hover to inspect a bin.';else out.textContent=`Days ${lag}–${lag+10}; charge $${amt.toLocaleString()}–$${(amt+2000).toLocaleString()}: ${(bin?.ClaimCount||0).toLocaleString()} claims`;});
const body=document.querySelector('#top tbody');for(const b of [...bins].sort((a,b)=>b.ClaimCount-a.ClaimCount).slice(0,6)){const tr=document.createElement('tr');for(const t of [`${b.DaysFrom}–${b.DaysTo} days`,`$${b.AmountFrom.toLocaleString()}–$${b.AmountTo.toLocaleString()}`,b.ClaimCount.toLocaleString(),(100*b.ClaimCount/total).toFixed(2)+'%']){const c=document.createElement('td');c.textContent=t;tr.appendChild(c)}body.appendChild(tr)};
</script></body></html>'''
s=s.replace('__DATA__',js)
(P/'PowerBI_UX_Nov04_Density_Compare_Demo.html').write_text(s)
print('wrote',len(s),'bytes')
