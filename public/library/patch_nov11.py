from pathlib import Path
import json,csv, re
p=Path(__file__).parent
j=json.loads((p/'PowerBI_Visual_UX_Catalog.json').read_text())
# Exact CSV schema, preserve all 93 records, replace last two blank shell rows with mapped ones.
csvpath=p/'PowerBI_Visual_UX_Patterns.csv'
with csvpath.open('r',newline='',encoding='utf-8-sig') as f:reader=csv.DictReader(f);heads=reader.fieldnames;rows=list(reader)
assert len(rows)==95 and rows[92]['ID']=='PBI-UX-093'
rows=rows[:93]
for x in j['patterns'][-2:]:
 def join(k):return ' | '.join(x.get(k,[]))
 row={'ID':x['id'],'Visual pattern':x['pattern'],'Creator/source':x['inspired_by'],'Implementation families':join('implementation_families'),'Preferred implementation':x['preferred_implementation'],'Analytical comparisons':join('comparison_types'),'Technique classes':join('technique_classes'),'Can reproduce':x['duplicate'],'Production fit':x['production_fit'],'Priority':x['priority'],'Build path':x['build'],'Best use':x['best_use'],'Project fit':x['project_example'],'Risk':x['risk'],'Source':x['source_url'],'Data contract':x['data_contract'],'Rights/attribution':x['license_note'],'Evidence status':x['implementation_status']}
 assert set(heads)==set(row)
 rows.append(row)
with csvpath.open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=heads);w.writeheader();w.writerows(rows)
# Extend the proven cumulative report catalog renderer.
script=p/'render_powerbi_catalog.py';text=script.read_text()
original=""" elif t=='glass':"""
insert=""" elif t=='periodkpi':
  for i,(lbl,val,delta,col) in enumerate([('Collections','$6.35M','+3.8%','#23877a'),('Denial rate','7.55%','−0.35 pp','#23877a')]):
   x=12+i*161
   s.append(f'<rect x="{x}" y="9" width="154" height="110" rx="9" fill="white" stroke="#c6dce6"/>')
   s.append(f'<text x="{x+10}" y="27" font-size="11" fill="#46647c">{lbl}</text>')
   s.append(f'<text x="{x+10}" y="59" font-size="22" font-weight="bold" fill="#24465c">{val}</text>')
   s.append(f'<rect x="{x+10}" y="71" width="110" height="20" rx="8" fill="#def2ec"/>')
   s.append(f'<text x="{x+17}" y="85" font-size="11" fill="{col}">{delta} favorable</text>')
   s.append(f'<text x="{x+10}" y="108" font-size="8" fill="#59788d">Jan 1–Nov 11 vs PY</text>')
 elif t=='cumgap':
  s.append('<path d="M24 9V112H325" fill="none" stroke="#adc2d0" stroke-width="1"/>')
  current=[91,86,84,77,70,65,52,46,37,30,18]
  prior=[94,89,80,75,69,58,54,50,47,41,33]
  x=lambda i:27+i*29
  c=' '.join(f'{"L" if i else "M"}{x(i)},{y}' for i,y in enumerate(current))
  q=' '.join(f'{"L" if i else "M"}{x(i)},{y}' for i,y in enumerate(prior))
  rev=' '.join(f'L{x(i)},{prior[i]}' for i in range(10,-1,-1))
  s.append(f'<path d="{c} {rev}Z" fill="#7baec3" opacity=".35"/>')
  s.append(f'<path d="{c}" fill="none" stroke="#187b9d" stroke-width="2.8"/>')
  s.append(f'<path d="{q}" fill="none" stroke="#d69055" stroke-width="2.5" stroke-dasharray="6 3"/>')
  s.append('<text x="27" y="126" font-size="9" fill="#50718a">Jan</text><text x="292" y="126" font-size="9" fill="#50718a">Nov 11</text><text x="192" y="18" font-size="10" fill="#1b698d">CY</text><text x="234" y="18" font-size="10" fill="#a36e3e">PY</text>')
 elif t=='glass':"""
assert original in text;text=text.replace(original,insert,1)
old="""parts.append('<div class="focus" style="margin-top:16px"><div class="label">Latest findings · '+e(J['reviewed'])+'</div><h3>New: forecasting uncertainty · reconciled statement grid · Vega agent quality gates</h3><p>'+e(J['latest_additions']['summary'])+'</p><p><a href="PowerBI_UX_Nov08_Visual_Compare_Demo.html">Open interactive 2-pattern comparison demo ↗</a> · <a href="PowerBI_UX_Nov08_Research_and_Implementation.md">Research / implementation notes ↗</a></p></div>')"""
new="""parts.append('<div class="focus" style="margin-top:16px"><div class="label">Latest findings · '+e(J['reviewed'])+'</div><h3>New: period-matched KPI mosaic · cumulative CY/PY gap</h3><p>'+e(J['latest_additions']['summary'])+'</p><p><a href="PowerBI_UX_Nov11_Comparative_KPI_Demo.html">Open interactive KPI and cumulative-gap comparison ↗</a> · <a href="PowerBI_UX_Nov11_Research_and_Reproduction.md">Research / implementation notes ↗</a></p></div>')"""
assert old in text;text=text.replace(old,new,1)
script.write_text(text)
print('Patched renderer',len(text))
