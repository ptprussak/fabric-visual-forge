from pathlib import Path
from playwright.sync_api import sync_playwright
P=Path(__file__).parent
report=[]
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 page=browser.new_page(viewport={'width':1350,'height':930},device_scale_factor=1)
 errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
 page.set_content((P/'PowerBI_UX_Nov15_Interaction_Compare_Demo.html').read_text(),wait_until='load')
 assert page.locator('#hierTotal').inner_text()=='6,100',page.locator('#hierTotal').inner_text()
 assert page.locator('.chartrow').count()==4
 page.get_by_role('button',name='Eligibility, 2,050 claims, drill down').click()
 assert page.locator('#hierTotal').inner_text()=='2,050'
 assert page.locator('.chartrow').count()==3
 page.locator('#back').click()
 assert page.locator('#hierTotal').inner_text()=='6,100'
 report.append('hierarchy drill/back/reset pass')
 assert page.locator('#used').inner_text()=='10'
 base=page.locator('#baseexpected').inner_text();assert base
 page.get_by_role('button',name='Increase Eligibility allocation').click()
 assert page.locator('#used').inner_text()=='10'
 assert page.locator('#expected').inner_text()
 # after first change, donor fallback from coding (3->2), and root same
 page.locator('#resetalloc').click()
 assert page.locator('#used').inner_text()=='10'
 assert page.locator('#expected').inner_text()==page.locator('#baseexpected').inner_text()
 page.locator('#vegaTab').click()
 assert 'Deneb' in page.locator('#approachText').inner_text()
 report.append('allocation fixed-budget, reset and view-switch pass')
 assert page.locator('#calendar span').count()==28
 assert page.locator('#calendar .miss').count()==3
 assert not errors,errors
 page.screenshot(path=str(P/'PowerBI_UX_Nov15_Interaction_Compare_Preview.png'),full_page=True)
 report.append('browser visual screenshot saved')
 # catalog filters
 cat=browser.new_page(viewport={'width':1350,'height':820})
 cat_errors=[];cat.on('pageerror',lambda e:cat_errors.append(str(e)))
 cat.set_content((P/'PowerBI_Visual_UX_Catalog.html').read_text(),wait_until='load')
 assert '99 patterns' in cat.title(),cat.title()
 cat.locator('#q').fill('drillable hierarchical ranked')
 visible=cat.locator('#patt tbody tr:visible')
 assert visible.count()==1,visible.count()
 assert 'PBI-UX-098' in visible.first.inner_text()
 cat.locator('#q').fill('')
 cat.locator('#q').fill('budget-conserving')
 print('CAPACITY SEARCH',cat.locator('#patt tbody tr:visible').count(),cat.locator('#patt tbody tr:visible').all_inner_texts()[:6]);assert cat.locator('#patt tbody tr:visible').count()>=1
 assert not cat_errors,cat_errors
 report.append('catalog search/filter and JS runtime pass')
 mobile=browser.new_page(viewport={'width':390,'height':844},device_scale_factor=1)
 mobile.set_content((P/'PowerBI_UX_Nov15_Interaction_Compare_Demo.html').read_text(),wait_until='load')
 assert mobile.locator('#used').inner_text()=='10'
 report.append('mobile responsive open pass')
 browser.close()
(P/'PowerBI_UX_Nov15_Test_Evidence.txt').write_text('\n'.join(report)+'\n')
print('\n'.join(report))
