"""Local Chromium smoke test. Requires Python Playwright and Chromium."""
from pathlib import Path
import base64,re
from subprocess import Popen, DEVNULL
from urllib.request import urlopen
import os, time, json
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
server=Popen(['node','scripts/serve.mjs'],cwd=ROOT,env={**os.environ,'PORT':'5187'},stdout=DEVNULL,stderr=DEVNULL)
try:
 for i in range(30):
  try: urlopen('http://127.0.0.1:5187').close();break
  except Exception:time.sleep(.15)
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':1000});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  # In this restricted container direct browser navigation is blocked. Supply the actual
  # compiled modules and static files through a test-only transport shim.
  html=(ROOT/'dist/index.html').read_text().replace('<link rel="stylesheet" href="./styles.css">','<style>'+(ROOT/'dist/styles.css').read_text()+'</style>')
  registry=(ROOT/'dist/registry.js').read_text().replace('export ','')
  app=re.sub(r'^import .*?;\n','',(ROOT/'dist/app.js').read_text(),count=1,flags=re.M)
  data={n:json.loads((ROOT/'dist/data'/n).read_text()) for n in ['registry.json','previews.json']}
  imgs={x.stem:'data:image/svg+xml;base64,'+base64.b64encode(x.read_bytes()).decode() for x in (ROOT/'dist/previews').glob('*.svg')}
  lab={x.name:x.read_text() for x in (ROOT/'dist/labs').glob('*.html')}
  shim='const __data='+json.dumps(data).replace('</','<\\/')+';const __imgs='+json.dumps(imgs)+';const __labs='+json.dumps(lab).replace('</','<\\/')+";window.fetch=async u=>({ok:true,json:async()=>__data[String(u).split('/').pop()]});"
  # Intercept relative resources at the markup boundary; original production paths remain unchanged.
  app=app.replace('./previews/${p.id}.svg','${__imgs[p.id]}').replace('src="./labs/${encodeURIComponent(a.path)}"','srcdoc="${esc(__labs[a.path])}"')
  html=html.replace('<script type="module" src="./app.js"></script>','<script>'+shim+registry+app+'</script>')
  page.set_content(html);page.locator('[data-pattern]').first.wait_for();assert page.locator('[data-pattern]').count()==119
  page.screenshot(path=str(ROOT/'docs/VisualForge_Preview.png'));print('PASS 119 pattern gallery + desktop screenshot')
  page.select_option('#family','Deneb / Vega(-Lite)');page.select_option('#comparison','Distribution / spread');page.select_option('#fit','A');assert 0<page.locator('[data-pattern]').count()<119
  page.get_by_role('button',name='Reset',exact=True).click();page.fill('#search','PBI-UX-119');assert page.locator('[data-pattern]').count()==1
  page.get_by_role('button',name='+ Compare',exact=True).click();page.fill('#search','PBI-UX-118');page.locator('[data-action=compare][data-id=PBI-UX-118]').click();page.locator('nav [data-page=compare]').click();assert page.locator('.compare th').count()==3
  with page.expect_download() as d:page.get_by_role('button',name='Export build brief').click()
  m=json.loads(Path(d.value.path()).read_text());assert {x['id'] for x in m['patterns']}=={'PBI-UX-118','PBI-UX-119'};assert m['assets'];print('PASS combined filters, comparison and downloaded agent manifest')
  page.locator('nav [data-page=library]').click();page.get_by_role('button',name='Reset',exact=True).click();page.fill('#search','PBI-UX-119');page.get_by_role('button',name='Inspect recipe').click();assert page.locator('dialog').is_visible();assert page.locator('dialog').get_by_text('Data contract',exact=True).is_visible();assert page.locator('dialog').get_by_text('PowerBI_Deneb_Dec13_ECDF.json',exact=False).count()>0;page.get_by_role('button',name='Close detail').click();print('PASS pattern detail, source asset and field contract')
  page.locator('nav [data-page=techniques]').click();page.fill('#search','Bas Dohmen');assert page.locator('.compactgrid article').count()>0;page.get_by_role('button',name='See mechanism & evidence').first.click();assert page.locator('dialog').get_by_text('Watch creator video',exact=False).count()>0;page.get_by_role('button',name='Close detail').click();print('PASS creator technique search, video link and details')
  page.locator('nav [data-page=labs]').click();page.fill('#search','Dec13');page.get_by_role('button',name='Open lab').click();frame=page.frame_locator('iframe');frame.locator('body').wait_for();assert page.locator('iframe').get_attribute('sandbox')=='allow-scripts';assert frame.locator('body').inner_text().strip();page.get_by_role('button',name='Close detail').click();print('PASS isolated December 13 lab opens (not full lab interaction suite)')
  page.locator('nav [data-page=assets]').click();assert '4 legacy asset references' in page.locator('#content').inner_text();print('PASS asset discrepancy disclosed')
  page.set_viewport_size({'width':390,'height':844});page.locator('nav [data-page=library]').click();page.get_by_role('button',name='Reset',exact=True).click();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');assert not errors,errors;page.screenshot(path=str(ROOT/'docs/VisualForge_Mobile.png'));print('PASS narrow viewport and no uncaught JS errors in exercised paths');b.close()
finally:server.terminate();server.wait(timeout=5)
