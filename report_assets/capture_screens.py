# -*- coding: utf-8 -*-
"""Capture SmartCare page screenshots for the coop report."""
from pathlib import Path
import time
from playwright.sync_api import sync_playwright

OUT = Path(__file__).resolve().parent / 'figures'
OUT.mkdir(parents=True, exist_ok=True)
BASE = 'http://127.0.0.1:8765'
DEMO_PHONE = '0501234567'
DEMO_PASS = 'demo1234'


def shot(page, name, full=True):
    path = OUT / name
    page.screenshot(path=str(path), full_page=full)
    print('shot', path)


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={'width': 1440, 'height': 900}, locale='ar-SA')
        page = context.new_page()

        # Home
        page.goto(BASE + '/', wait_until='networkidle', timeout=60000)
        time.sleep(1.2)
        shot(page, 'fig09_home.png')

        # Login
        page.goto(BASE + '/login', wait_until='networkidle', timeout=60000)
        time.sleep(0.8)
        shot(page, 'fig10_login.png')

        # Login as demo (login button id is btnLogin; register button is hidden)
        page.fill('#phone', DEMO_PHONE)
        page.fill('#password', DEMO_PASS)
        page.locator('#btnLogin').click()
        page.wait_for_load_state('networkidle')
        time.sleep(1.2)

        # Status
        page.goto(BASE + '/status', wait_until='networkidle', timeout=60000)
        time.sleep(1.2)
        shot(page, 'fig11_status.png')

        # Map
        page.goto(BASE + '/map', wait_until='networkidle', timeout=60000)
        time.sleep(2.0)
        shot(page, 'fig12_map.png')

        # Help
        page.goto(BASE + '/help', wait_until='networkidle', timeout=60000)
        time.sleep(0.8)
        shot(page, 'fig13_help.png')

        # Radar / twin / admin — may 403 if not admin; still capture
        for path, name in [
            ('/radar', 'fig14_radar.png'),
            ('/twin', 'fig15_twin.png'),
            ('/admin', 'fig16_admin.png'),
        ]:
            page.goto(BASE + path, wait_until='networkidle', timeout=60000)
            time.sleep(1.5)
            shot(page, name)

        # English home for bilingual evidence
        page.goto(BASE + '/lang/en', wait_until='networkidle', timeout=60000)
        time.sleep(0.5)
        page.goto(BASE + '/', wait_until='networkidle', timeout=60000)
        time.sleep(1.0)
        shot(page, 'fig09b_home_en.png')

        browser.close()
    print('screenshots done')


if __name__ == '__main__':
    main()
