from pathlib import Path
from playwright.sync_api import sync_playwright
import json,csv,collections
p=Path(__file__).resolve().parent
j=json.loads((p/'PowerBI_Visual_UX_Catalog.json').read_text());assert len(j['patterns'])==len({x['id'] for x in j['patterns']})==113;assert len(j['technique_atoms'])==len({x['id'] for x in j['technique_atoms']})==136
for file in p.glob('PowerBI_Deneb_Dec02*.json'):json.loads(file.read_text())
a=list(csv.DictReader((p/'PowerBI_UX_Dec02_Milestones.csv').open()));assert all(abs(int(x['X'])-int(y['X']))+abs(int(x['Y'])-int(y['Y']))==1 for x,y in zip(a,a[1:]));assert len({(x['X'],x['Y']) for x in a})==12
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':1200,'height':1000});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content((p/'PowerBI_UX_Dec02_Compare_Demo.html').read_text());assert page.locator('#riskChart circle').count()==20;assert '15%' in page.locator('#risk').inner_text();page.select_option('#scenario','Optimized');assert '4%' in page.locator('#risk').inner_text();page.select_option('#threshold','30');assert '22%' in page.locator('#risk').inner_text();page.select_option('#mode','hist');assert page.locator('#riskChart rect').count()==13
 page.select_option('#routeMode','table');assert page.locator('#routeChart tbody tr').count()==12;page.locator('[data-step="11"]').click();assert 'Verify' in page.locator('#detail').inner_text();page.select_option('#routeMode','snake');page.locator('[data-step="1"]').focus();page.keyboard.press('Enter');assert 'Inventory' in page.locator('#detail').inner_text();page.select_option('#scenario','Baseline');page.select_option('#threshold','45');page.select_option('#mode','dot');page.select_option('#step','8');page.screenshot(path=str(p/'PowerBI_UX_Dec02_Demo_Preview.png'),full_page=True)
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.set_content((p/'PowerBI_Visual_UX_Catalog.html').read_text());assert page.locator('#patt tbody tr').count()==113;page.fill('#q','quantile dotplot');assert '1 of 113' in page.locator('#count').inner_text();page.fill('#tipq','midpoint quantiles');assert '1 of 136' in page.locator('#tipcount').inner_text();assert not errors,errors;b.close()
print('Static and browser interaction tests passed')
