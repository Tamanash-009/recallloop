from playwright.sync_api import sync_playwright
from pathlib import Path
import json, tempfile, os
checks=0
def check(expr):
 global checks
 assert expr
 checks+=1
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/tmp/chromium'),args=['--no-sandbox'])
 c=b.new_context(viewport={'width':1440,'height':1000},accept_downloads=True)
 page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto('http://localhost:8093');page.wait_for_selector('#boot.done',state='attached')
 check(page.get_by_role('heading',name='Remember what matters.').is_visible())
 check(page.get_by_text('cards ready to practise').is_visible())
 page.get_by_role('button',name='Load example cards').click()
 check(page.locator('.hero .big').inner_text()=='4');page.screenshot(path='docs/today.png',full_page=True)
 page.get_by_role('button',name='Begin review').click();check(page.get_by_role('button',name='Reveal answer').is_visible())
 check(page.locator('.answer').count()==0)
 page.get_by_role('button',name='Reveal answer').click();check(page.locator('.answer').is_visible());page.screenshot(path='docs/review.png',full_page=True)
 page.get_by_role('button',name='Good').click();check(page.get_by_text('Review · 2 of 4').is_visible())
 page.get_by_role('button',name='End session').click();check(page.locator('.hero .big').inner_text()=='3')
 page.get_by_role('link',name='Notebook',exact=True).click();page.get_by_role('button',name='Edit').first.click()
 page.get_by_role('textbox',name='Question').fill('Updated question');page.get_by_role('textbox',name='Answer',exact=True).fill('Updated answer');page.get_by_role('button',name='Save card').click()
 check(page.get_by_role('heading',name='Updated question').is_visible())
 page.get_by_role('link',name='History',exact=True).click();page.get_by_text('Review snapshot',exact=True).click()
 check(page.locator('#view').get_by_text('Store data as objects',exact=False).is_visible());check(page.get_by_text('version 1',exact=False).is_visible());page.screenshot(path='docs/history.png',full_page=True)
 page.get_by_role('link',name='Settings').click()
 with page.expect_download() as download:page.get_by_role('button',name='Download backup').click()
 path=download.value.path();data=json.loads(Path(path).read_text());check(len(data['cards'])==4);check(data['reviews'][0]['version']==1);check(data['cards'][0]['version']==2)
 with tempfile.NamedTemporaryFile(suffix='.json',mode='w') as f:
  f.write('{"wrong":true}');f.flush();page.locator('#restore').set_input_files(f.name);page.wait_for_function("document.querySelector('#restoreMessage').classList.contains('error')");check(page.get_by_text('Not a supported RecallLoop backup.').is_visible())
 page.wait_for_function("navigator.serviceWorker.controller!==null")
 c.set_offline(True);page.reload();page.wait_for_selector('#boot.done',state='attached');check(page.get_by_role('heading',name='Your notebook, your data.').is_visible())
 page.get_by_role('link',name='Notebook',exact=True).click();page.get_by_role('button',name='New card').click()
 page.get_by_role('textbox',name='Topic').fill('Offline');page.get_by_role('textbox',name='Question').fill('<img src=x onerror="alert(1)">');page.get_by_role('textbox',name='Answer',exact=True).fill('Literal text');page.get_by_role('button',name='Save card').click()
 check(page.get_by_text('<img src=x onerror="alert(1)">',exact=True).is_visible());check(page.locator('img[src=x]').count()==0)
 page.reload();page.wait_for_selector('#boot.done',state='attached');check(page.get_by_text('<img src=x onerror="alert(1)">',exact=True).is_visible())
 c.set_offline(False)
 for width in [320,390,768]:
  page.set_viewport_size({'width':width,'height':844});page.goto('http://localhost:8093/#today');page.wait_for_selector('#boot.done',state='attached');check(page.evaluate("document.documentElement.scrollWidth<=innerWidth"))
  if width==390:page.screenshot(path='docs/mobile.png',full_page=True)
 check(not errors)
 b.close()
print(f'{checks} browser assertions passed')
