from pathlib import Path
from playwright.sync_api import sync_playwright
import csv,json
p=Path(__file__).parent
rows=list(csv.DictReader((p/'PowerBI_UX_Dec09_Tasks.csv').open()))
with sync_playwright() as w:
 browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=browser.new_page(viewport={'width':1200,'height':950}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content((p/'PowerBI_UX_Dec09_Compare_Demo.html').read_text())
 assert page.locator('#board g[data-state]').count()==12
 assert page.locator('#due').inner_text()=='10/12' and page.locator('#done').inner_text()=='8/12' and page.locator('#overdue').inner_text()=='2'
 assert page.locator('#day').is_disabled()
 page.screenshot(path=str(p/'PowerBI_UX_Dec09_Demo_Preview.png'),full_page=True)
 page.select_option('#mode','replay')
 for d in range(1,10):
  page.locator('#day').evaluate('(el,d)=>{el.value=d;el.dispatchEvent(new Event("input"))}',d)
  due=sum(int(r['DueDay'])<=d for r in rows);done=sum(bool(r['DoneDay']) and int(r['DoneDay'])<=d for r in rows);over=sum(int(r['DueDay'])<=d and (not r['DoneDay'] or int(r['DoneDay'])>d) for r in rows)
  assert page.locator('#due').inner_text()==f'{due}/12' and page.locator('#done').inner_text()==f'{done}/12' and page.locator('#overdue').inner_text()==str(over)
  assert page.locator('#board g[data-state="Complete"]').count()==done
  assert page.locator('#detail tr').count()==12
 for d in (1,9,25):
  page.locator('#holiday').evaluate('(el,d)=>{el.value=d;el.dispatchEvent(new Event("input"))}',d)
  assert page.locator('#tree circle[data-lit="true"]').count()==d and page.locator('#left').inner_text()==str(25-d)
 page.select_option('#mode','snapshot');assert page.locator('#dlabel').inner_text()=='9'
 page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
 page.set_content((p/'PowerBI_Visual_UX_Catalog.html').read_text());assert page.locator('#count').inner_text()=='117 of 117 patterns shown.';page.fill('#q','Data-bound semantic pictogram'); assert page.locator('#count').inner_text()=='1 of 117 patterns shown.'
 page.fill('#tipq','PBI-TIP-147');assert page.locator('#tipcount').inner_text()=='1 of 147 technique atoms shown.'
 assert not errors,errors
 browser.close()
print('PASS: all 9 replay dates, holiday boundaries, snapshot, mobile overflow, catalog search, no JS errors')
