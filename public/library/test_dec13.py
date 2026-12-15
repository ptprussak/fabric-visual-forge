from pathlib import Path
import csv,json,statistics,math
from playwright.sync_api import sync_playwright
P=Path(__file__).parent
raw=list(csv.DictReader((P/'PowerBI_UX_Dec13_Runs.csv').open())); rows=list(csv.DictReader((P/'PowerBI_UX_Dec13_CDF.csv').open())); assert len(raw)==len({r['RunID'] for r in raw})==40
assert len(rows)==len({(r['Cohort'],r['Threshold']) for r in rows})==42
for g in ['Baseline','Candidate']:
 v=sorted(int(r['Minutes']) for r in raw if r['Cohort']==g); rr=[r for r in rows if r['Cohort']==g]; shares=[float(r['Share']) for r in rr]; assert shares==sorted(shares) and shares[0]==0 and shares[-1]==1
 for r in rr:
  n=sum(x<=int(r['Threshold']) for x in v);assert int(r['N'])==len(v) and int(r['Within'])==n and float(r['Share'])==n/len(v)
 assert statistics.mean(v)==(6 if g=='Baseline' else 5.1);assert v[math.ceil(.9*len(v))-1]==(8 if g=='Baseline' else 12)
j=json.loads((P/'PowerBI_Visual_UX_Catalog.json').read_text()); assert len(j['patterns'])==len({p['id'] for p in j['patterns']})==119;assert len(j['technique_atoms'])==len({p['id'] for p in j['technique_atoms']})==153;assert len(j['influencers'])==69
for f in ['PowerBI_Deneb_Dec13_ECDF.json','PowerBI_Theme_Dec13_Style_Presets.json']:json.loads((P/f).read_text())
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1120,'height':960});errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.set_content((P/'PowerBI_UX_Dec13_Compare_Demo.html').read_text());assert pg.locator('#attainment').inner_text()=='100% → 80%';pg.locator('#hist').click();assert pg.locator('#hist').get_attribute('aria-pressed')=='true';pg.locator('#sla').fill('4');assert pg.locator('#attainment').inner_text()=='20% → 80%';pg.locator('#cdf').click();pg.locator('#sla').fill('0');assert pg.locator('#attainment').inner_text()=='0% → 0%';pg.locator('#sla').fill('20');assert pg.locator('#attainment').inner_text()=='100% → 100%';pg.locator('#sla').fill('8');pg.screenshot(path=str(P/'PowerBI_UX_Dec13_Demo_Preview.png'),full_page=True);pg.set_viewport_size({'width':375,'height':812});assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth');assert not errors,errors
 pg.set_content((P/'PowerBI_Visual_UX_Catalog.html').read_text());pg.locator('#q').fill('crossing SLA attainment');assert pg.locator('#count').inner_text()=='1 of 119 patterns shown.';assert not errors,errors;b.close()
print('PASS: 40 unique runs; 42 unique threshold rows; all exact counts and monotonicity; means and nearest-rank P90; 119 unique pattern IDs, 153 unique atom IDs, 69 creator entries; JSON parse; Chromium chart mode, threshold 0/4/8/20, 375px layout and catalog search. Power BI/Deneb/theme runtime not tested.')
