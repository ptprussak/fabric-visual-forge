from pathlib import Path
from playwright.sync_api import sync_playwright
import csv,json
p=Path(__file__).resolve().parent
j=json.loads((p/'PowerBI_Visual_UX_Catalog.json').read_text())
for k,num in [('patterns',116),('technique_atoms',144)]:
 assert len(j[k])==num==len({x['id'] for x in j[k]})
assert len(j['influencers'])==65
rows=list(csv.DictReader((p/'PowerBI_UX_Dec06_Bookings.csv').open()));assert len(rows)==96
for market in {r['Market'] for r in rows}:
 rr=[r for r in rows if r['Market']==market];assert len(rr)==48
 assert all(len([r for r in rr if r['MonthNo']==str(m)])==4 for m in range(1,13))
for f in p.glob('PowerBI_Deneb_Dec06*.json'):assert json.loads(f.read_text())['data']['name']=='dataset'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']); page=b.new_page(viewport={'width':1200,'height':1550});errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
 page.set_content((p/'PowerBI_UX_Dec06_Compare_Demo.html').read_text());assert page.locator('#season circle').count()==48
 page.screenshot(path=str(p/'PowerBI_UX_Dec06_Demo_Preview.png'),full_page=True)
 page.click('#chrono');assert page.locator('#chrono').get_attribute('aria-pressed')=='true';assert page.locator('#season polyline').count()==1
 page.click('#paired');assert page.locator('#paired').get_attribute('aria-pressed')=='true';assert page.locator('#bars rect').count()==24
 page.select_option('#market','Australia / NZ');expected=sum(int(r['Actual']) for r in rows if r['Market']=='Australia / NZ' and r['Year']=='2025');assert page.locator('#actual').inner_text()==f'{expected:,}'
 page.locator('summary').click();assert page.locator('#exact tr').count()==12
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');assert not errors,errors
 page.set_content((p/'PowerBI_Visual_UX_Catalog.html').read_text());page.fill('#q','Seasonal subseries');assert '1 of 116' in page.locator('#count').inner_text();assert not errors,errors
 b.close()
print('PASS counts, synthetic grain, JSON structure, browser toggles, market switch, accessible table, narrow viewport, catalog filter')
