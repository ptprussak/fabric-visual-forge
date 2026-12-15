from pathlib import Path
import json
P=Path(__file__).parent;f=P/'PowerBI_Visual_UX_Catalog.json'
j=json.loads(f.read_text())
for k,extra in {'comparison_types':['Hierarchy / drilldown','Magnitude / ranking','Composition / mix','Scenario / what-if','Allocation / constrained decision'],'technique_classes':['Animation / transitions']}.items():
 for e in extra:
  if e not in j['classification_schema'][k]:j['classification_schema'][k].append(e)
f.write_text(json.dumps(j,indent=2,ensure_ascii=False))
p=P/'render_powerbi_catalog.py';s=p.read_text()
anchor=" elif t=='glass':"
add=''' elif t=='hierarchy':
  vals=[('Eligibility',.95),('Authorization',.76),('Coding',.67),('Timely filing',.49)]
  for i,(label,v) in enumerate(vals):
   y=11+i*29
   s.append(f'<text x="9" y="{y+12}" font-size="10" fill="#395b71">{label}</text><rect x="108" y="{y}" width="{205*v}" height="17" rx="3" fill="#3b92a4"/><text x="{114+205*v:.0f}" y="{y+12}" font-size="9" fill="#355b70">›</text>')
  s.append('<text x="10" y="128" font-size="9" fill="#667f8c">Click category → sub-causes · 6,100 total</text>')
 elif t=='allocation':
  names=['Eligibility','Authorization','Coding','Timely']
  base=[3,2,3,2];alt=[4,3,2,1]
  for i,n in enumerate(names):
   y=12+i*29;s.append(f'<text x="6" y="{y+13}" font-size="10" fill="#385a6d">{n}</text>')
   s.append(f'<rect x="111" y="{y+2}" width="{base[i]*27}" height="8" rx="2" fill="#a6b9ca"/><rect x="111" y="{y+12}" width="{alt[i]*27}" height="9" rx="2" fill="#20879f"/><text x="{123+alt[i]*27}" y="{y+19}" font-size="9" fill="#3b5364">{alt[i]} u</text>')
  s.append('<text x="9" y="129" font-size="9" fill="#567489">Budget conserved: Σ=10 units</text>')
'''
assert anchor in s;s=s.replace(anchor,add+anchor)
old='<h3>New: cohort correlation matrix · relationship chord</h3>'
assert old in s;s=s.replace(old,'<h3>New: hierarchy drill bars · budget-constrained bar brushing</h3>')
s=s.replace('PowerBI_UX_Nov13_Comparison_Demo.html','PowerBI_UX_Nov15_Interaction_Compare_Demo.html').replace('PowerBI_UX_Nov13_Research_and_Reproduction.md','PowerBI_UX_Nov15_Research_and_Reproduction.md')
# make previous research November 4 consistent but with new Nov15
# remove erroneous newer template claim for untested Vega
p.write_text(s)
print('Patched renderer',len(s))
