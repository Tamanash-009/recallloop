from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/tmp/chromium'),headless=True,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1440,'height':1000});page.goto('http://localhost:8093');page.wait_for_selector('#boot.done',state='attached')
 page.get_by_role('button',name='Load example cards').click();page.locator('#toast').wait_for(state='hidden')
 page.screenshot(path='docs/today.png',full_page=True);page.get_by_role('button',name='Begin review').click();page.get_by_role('button',name='Reveal answer').click();page.screenshot(path='docs/review.png',full_page=True);page.get_by_role('button',name='Good').click();page.get_by_role('button',name='End session').click();page.get_by_role('link',name='History',exact=True).click();page.get_by_text('Review snapshot',exact=True).click();page.screenshot(path='docs/history.png',full_page=True)
 page.set_viewport_size({'width':390,'height':844});page.goto('http://localhost:8093/#today');page.wait_for_selector('#boot.done',state='attached');page.screenshot(path='docs/mobile.png',full_page=True);b.close()
