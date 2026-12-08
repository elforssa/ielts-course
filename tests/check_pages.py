"""Quick browser check for the workbook and the console.

Run from the repository root:
    pip install playwright && python -m playwright install chromium
    python tests/check_pages.py

It opens both pages in a headless browser, clicks through them and prints
PROBLEMS if anything is broken. Screenshots go to tests/shots/ (ignored by git).
"""
import json, os, re, sys, tempfile, shutil, urllib.parse
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SHOTS = ROOT / 'tests' / 'shots'
SHOTS.mkdir(parents=True, exist_ok=True)
WB = (ROOT / 'workbook' / 'index.html').as_uri()
CON = (ROOT / 'console' / 'index.html').as_uri()
problems = []


def js_errors(page, bucket, label):
    page.on('pageerror', lambda e: bucket.append(f'{label}: {e}'))


with sync_playwright() as p:
    b = p.chromium.launch()
    errs = []

    # ---------- workbook ----------
    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    js_errors(pg, errs, 'workbook')
    pg.goto(WB); pg.wait_for_timeout(300)
    for n in range(1, 9):
        pg.evaluate(f"location.hash='lesson{n}'"); pg.wait_for_timeout(100)
        if not pg.is_visible(f'#lesson{n} .ws'):
            problems.append(f'workbook: lesson {n} does not open')
        if pg.eval_on_selector_all(f'#lesson{n} .lquiz .opt, #lesson{n} .lquiz .qinput', 'e => e.length') == 0:
            problems.append(f'workbook: lesson {n} quick check missing')
    for w in range(1, 5):
        pg.evaluate(f"location.hash='week{w}'"); pg.wait_for_timeout(100)
        if pg.locator('.hw .item').count() == 0:
            problems.append(f'workbook: week {w} has no homework')
    pg.evaluate("location.hash='week1'"); pg.wait_for_timeout(100)
    pg.click('[data-check="r-roof"]')
    if 'Your score' not in pg.text_content('#r-r-roof'):
        problems.append('workbook: reading quiz did not mark')
    # mistakes tab with sample data
    tmp = Path(tempfile.mkdtemp())
    shutil.copy(ROOT / 'workbook' / 'index.html', tmp / 'index.html')
    (tmp / 'mistakes.js').write_text("window.MISTAKES = [\n  { lesson: 1, date: '9 Dec', wrong: 'I am agree with you.', code: 'Ag', right: 'I agree with you.' },\n  { lesson: 1, date: '9 Dec', wrong: 'No correction yet.', code: 'T', right: '' }\n];\n")
    pg.goto((tmp / 'index.html').as_uri() + '#mistakes'); pg.wait_for_timeout(300)
    if pg.locator('.mk').count() != 1:
        problems.append(f'workbook: mistakes tab shows {pg.locator(".mk").count()} cards, expected 1')
    pg.screenshot(path=str(SHOTS / 'workbook_mistakes.png'))
    m = b.new_page(viewport={'width': 390, 'height': 844})
    js_errors(m, errs, 'workbook mobile')
    for h in ['#week1', '#lesson1', '#mistakes']:
        m.goto(WB + h); m.wait_for_timeout(200)
        if m.evaluate('document.documentElement.scrollWidth') > 392:
            problems.append(f'workbook mobile {h}: page wider than the screen')
    m.screenshot(path=str(SHOTS / 'workbook_mobile.png'))

    # ---------- console (outside claude.ai: local saving) ----------
    c = b.new_page(viewport={'width': 1366, 'height': 900})
    js_errors(c, errs, 'console')
    c.goto(CON); c.wait_for_timeout(300)
    if c.locator('#weekgrid .wev').count() == 0:
        problems.append('console: teaching week calendar is empty')
    if not (c.text_content('.when') or '').startswith(('Next lesson', 'Happening now')):
        problems.append('console: next lesson date missing on home')
    for n in range(0, 9):
        c.evaluate(f"location.hash='s{n}'"); c.wait_for_timeout(80)
        total = c.text_content('#lclock') or ''
        want = '20:00' if n == 0 else '90:00'
        if want not in total:
            problems.append(f'console S{n}: lesson length is not {want} ({total})')
        for i in range(c.locator('#sched li').count()):
            c.evaluate(f"document.querySelector('[data-go=\"{i}\"]').click()")
            if not (c.text_content('#sdo') or '').strip():
                problems.append(f'console S{n} stage {i}: no instructions')
            link = c.get_attribute('#sshow a', 'href') if c.locator('#sshow a').count() else None
            if n > 0 and link and not link.startswith('https://ielts.english-hills.com/#lesson'):
                problems.append(f'console S{n} stage {i}: workbook link is {link}')
    c.evaluate("location.hash='s3'"); c.wait_for_timeout(150)
    c.evaluate("window.__c=null; navigator.clipboard.writeText = t => { window.__c=t; return Promise.resolve(); }")
    c.fill('#errs', "I am agree with you. Ag -> I agree with you.\nShe don't like maths. Ag")
    c.click('#copyerr'); c.wait_for_timeout(100)
    chat = c.evaluate('window.__c') or ''
    if 'I agree with you.' in chat.split('\n', 1)[1]:
        problems.append('console: correction leaked into the Zoom chat text')
    c.click('#copywb'); c.wait_for_timeout(100)
    wb = c.evaluate('window.__c') or ''
    if "lesson: 3" not in wb or "right: 'I agree with you.'" not in wb or "wrong: 'She don\\'t like maths.'" not in wb:
        problems.append('console: workbook export looks wrong:\n' + wb)
    c.fill('#l-notes', 'test note'); c.click('#l-save'); c.wait_for_timeout(150)
    saved = c.evaluate("JSON.parse(localStorage.getItem('ielts-console-log') || '{}')")
    if 's3' not in saved:
        problems.append('console: lesson did not save locally')
    c.evaluate("localStorage.clear()")
    c.evaluate("location.hash='home'"); c.wait_for_timeout(150)
    c.screenshot(path=str(SHOTS / 'console_home.png'), full_page=False)
    b.close()

problems += errs
if problems:
    print('PROBLEMS:')
    for x in problems:
        print(' -', x)
    sys.exit(1)
print('All checks passed.')
