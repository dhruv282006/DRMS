"""Capture the actual local UI, using simulated providers and the checked-in model."""
import json
import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/'.report-tools'))
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser=p.chromium.launch(channel='msedge',headless=True,args=['--disable-gpu'])
    page=browser.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1.5)
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto('http://127.0.0.1:5173/',wait_until='networkidle')
    page.get_by_role('button').filter(has_text='ASSAM').first.wait_for()
    page.screenshot(path=str(HERE/'assets'/'ui_01_state_selection.png'))
    page.get_by_role('button').filter(has_text='ASSAM').first.click()
    page.wait_for_timeout(3000)
    page.screenshot(path=str(HERE/'assets'/'ui_02_dashboard.png'))
    screenshots=['ui_01_state_selection.png','ui_02_dashboard.png']
    for n,slug in enumerate(['weather','analytics','resources','routing','alerts','reports'],3):
        page.get_by_role('button',name={'weather':'Weather','analytics':'Analytics','resources':'Resources','routing':'Routing','alerts':'Alerts','reports':'Reports'}[slug],exact=False).first.click()
        page.wait_for_timeout(1800)
        if slug=='routing':
            button=page.get_by_role('button').filter(has_text='Compute')
            if button.count():
                button.first.click();page.wait_for_timeout(1200)
        path=HERE/'assets'/f'ui_{n:02d}_{slug}.png'
        page.screenshot(path=str(path))
        screenshots.append(path.name)
    (HERE/'sources'/'ui_capture.json').write_text(json.dumps({'date':'2026-11-19','mode':'Actual local UI; API credentials disabled in preview process','screenshots':screenshots,'page_errors':errors},indent=2),encoding='utf-8')
    browser.close()
    print('UI screenshots saved; browser errors:',errors)
