from pathlib import Path
from collections import Counter
import csv,json
from playwright.sync_api import sync_playwright
P=Path(__file__).parent
read=lambda f:list(csv.DictReader((P/f).open(encoding='utf-8-sig')))
a=read('PowerBI_UX_Dec11_Dependency_Cells.csv'); d=read('PowerBI_UX_Dec11_Calendar.csv')
assert len(a)==len({(r['Source'],r['Target']) for r in a})==100
assert Counter(r['State'] for r in a)=={'Direct edge':13,'No direct edge':68,'Unknown':9,'Not applicable':10}
assert sum(r['Target']=='Audit report' and r['State']=='Direct edge' for r in a)==2
assert all(r['Source']=='Audit report' for r in a if r['State']=='Unknown')
assert next(r['State'] for r in a if r['Source']=='Ingest' and r['Target']=='CRM')=='No direct edge'
assert len({r['Date'] for r in d})==28
assert Counter(r['State'] for r in d)=={'Observed activity':14,'Observed zero':3,'Missing telemetry':3,'Not scheduled':8}
assert all(r['Runs']=='' for r in d if r['State'] in ['Missing telemetry','Not scheduled'])
assert 17/20==.85
j=json.loads((P/'PowerBI_Visual_UX_Catalog.json').read_text()); assert len(j['patterns'])==len({r['id'] for r in j['patterns']})==118;assert len(j['technique_atoms'])==len({r['id'] for r in j['technique_atoms']})==150; assert len(j['influencers'])==67
assert json.loads((P/'PowerBI_Deneb_Dec11_Adjacency.json').read_text())['data']['name']=='dataset'
print('PASS data grain, direct-edge direction and totals, calendar state/coverage, catalog IDs/counts, JSON parse and dataset binding.')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(viewport={'width':1280,'height':1000});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.set_content((P/'PowerBI_UX_Dec11_Compare_Demo.html').read_text());assert p.locator('.matrix td').count()==100;assert p.locator('.matrix .direct').count()==13
 p.select_option('#order','alpha');assert p.locator('.matrix tbody tr').first.locator('th').inner_text()=='Audit report';assert p.locator('.matrix .direct').count()==13
 p.select_option('#source','Audit report');assert p.locator('.matrix .focus').count()==10;assert '9 unknown' in p.locator('#details').inner_text()
 p.select_option('#calmode','sparse');assert p.locator('.day.blank').count()==14
 p.select_option('#calmode','coverage');assert p.locator('.day.missing').count()==3;assert p.locator('.day.zero').count()==3;assert '85%' in p.locator('#calstats').inner_text()
 p.select_option('#order','domain');p.select_option('#source','all');p.screenshot(path=str(P/'PowerBI_UX_Dec11_Demo_Preview.png'),full_page=True)
 p.set_viewport_size({'width':390,'height':844});assert p.evaluate('document.documentElement.scrollWidth <= innerWidth');assert not errors,errors
 p.set_content((P/'PowerBI_Visual_UX_Catalog.html').read_text());p.fill('#q','Directed dependency adjacency');assert p.locator('#count').inner_text()=='1 of 118 patterns shown.';p.fill('#tipq','Expected grain scaffold');assert p.locator('#tipcount').inner_text()=='1 of 150 technique atoms shown.';assert not errors,errors;b.close()
print('PASS Chromium matrix ordering, focus, calendar toggle, desktop screenshot, mobile page width, catalog search and no page errors.')
print('NOT RUN: Deneb Vega-Lite render, native DAX, Power BI Desktop/Service/Embedded, RLS, performance, exports. No cloud deployment.')
