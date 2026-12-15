from playwright.sync_api import sync_playwright
from pathlib import Path
p=Path('/mnt/data/pbiux_2026-11-13'); errors=[]
with sync_playwright() as w:
 browser=w.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 pg=browser.new_page(viewport={'width':1366,'height':900},device_scale_factor=1)
 pg.on('pageerror',lambda e:errors.append(str(e)))
 pg.set_content((p/'PowerBI_UX_Nov13_Comparison_Demo.html').read_text(),wait_until='load')
 assert pg.locator('#nativeHeat td[data-x]').count()==36
 assert pg.locator('#denebHeat td[data-x]').count()==21
 pg.locator('#payer').select_option('MetroCare Plus')
 pg.locator('#strength').fill('0.65')
 pg.locator('#denebHeat td[data-x]').first.click()
 assert 'MetroCare Plus' in pg.locator('#corrDetail').inner_text()
 pg.screenshot(path=str(p/'PowerBI_UX_Nov13_Correlation_Preview.png'),full_page=True)
 pg.locator('#tabChord').click()
 assert pg.locator('#chordChart .edge').count()==16
 pg.locator('#market').select_option('Australia/NZ')
 assert 'Australia/NZ' in pg.locator('#chordDetail').inner_text()
 assert pg.locator('#matrixChart').inner_text().count('2,765')==1
 pg.locator('#chordChart .edge').first.dispatch_event('mouseenter')
 pg.screenshot(path=str(p/'PowerBI_UX_Nov13_Chord_Preview.png'),full_page=True)
 assert not errors,errors
 pg2=browser.new_page(viewport={'width':1440,'height':900},device_scale_factor=1)
 pg2.on('pageerror',lambda e:errors.append(str(e)))
 pg2.set_content((p/'PowerBI_Visual_UX_Catalog.html').read_text(),wait_until='load')
 assert '97' in pg2.locator('.stats').inner_text()
 pg2.locator('#q').fill('correlation matrix')
 assert pg2.locator('#patt tbody tr:visible').count()>=1
 pg2.locator('#q').fill('')
 pg2.locator('#fit').select_option('A')
 assert pg2.locator('#patt tbody tr:visible').count()>40
 pg2.screenshot(path=str(p/'PowerBI_UX_Nov13_Catalog_Preview.png'),full_page=False)
 assert not errors,errors
 print('BROWSER VERIFIED:',len(pg.locator('#denebHeat td[data-x]').all()),'triangle cells; 16 edges; interactive filters; catalog search')
 browser.close()
