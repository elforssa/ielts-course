"""Quick browser check for the workbook and the console.

Run from the repository root:
    pip install playwright && python -m playwright install chromium
    python tests/check_pages.py

It opens both pages in a headless browser, clicks through them and prints
PROBLEMS if anything is broken. Screenshots go to tests/shots/ (ignored by git).
"""
import datetime, json, os, re, sys, tempfile, shutil, urllib.parse
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SHOTS = ROOT / 'tests' / 'shots'
SHOTS.mkdir(parents=True, exist_ok=True)
WB = (ROOT / 'workbook' / 'index.html').as_uri()
CON = (ROOT / 'console' / 'index.html').as_uri()
problems = []



def step_sync_problems():
    """Console and workbook must agree on her steps (Lesson 2, 13 Dec 2026: the numbers differed and the lesson went wrong)."""
    import html as H
    out = []
    wb = (ROOT / 'workbook' / 'index.html').read_text(encoding='utf-8')
    co = (ROOT / 'console' / 'index.html').read_text(encoding='utf-8')
    def blocks(src):
        st = [(int(m.group(1)), m.start()) for m in re.finditer(r"^\{ n:(\d+), week", src, re.M)]
        return {n: src[a:(st[k + 1][1] if k + 1 < len(st) else a + 40000)] for k, (n, a) in enumerate(st)}
    wsteps = {}
    for n, blk in blocks(wb).items():
        hs = re.findall(r'<h4>(.*?)</h4>', blk)
        wsteps[n] = [re.sub('<[^>]+>', '', H.unescape(re.sub(r'<span class="where[^"]*">.*?</span>', '', h))).strip().replace("'", '’') for h in hs]
    m = re.search(r"const WBSTEPS = \{\n(.*?)\n\};", co, re.S)
    if not m:
        return ['console: WBSTEPS (her workbook steps) is missing']
    csteps = {int(k): re.findall(r"'([^']*)'", v) for k, v in re.findall(r"^\s*(\d+): \[(.*)\],?$", m.group(1), re.M)}
    if csteps != wsteps:
        bad = sorted(n for n in set(csteps) | set(wsteps) if csteps.get(n) != wsteps.get(n))
        out.append(f'console: WBSTEPS differs from the workbook steps for Lesson(s) {bad} (change both)')
    for n, blk in blocks(co).items():
        if n == 0 or n not in wsteps:
            continue
        stages = blk[blk.find('stages:['):blk.find('notes:[')]
        seen, last = set(), 0
        for tok in re.finditer(r"show:'([^']*)'|CHECK\(", stages):
            items = ['What I learned today'] if tok.group(0).startswith('CHECK') else tok.group(1).split(' · ')
            idx = []
            for t in items:
                if t not in wsteps[n]:
                    out.append(f'console S{n}: show “{t}” is not a step in her workbook'); continue
                idx.append(wsteps[n].index(t) + 1)
            if idx and idx[0] < last:
                out.append(f'console S{n}: “{items[0]}” comes before an earlier stage’s step in her workbook (order differs)')
            if idx:
                last = max(last, idx[0]); seen.update(idx)
        for k, t in enumerate(wsteps[n], 1):
            if k not in seen and '(homework)' not in t:
                out.append(f'console S{n}: her workbook step {k} “{t}” has no console stage')
    return out

def js_errors(page, bucket, label):
    page.on('pageerror', lambda e: bucket.append(f'{label}: {e}'))


with sync_playwright() as p:
    b = p.chromium.launch()
    errs = []

    # ---------- workbook ----------
    # Release dates: lessons appear on their lesson day. Fake "now" with the browser clock.
    def at(page, iso):
        page.clock.install(time=datetime.datetime.fromisoformat(iso + '+00:00'))

    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    js_errors(pg, errs, 'workbook')
    at(pg, '2026-12-08T12:00')
    pg.goto(WB); pg.wait_for_timeout(300)
    if 'Welcome' not in pg.text_content('#main') or pg.locator('#nav .nrow').count():
        problems.append('workbook: before 9 Dec it should show only the welcome, no lessons')
    pg.goto(WB + '#lesson3'); pg.wait_for_timeout(200)
    if 'Lesson 3' in pg.text_content('#app'):
        problems.append('workbook: a future lesson opened from a direct link')
    pg.close()

    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    js_errors(pg, errs, 'workbook')
    at(pg, '2026-12-17T10:00')  # day after Lesson 3
    pg.goto(WB); pg.wait_for_timeout(300)
    if 'Lesson 3' not in pg.text_content('.hello h2') or 'Lesson 3' not in pg.text_content('#nav .ntitle'):
        problems.append('workbook 17 Dec: Today is not Lesson 3')
    if 'Lesson 4' in pg.text_content('#app') or 'Week 3' in pg.text_content('body'):
        problems.append('workbook 17 Dec: a future lesson or week is visible')
    if pg.locator('#nav [data-step]').count() < 3 or pg.locator('#nav [data-row]').count() == 0:
        problems.append('workbook 17 Dec: the list should show the lesson steps and this week’s homework')
    if pg.locator('#main .quiz, #main .ws').count():
        problems.append('workbook 17 Dec: Today should show no lesson or homework content, only the start card')
    pg.goto(WB + '#earlier'); pg.wait_for_timeout(200)
    if pg.locator('.plist a[href="#lesson1"]').count() != 1 or pg.locator('.plist a[href="#lesson2"]').count() != 1:
        problems.append('workbook: Earlier lessons should list Lessons 1–2')
    # 17 Dec 2026: only the latest lesson's homework shows (2 tasks); earlier lessons' homework is gone
    rows = pg.evaluate("[...document.querySelectorAll('#nav [data-row]')].map(a => a.dataset.row)")
    pg.goto(WB); pg.wait_for_timeout(200)
    rows = pg.evaluate("[...document.querySelectorAll('#nav [data-row]')].map(a => a.dataset.row)")
    if sorted(rows) != ['w2-series', 'w2-steal']:
        problems.append(f'workbook 17 Dec: homework should be only the 2 Lesson 3 tasks, not {rows}')
    pg.goto(WB + '#lesson3/catch-the-teacher'); pg.wait_for_timeout(200)
    if pg.locator('#main h2#l3-catch-the-teacher').count() != 1 or pg.locator('#nav .nrow.on').count() != 1:
        problems.append('workbook: #lesson3/catch-the-teacher did not open that step')
    # one step at a time; Next marks the step done and opens the next
    pg.click('#main [data-next]'); pg.wait_for_timeout(200)
    if 'Step 8 of' not in pg.text_content('#main .kick') or pg.locator('#nav .nrow.done').count() != 1:
        problems.append('workbook: Next did not mark the step done and open the next step')
    pg.goto(WB + '#task/w4-vtech'); pg.wait_for_timeout(200)
    if pg.evaluate('location.hash') != '#today':
        problems.append('workbook: a homework task from a future week opened')
    pg.close()

    # 18 Dec 2026: homework changes when a lesson has ended, not at midnight on its day
    for when, want, label in [('2026-12-20T07:00', ['w2-series', 'w2-steal'], 'Sunday before Lesson 4'),
                              ('2026-12-20T11:00', ['w2-listen', 'w2-qc4'], 'Sunday after Lesson 4'),
                              ('2026-12-23T08:00', ['w2-listen', 'w2-qc4'], 'Wednesday before Lesson 5 (a new week)'),
                              ('2026-12-27T11:00', [], 'Sunday after Lesson 6 (holiday: no homework)'),
                              ('2026-12-30T10:05', [], 'Wednesday after Lesson 7, taught at 8:30 (holiday)'),
                              ('2027-01-03T11:00', ['w4-card4', 'w4-qc8'], 'Sunday after Lesson 8')]:
        pg = b.new_page(viewport={'width': 390, 'height': 800})
        js_errors(pg, errs, 'workbook homework timing')
        at(pg, when)
        pg.goto(WB); pg.wait_for_timeout(300)
        rows = pg.evaluate("[...document.querySelectorAll('#nav [data-row]')].map(a => a.dataset.row)")
        if sorted(rows) != want:
            problems.append(f'workbook {label}: homework should be {want}, not {rows}')
        if rows:
            pg.goto(WB + '#task/' + rows[0]); pg.wait_for_timeout(200)
            if 'Homework 1 of 2' not in (pg.text_content('#main .kick') or ''):
                problems.append(f'workbook {label}: the homework page does not open as 1 of 2')
        pg.close()

    # Her view on a date (?date=): today is really 8 Dec, the link shows 17 Dec
    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    js_errors(pg, errs, 'workbook date view')
    at(pg, '2026-12-08T12:00')
    pg.goto(WB + '?date=2026-12-17'); pg.wait_for_timeout(300)
    if 'Lesson 3' not in pg.text_content('.hello h2') or 'Lesson 4' in pg.text_content('#app'):
        problems.append('workbook ?date=2026-12-17: Today is not Lesson 3, or a later lesson shows')
    if 'Thursday 17 December 2026' not in (pg.text_content('.preview') or ''):
        problems.append('workbook ?date: the teacher note does not name the date')
    pg.goto(WB + '?date=2026-12-09T08:00'); pg.wait_for_timeout(300)
    if 'Lesson 1' not in pg.text_content('.hello h2'):
        problems.append('workbook ?date=2026-12-09: Today is not Lesson 1')
    pg.close()

    # Teacher preview: every lesson and its quick check
    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    js_errors(pg, errs, 'workbook preview')
    at(pg, '2026-12-08T12:00')
    pg.goto(WB + '?preview#earlier'); pg.wait_for_timeout(300)
    for n in range(1, 9):
        pg.evaluate(f"location.hash='lesson{n}'"); pg.wait_for_timeout(100)
        if pg.locator(f'#nav [data-step^="{n}:"]').count() < 3:
            problems.append(f'workbook: lesson {n} does not open in preview, or has fewer than 3 steps')
        pg.click('#nav [data-step] >> nth=0'); pg.wait_for_timeout(100)
        if pg.locator('#main [data-canpick]').count() < 2:
            problems.append(f'workbook: lesson {n} goal step has no “I can” lines to pick from')
        pg.click('#nav [data-step]:last-of-type >> nth=-1'); pg.wait_for_timeout(100)
        if pg.locator('#main .rate li').count() < 2 or pg.locator('#main [data-cantxt$=":learned"]').count() != 1:
            problems.append(f'workbook: lesson {n} does not end with “What I learned today” (ratings and her sentence)')
        if not re.search(rf"id: 'w\d-qc{n}', after: {n}, (?:off: true, )?type: 'quiz', quiz: 'q-l{n}'", (ROOT / 'workbook' / 'index.html').read_text()):
            problems.append(f'workbook: lesson {n} Quick check is not in the homework')
    for w in range(1, 5):
        pg.evaluate(f"location.hash='week{w}'"); pg.wait_for_timeout(100)
        if pg.locator('#main [data-item]').count() != 1 or pg.locator('#nav [data-row]').count() == 0:
            problems.append(f'workbook: week {w} has no homework')
    for it in re.findall(r"\{ id: '([\w-]+)', after:", (ROOT / 'workbook' / 'index.html').read_text()):
        pg.evaluate(f"location.hash='task/{it}'"); pg.wait_for_timeout(60)
        if pg.locator(f'[data-item="{it}"]').count() != 1:
            problems.append(f'workbook: homework task {it} has no page')
    # console section links open the best-matching step
    pg.evaluate("location.hash='lesson4/listen-once-the-form'"); pg.wait_for_timeout(150)
    if pg.locator('#l4-listen-once-greenfield-college').count() != 1:
        problems.append('workbook: console section link did not open the right step')
    pg.close()

    # Quizzes: an empty check marks nothing; marking keeps the best score; answers survive a reload
    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    js_errors(pg, errs, 'workbook quiz')
    at(pg, '2026-12-14T10:00')
    pg.goto(WB + '#homework'); pg.wait_for_timeout(300)
    if pg.locator('#nav [data-row="w1-read"], #nav [data-row="w1-before"], #nav [data-row="w1-qc1"], #nav [data-row="w1-video"], #nav [data-row="w1-typing"]').count() or not pg.locator('#nav [data-row="w1-karim"]').count():
        problems.append('workbook: homework he switched off (off: true) shows, or the Mr Karim video is missing')
    # The homework video: it plays in the card, the script shows only after one full watch, her typed answers save
    pg.goto(WB + '#task/w1-karim'); pg.wait_for_timeout(300)
    if pg.locator('.task video[data-video="h1-karim"]').count() != 1 or pg.get_attribute('.task video', 'autoplay') is not None:
        problems.append('workbook: the Mr Karim video player is missing (or autoplays)')
    if pg.locator('.vscript').count():
        problems.append('workbook: the video script shows before she has watched to the end')
    pg.evaluate("document.querySelector('video[data-video]').dispatchEvent(new Event('ended'))"); pg.wait_for_timeout(200)
    if pg.locator('.vscript').count() != 1:
        problems.append('workbook: the video script did not appear after the video ended')
    pg.fill('[data-words="w1-karim-d"]', 'My favourite teacher is kind.')
    pg.reload(); pg.wait_for_timeout(300)
    if pg.input_value('[data-words="w1-karim-d"]') != 'My favourite teacher is kind.' or pg.locator('.vscript').count() != 1:
        problems.append('workbook: her video answers or the script were lost on reload')
    pg.goto(WB + '?preview#homework'); pg.wait_for_timeout(300)
    pg.click('#nav [data-row="w1-read"]'); pg.wait_for_timeout(200)
    pg.click('[data-check="r-roof"]')
    if 'Your score' in pg.text_content('#r-r-roof') or pg.evaluate("JSON.parse(localStorage.getItem('ielts-workbook-v1')||'{}').quiz?.['r-roof']"):
        problems.append('workbook: an empty quiz was marked or saved')
    pg.click('[data-quiz="r-roof"][data-q="0"][data-o="1"]')
    pg.fill('input[data-quiz="r-roof"][data-q="5"]', 'rainwater')
    pg.reload(); pg.wait_for_timeout(300)
    if pg.input_value('input[data-quiz="r-roof"][data-q="5"]') != 'rainwater' or pg.get_attribute('[data-quiz="r-roof"][data-q="0"][data-o="1"]', 'aria-pressed') != 'true':
        problems.append('workbook: quiz answers were lost on reload')
    pg.click('[data-check="r-roof"]')
    if 'questions left' not in pg.text_content('#g-r-roof'):
        problems.append('workbook: no “questions left” message')
    pg.click('[data-check="r-roof"]')
    if 'Your score: 2/10' not in pg.text_content('#r-r-roof'):
        problems.append('workbook: reading quiz did not mark: ' + pg.text_content('#r-r-roof'))
    if pg.locator('.opt.ok').count() != 1:
        problems.append('workbook: her right answer is not marked green')
    pg.click('[data-reset="r-roof"]'); pg.click('[data-quiz="r-roof"][data-q="0"][data-o="0"]'); pg.click('[data-check="r-roof"]'); pg.click('[data-check="r-roof"]')
    if pg.evaluate("JSON.parse(localStorage.getItem('ielts-workbook-v1')).quiz['r-roof'].s") != 2:
        problems.append('workbook: best score was not kept')
    pg.evaluate("location.hash='homework'"); pg.wait_for_timeout(150)
    wa = urllib.parse.unquote(pg.get_attribute('[data-wa="1"]', 'href'))
    if 'Done:' not in wa or 'Still to do:' not in wa or wa.index('Done:') > wa.index('Still to do:'):
        problems.append('workbook: WhatsApp summary should list done first, then still to do')
    pg.evaluate("location.hash='task/w1-typing'"); pg.wait_for_timeout(150)
    pg.check('[data-tick="w1-typing"]')
    if pg.locator('#nav .nrow.done[data-row="w1-typing"]').count() != 1:
        problems.append('workbook: a ticked task is not shown as done in the checklist')
    pg.goto(WB + '?preview#task/w2-journal'); pg.wait_for_timeout(300)
    if pg.get_attribute('.item [href*="docs.google.com"]', 'target') != '_blank' or pg.get_attribute('#journal', 'target') != '_blank':
        problems.append('workbook: Writing journal does not open in a new tab')
    pg.goto(WB + '?preview#homework'); pg.wait_for_timeout(300)
    # timer survives a change of tab
    pg.evaluate("location.hash='task/w1-read'"); pg.wait_for_timeout(150)
    pg.click('[data-timer="w1-read"]'); pg.evaluate("location.hash='mistakes'"); pg.wait_for_timeout(1200)
    if pg.is_hidden('#tbar'):
        problems.append('workbook: running timer is not shown after changing tab')
    pg.close()

    # mistakes tab with sample data
    tmp = Path(tempfile.mkdtemp())
    shutil.copy(ROOT / 'workbook' / 'index.html', tmp / 'index.html')
    (tmp / 'mistakes.js').write_text("window.MISTAKES = [\n  { lesson: 1, date: '9 Dec', wrong: 'I am agree with you.', code: 'Ag', right: 'I agree with you.' },\n  { lesson: 1, date: '9 Dec', wrong: 'No correction yet.', code: 'T', right: '' }\n];\n")
    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    js_errors(pg, errs, 'workbook mistakes')
    pg.goto((tmp / 'index.html').as_uri() + '#codes'); pg.wait_for_timeout(300)
    if pg.locator('.mk').count() != 1:
        problems.append(f'workbook: mistakes tab shows {pg.locator(".mk").count()} cards, expected 1')
    if not pg.evaluate("document.getElementById('codes').open"):
        problems.append('workbook: #codes did not open the correction codes')
    pg.screenshot(path=str(SHOTS / 'workbook_mistakes.png'))
    m = b.new_page(viewport={'width': 390, 'height': 844})
    js_errors(m, errs, 'workbook mobile')
    at(m, '2027-01-04T10:00')
    for h in ['#today', '#lesson8', '#lesson1/exam-words', '#earlier', '#mistakes', '#homework', '#task/w4-card4']:
        m.goto(WB + h); m.wait_for_timeout(200)
        if m.evaluate('document.documentElement.scrollWidth') > 392:
            problems.append(f'workbook mobile {h}: page wider than the screen')
        if m.evaluate('[...document.querySelectorAll("#tabs a")].some(t => t.getBoundingClientRect().right > 390)'):
            problems.append(f'workbook mobile {h}: a header link is cut off')
        if h in ('#today', '#homework') and (m.is_visible('#main') or not m.is_visible('#nav')):
            problems.append(f'workbook mobile {h}: the phone home should be the list only')
        if h.startswith('#task') and (m.is_visible('#nav') or not m.is_visible('.pback')):
            problems.append(f'workbook mobile {h}: a task should be full screen with a back link')
    m.goto(WB + '#today'); m.wait_for_timeout(200)
    if m.evaluate('document.documentElement.scrollHeight') > 844 * 3:
        problems.append('workbook mobile: Today is longer than 3 phone screens')
    d = b.new_page(viewport={'width': 1440, 'height': 900})
    js_errors(d, errs, 'workbook computer')
    at(d, '2026-12-14T10:00')
    d.goto(WB + '?preview#task/w1-read'); d.wait_for_timeout(200)
    if not (d.is_visible('#nav') and d.is_visible('#main')) or d.evaluate("document.querySelector('.splitbody').children[0].getBoundingClientRect().top !== document.querySelector('.splitbody').children[1].getBoundingClientRect().top"):
        problems.append('workbook computer: list and task should sit side by side, with the text beside the questions')
    d.screenshot(path=str(SHOTS / 'workbook_computer.png'))
    d.close()
    m.screenshot(path=str(SHOTS / 'workbook_mobile.png'))

    # ---------- workbook: audit additions (listen again, routine, own mistakes, writing, preview list) ----------
    pg = b.new_page(viewport={'width': 390, 'height': 844})
    js_errors(pg, errs, 'workbook audit')
    at(pg, '2026-12-12T12:00')  # after Lesson 1, before Lesson 2
    pg.goto(WB); pg.wait_for_timeout(300)
    if 'My mistakes (8)' in pg.text_content('#tabs'):
        problems.append('workbook: Lesson 1 mistakes (after: 2) show before the Lesson 2 clinic')
    if pg.locator('#nav .routine [data-daily]').count() != 4:
        problems.append('workbook: the 45-minute routine card is missing on the phone list')
    pg.goto(WB + '#listen/a1'); pg.wait_for_timeout(200)
    if pg.locator('#player').count() != 1 or pg.locator('#scriptbox .sline').count():
        problems.append('workbook: Listen again for Lesson 1 should open, with the script hidden until she has listened')
    pg.goto(WB + '#listen/a3'); pg.wait_for_timeout(200)
    if pg.evaluate('location.hash') != '#listen':
        problems.append('workbook: a recording from a future lesson opened')
    pg.goto(WB + '#mistakes'); pg.wait_for_timeout(200)
    pg.fill('#ownform [name=wrong]', 'I am agree.'); pg.fill('#ownform [name=right]', 'I agree.'); pg.click('#ownform button[type=submit]'); pg.wait_for_timeout(200)
    if 'I am agree.' not in pg.text_content('#own') or not pg.evaluate("JSON.parse(localStorage.getItem('ielts-workbook-v1')).own.length === 1"):
        problems.append('workbook: adding her own mistake did not save it')
    pg.goto(WB + '#writing'); pg.wait_for_timeout(200)
    if pg.locator('.crit > li').count() != 4:
        problems.append('workbook: How your writing is marked should list the four criteria')
    if pg.evaluate('document.documentElement.scrollWidth') > 390:
        problems.append('workbook: the writing page is wider than a 390 px phone')
    pg.close()
    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    js_errors(pg, errs, 'workbook audit')
    at(pg, '2026-12-14T12:00')
    pg.goto(WB); pg.wait_for_timeout(300)
    if 'My mistakes (8)' not in pg.text_content('#tabs'):
        problems.append('workbook: Lesson 1 mistakes should show after Lesson 2')
    pg.goto(WB + '?preview#earlier'); pg.wait_for_timeout(300)
    if pg.locator('.plist a[href^="#lesson"]').count() != 8 or 'Opens Wed 16 Dec' not in pg.text_content('#main'):
        problems.append('workbook preview: Earlier should list all 8 lessons, marking the ones not open yet')
    pg.close()

    # ---------- workbook: saved online with her private link (Supabase faked) ----------
    import json as _j
    pushed = []
    def wfake(route):
        body = _j.loads(route.request.post_data or '{}')
        if not route.request.url.endswith('/rpc/ielts_student_sync') or body.get('p_key') != '0123456789abcdef0123456789abcdef':
            return route.fulfill(status=403, content_type='application/json', body='{"message":"not allowed"}')
        if body.get('p_data') is not None: pushed.append(body['p_data'])
        return route.fulfill(status=200, content_type='application/json', body=_j.dumps({
            'progress': {'quiz': {'v-karim': {'s': 4, 't': 5}}, '_t': 1}, 'at': None,
            'mistakes': [[{'lesson': 2, 'date': '13 Dec', 'wrong': 'He have a car.', 'code': 'Ag', 'right': 'He has a car.'}]],
            'feedback': [{'id': 'f1', 'task': 'Task 2 essay, Week 1', 'date': 'Mon 14 Dec', 'focus': 'Check every verb.', 'rewrite': ['I am agree.']}]}))
    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    js_errors(pg, errs, 'workbook online')
    pg.route('https://qfdektgfjivrqsouteuh.supabase.co/**', wfake)
    at(pg, '2026-12-14T12:00')
    pg.goto(WB + '?k=0123456789abcdef0123456789abcdef#today'); pg.wait_for_timeout(600)
    if 'k=' in pg.evaluate('location.href') or pg.evaluate("localStorage.getItem('ielts-workbook-key')") != '0123456789abcdef0123456789abcdef':
        problems.append('workbook online: the key should be kept in the browser and removed from the address')
    if 'My mistakes (9)' not in pg.text_content('#tabs') or 'saved on this device and online' not in pg.text_content('#savenote'):
        problems.append('workbook online: published mistakes or the online note are missing: ' + pg.text_content('#tabs'))
    pg.goto(WB + '#task/w1-karim'); pg.wait_for_timeout(600)
    if pg.locator('#nav .nrow.done[data-row="w1-karim"]').count() != 1:
        problems.append('workbook online: progress from the database did not show')
    pg.goto(WB + '#writing'); pg.wait_for_timeout(600)
    if pg.locator('.fb [data-rewrite]').count() != 1:
        problems.append('workbook online: writing feedback did not show')
    pg.fill('.fb [data-rewrite]', 'I agree.'); pg.wait_for_timeout(3500)
    if not pushed or (pushed[-1].get('rewrites') or {}).get('f1-0') != 'I agree.':
        problems.append('workbook online: her work was not saved to the database')
    pg.close()
    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    pg.route('https://qfdektgfjivrqsouteuh.supabase.co/**', wfake)
    at(pg, '2026-12-14T12:00')
    n0 = len(pushed)
    pg.goto(WB + '?k=ffffffffffffffffffffffffffffffff'); pg.wait_for_timeout(600)
    if 'no longer works' not in pg.text_content('#savenote'):
        problems.append('workbook online: a wrong key should say the link no longer works')
    pg.close()

    # ---------- console (outside claude.ai: signed in, saving to the database) ----------
    # ---------- console: Supabase is faked in the browser ----------
    import json as _json
    DBS = {'s1': {'date': '2026-12-09', 'notes': 'from the database', 'saved': '2026-12-09T15:00'}}
    PUBS = {}  # other collections (mistakes, feedback): 'coll/id' -> data
    calls = []
    def fake(route):
        u = route.request.url
        body = route.request.post_data or '{}'
        calls.append(u.split('.co', 1)[-1])
        if 'grant_type=password' in u:
            ok = _json.loads(body).get('password') == 'right'
            return route.fulfill(status=200 if ok else 400, content_type='application/json',
                                 body=_json.dumps({'access_token': 'A', 'refresh_token': 'R', 'expires_in': 3600, 'user': {'email': 'teacher@example.com'}} if ok else {'error': 'invalid_grant'}))
        if 'grant_type=refresh_token' in u:
            return route.fulfill(status=200, content_type='application/json', body=_json.dumps({'access_token': 'A2', 'refresh_token': 'R2', 'expires_in': 3600}))
        if u.endswith('/rpc/ielts_whoami'):
            return route.fulfill(status=200, content_type='application/json', body='true')
        if u.endswith('/rpc/ielts_list'):
            coll = _json.loads(body).get('p_coll', 'log')
            out = DBS if coll == 'log' else {k.split('/', 1)[1]: v for k, v in PUBS.items() if k.startswith(coll + '/')}
            return route.fulfill(status=200, content_type='application/json', body=_json.dumps(out))
        if u.endswith('/rpc/ielts_put'):
            a = _json.loads(body)
            if a['p_coll'] == 'log': DBS[a['p_id']] = a['p_data']
            else: PUBS[a['p_coll'] + '/' + a['p_id']] = a['p_data']
            return route.fulfill(status=204, body='')
        if u.endswith('/rpc/ielts_student_list'):
            return route.fulfill(status=200, content_type='application/json', body=_json.dumps({'Student 1': {'at': '2026-12-15T18:20:00Z', 'progress': {'quiz': {'q-l2': {'s': 4, 't': 5}}, 'ticks': {'w1-log': True}, 'own': [{'wrong': 'I am agree.', 'right': 'I agree.'}]}}}))
        if u.endswith('/rpc/ielts_student_link'):
            return route.fulfill(status=200, content_type='application/json', body='"0123456789abcdef0123456789abcdef"')
        return route.fulfill(status=404, body='')
    SESSION = "if (!sessionStorage.getItem('t')) { sessionStorage.setItem('t', '1'); localStorage.setItem('ielts-console-sb', JSON.stringify({access_token: 'A', refresh_token: 'R', expires_at: 4102444800, email: 'teacher@example.com'})); }"

    c = b.new_page(viewport={'width': 1366, 'height': 768})
    js_errors(c, errs, 'console')
    c.route('https://qfdektgfjivrqsouteuh.supabase.co/**', fake)
    c.add_init_script(SESSION)
    c.clock.install(time=datetime.datetime.fromisoformat('2026-12-08T11:00+00:00'))
    c.goto(CON); c.wait_for_timeout(300)
    when = c.text_content('.when') or ''
    if not when.startswith('Next lesson: Wednesday 9 December') or 'Lesson 1:' not in c.text_content('#main h1'):
        problems.append(f'console: home should show Lesson 1 on 9 December ({when})')
    if c.get_attribute('#asof-go', 'href') != 'https://ielts.english-hills.com/?date=2026-12-09T15:00':
        problems.append(f"console: 'Her view on' link is {c.get_attribute('#asof-go', 'href')}")
    c.fill('#asof-d', '2026-12-20')
    if not (c.get_attribute('#asof-go', 'href') or '').endswith('?date=2026-12-20T15:00'):
        problems.append('console: changing the date does not update the Her view link')
    c.evaluate("location.hash='week'"); c.wait_for_timeout(150)
    if c.locator('#weekgrid .wev').count() == 0:
        problems.append('console: teaching week calendar is empty')
    if c.evaluate("document.querySelector('#chips').scrollWidth > document.querySelector('#chips').clientWidth + 2"):
        problems.append('console: the top bar does not fit at 1366 px')
    for msg in c.evaluate('window.CONSOLE_PROBLEMS || []'):
        problems.append('console answers: ' + msg)
    seen_ans, seen_her = {}, {}
    for n in range(0, 9):
        c.evaluate(f"location.hash='s{n}'"); c.wait_for_timeout(80)
        total = c.text_content('#lclock') or ''
        want = '20:00' if n == 0 else '90:00'
        if want not in total:
            problems.append(f'console S{n}: lesson length is not {want} ({total})')
        if n > 0:
            c.evaluate("document.querySelector('[data-open=\"planbox\"]').click()"); c.wait_for_timeout(50)
            if not c.is_visible('#planbox') or c.locator('#planbox .pst').count() != c.locator('#sched li').count() or 'Main aim' not in (c.text_content('#planbox') or '') or 'Watch out for' not in (c.text_content('#planbox') or '') or c.locator('#planbox .pproc li').count() < c.locator('#sched li').count():
                problems.append(f'console S{n}: the lesson plan is missing, or has not one row per stage with its procedure')
            c.evaluate("document.querySelector('[data-go=\"0\"]').click()")
        for i in range(c.locator('#sched li').count()):
            c.evaluate(f"document.querySelector('[data-go=\"{i}\"]').click()")
            if not (c.text_content('#sdo') or '').strip():
                problems.append(f'console S{n} stage {i}: no instructions')
            # teaching guide: rows run from 0 to the stage's minutes with no gaps; Lesson 1 has one on every stage
            # a step sheet (Lesson 3 on) carries the guide and the answers on the step itself
            has_sheet = c.evaluate("!!document.querySelector('#ssheet:not([hidden]) .sl')")
            rows = c.eval_on_selector_all('#sguide .gt > li', 'e => e.map(x => [+x.dataset.a, +x.dataset.b])')
            mins = int(re.search(r'(\d+) minutes', c.text_content('#sn') or '').group(1))
            if rows:
                at = 0
                for r in rows:
                    if r[0] != at or r[1] <= r[0]:
                        problems.append(f'console S{n} stage {i}: guide row {r} does not follow minute {at}'); break
                    at = r[1]
                if at != mins:
                    problems.append(f'console S{n} stage {i}: guide ends at {at} but the step is {mins} minutes')
            elif n > 0 and not has_sheet:
                problems.append(f'console S{n} stage {i}: no teaching guide')
            # answers: each step's box and each guide row's “Her answer” must hold something
            if c.evaluate("[...document.querySelectorAll('#sans .in, #sguide .gher > div')].some(e => !e.textContent.trim())"):
                problems.append(f'console S{n} stage {i}: an answers box is empty')
            seen_ans[n] = seen_ans.get(n, 0) + c.locator('#sans .sans').count() + int(has_sheet)
            seen_her[n] = seen_her.get(n, 0) + c.locator('#sguide .gher').count() + int(has_sheet)
            link = c.get_attribute('#sshow a', 'href') if c.locator('#sshow a').count() else None
            if n > 0 and link and not link.startswith('https://ielts.english-hills.com/?preview#'):
                problems.append(f'console S{n} stage {i}: workbook link is {link}')
            if c.locator('#stools [data-play]').count() == 0 and 'Play' in (c.text_content('#sdo') or '') and n > 0:
                problems.append(f'console S{n} stage {i}: says play but has no Play button')
    for n in range(1, 9):
        if not seen_ans.get(n) or not seen_her.get(n):
            problems.append(f'console S{n}: no “Answers for this step” box or no “Her answer” line')
    # recorded voices: every track in REC has all its files, the right length, and Play loads them
    src = (ROOT / 'console' / 'index.html').read_text(encoding='utf-8')
    m = re.search(r"const REC = \{([^}]*)\}", src)
    recd = dict((k.strip(), int(v)) for k, v in (x.split(':') for x in m.group(1).split(',') if x.strip())) if m else {}
    tracks = {t['id']: [l[0] != 'Pause' for l in t['lines']] if 'lines' in t else [True] * len(t['items']) for t in json.loads((ROOT / 'tools' / 'audio_tracks.json').read_text(encoding='utf-8'))}
    for tid in recd:
        if tid not in tracks:
            problems.append(f'console audio {tid}: not in tools/audio_tracks.json'); continue
        for k, has in enumerate(tracks[tid]):
            if not has: continue
            f = ROOT / 'console' / 'audio' / f'{tid}-{k:02d}.mp3'
            if not f.exists() or f.stat().st_size < 1000:
                problems.append(f'console audio: {f.name} is missing'); break
    if recd.get('a1'):
        heard = []
        c.on('request', lambda r: '/audio/' in r.url and heard.append(r.url.rsplit('/', 1)[-1].split('?')[0]))
        c.evaluate("location.hash='s1'"); c.wait_for_timeout(150)
        c.evaluate("document.querySelector('[data-go=\"3\"]').click()")
        c.click('#stools [data-play]'); c.wait_for_timeout(400)
        c.click('#stools [data-astop]')
        if 'a1-00.mp3' not in heard:
            problems.append('console audio: Play on Lesson 1 does not load the recording')
    # timer: real clock, no arrow-key reset, restart needs a confirmation
    c.evaluate("location.hash='s3'"); c.wait_for_timeout(150)
    c.click('[data-go="0"]'); c.click('#startbtn'); c.clock.run_for(65000); c.wait_for_timeout(300)
    if c.text_content('#clock') != '06:55':
        problems.append('console: timer is not counting real time: ' + c.text_content('#clock'))
    c.keyboard.press('ArrowRight'); c.wait_for_timeout(100)
    if c.text_content('#sname') != 'Two truths and a lie: school':
        problems.append('console: arrow key changed the stage')
    c.click('.menu summary'); c.click('#resetbtn'); c.wait_for_timeout(100)
    if c.text_content('#clock') != '06:55' or not c.is_visible('#resetyes'):
        problems.append('console: Restart lesson did not ask first')
    c.click('#resetno')
    c.reload(); c.wait_for_timeout(300); c.clock.run_for(2000); c.wait_for_timeout(300)
    if not ('06:40' <= c.text_content('#clock') < '06:55') or c.text_content('#startbtn') != 'Pause':
        problems.append('console: running timer did not survive a reload: ' + c.text_content('#clock'))
    c.click('#startbtn')
    # error notes rows
    c.evaluate("window.__c=null; navigator.clipboard.writeText = t => { window.__c=t; return Promise.resolve(); }")
    c.fill('#erows [data-r="0"] .ew', 'I am agree with you.')
    c.select_option('#erows [data-r="0"] .ec', 'Ag')
    c.fill('#erows [data-r="0"] .er', 'I agree with you.')
    c.press('#erows [data-r="0"] .er', 'Enter')
    c.fill('#erows [data-r="1"] .ew', "She don't like maths.")
    c.click('#copyerr'); c.wait_for_timeout(100)
    if 'no code' not in c.text_content('#errmsg'):
        problems.append('console: no warning for a mistake without a code')
    c.click('#codes [data-code="Ag"]')
    c.click('#copyerr'); c.wait_for_timeout(100)
    chat = c.evaluate('window.__c') or ''
    if 'I agree with you.' in chat.split('\n', 1)[-1] or "2. She don't like maths. Ag" not in chat:
        problems.append('console: Zoom chat text looks wrong:\n' + chat)
    c.click('#pubwb'); c.wait_for_timeout(200)
    pub = PUBS.get('mistakes/s3') or []
    if len(pub) != 1 or pub[0] != {'lesson': 3, 'date': '16 Dec', 'wrong': 'I am agree with you.', 'code': 'Ag', 'right': 'I agree with you.'} or 'left out' not in c.text_content('#errmsg'):
        problems.append('console: Publish to her workbook should send only rows with a code and a correction: ' + str(pub))
    c.click('[data-open="logbox"]')
    c.fill('#l-notes', 'test note'); c.click('#l-savecopy'); c.wait_for_timeout(200)
    if 's3' not in DBS or 'Ag' not in DBS['s3'].get('errors', ''):
        problems.append('console: lesson did not save to the database')
    c.evaluate("location.hash='s4'"); c.wait_for_timeout(150)
    c.click('[data-open="lastbox"]')
    if 'test note' not in (c.text_content('#lastbox') or ''):
        problems.append('console: Lesson 4 does not show the notes from Lesson 3')
    if c.locator('a[href^="http"]:not([target="_blank"])').count():
        problems.append('console: some outside links open in the same tab')
    c.screenshot(path=str(SHOTS / 'console_lesson.png'), full_page=False)
    # Games bank: every game is complete, opens inside a lesson beside Error notes, and what was played is saved
    bad = c.evaluate("""() => { const out = [], ids = new Set(); for (const g of window.GAMES) {
      for (const f of ['id', 'name', 'hook', 'say', 'demo', 'prac', 'swap']) if (!g[f]) out.push(g.id + ': no ' + f);
      if (ids.has(g.id)) out.push(g.id + ': id used twice'); ids.add(g.id);
      if (g.how.length < 3 || g.quiet.length < 4 || g.frames.length < 3 || g.rounds.length < 4) out.push(g.id + ': too few steps, quiet lines, phrases or examples');
      if ((g.kind === 'voice') !== g.rounds.every(r => !r.her)) out.push(g.id + ': kind does not match its examples');
      g.rounds.forEach((r, i) => { const n = (r.ask || []).length + (r.ans || []).length + (r.read || []).length; if (!r.t || n < 5) out.push(g.id + ' example ' + (i + 1) + ': not enough to say'); }); }
      return out; }""")
    problems += ['games bank: ' + x for x in bad]
    games_js = (ROOT / 'console' / 'games.js').read_text(encoding='utf-8')
    pics = set(re.findall(r"(?:photo|zoom|hide): '([a-z]+)'", games_js)) | {x for m in re.findall(r"pair: \[\['([a-z]+)',.*?\], \['([a-z]+)'", games_js) for x in m}
    credits = (ROOT / 'console' / 'games' / 'CREDITS.md').read_text(encoding='utf-8')
    files = {f.stem for f in (ROOT / 'console' / 'games').glob('*.jpg')}
    if pics != files or any(f'`{x}.jpg`' not in credits for x in files):
        problems.append(f'games bank: photos used, photos in games/ and CREDITS.md differ ({sorted(pics ^ files)})')
    c.click('#backstep'); c.click('#gopen'); c.wait_for_timeout(100)
    if c.locator('#gamesin [data-game]').count() != c.evaluate('window.GAMES.length') or not c.is_visible('#errbox'):
        problems.append('games bank: the list does not open inside the lesson beside Error notes')
    c.click('[data-game="case"]')
    with c.expect_popup() as pop: c.click('[data-g="open"]')
    her = pop.value; her.wait_for_selector('.gb'); c.click('[data-g="step"]'); c.wait_for_timeout(100)
    seen = her.text_content('body') or ''
    if 'The door isn’t broken' not in seen or 'Mr Blake lost his keys' in seen or 'It was Nora' in seen:
        problems.append('games bank: her screen should show the first clue only, and never the answer')
    c.click('[data-g="back"]'); c.click('[data-game="closeup"]'); c.wait_for_timeout(300)
    if not her.evaluate("document.images.length === 1 && document.images[0].naturalWidth > 0"):
        problems.append('games bank: a photo does not load on her screen')
    c.click('[data-g="back"]'); c.click('[data-game="case"]')
    her.close(); c.click('[data-g="next"]'); c.wait_for_timeout(200)
    if (DBS.get('games') or {}).get('p', {}).get('case', {}).get('r') != [0] or 'Example 2 of' not in c.text_content('#gamesin'):
        problems.append('games bank: a played example is not saved, or the next one does not open')
    c.click('[data-g="back"]'); c.click('[data-g="voice"]')
    if c.locator('[data-game="case"]').count() or not c.locator('[data-game="alibi"]').count():
        problems.append('games bank: the No screen filter does not work')
    c.set_viewport_size({'width': 390, 'height': 844}); c.evaluate("location.hash='games'"); c.wait_for_timeout(150)
    for gid in ('phone', 'case', 'takes'):
        if c.get_attribute('[data-g="voice"]', 'aria-pressed') == 'true': c.click('[data-g="voice"]')
        c.click(f'[data-game="{gid}"]')
        if c.evaluate('document.documentElement.scrollWidth') > 392: problems.append(f'games bank: {gid} is wider than a 390 px phone')
        c.click('[data-g="back"]')
    c.set_viewport_size({'width': 1366, 'height': 768})
    # Student page: her workbook online, private link, writing feedback, band plan, message to her mother
    c.evaluate("location.hash='student'"); c.wait_for_timeout(400)
    if 'Last saved' not in (c.text_content('#hwork') or '') or 'Quick check, Lesson 2' not in (c.text_content('#hwork') or ''):
        problems.append('console: Student page does not show her saved workbook progress')
    c.click('#herwork summary'); c.click('#mklink'); c.wait_for_timeout(200)
    if c.input_value('#mkurl') != 'https://ielts.english-hills.com/?k=0123456789abcdef0123456789abcdef':
        problems.append('console: Make her private link gave ' + c.input_value('#mkurl'))
    c.fill('#fb-task', 'Task 2 essay, Week 1'); c.fill('#fb-focus', 'Check every verb.'); c.fill('#fb-rw', 'I am agree.\nShe go to school.')
    c.click('#fb-save'); c.wait_for_timeout(200)
    fb = [v for k, v in PUBS.items() if k.startswith('feedback/')]
    if len(fb) != 1 or fb[0].get('rewrite') != ['I am agree.', 'She go to school.'] or 'Published' not in c.text_content('#fb-msg'):
        problems.append('console: writing feedback did not publish: ' + str(fb))
    if c.locator('#bandplan li').count() != 4:
        problems.append('console: the band check plan should list 4 checks')
    c.click('#momdraft')
    if 'Bonjour Madame' not in c.input_value('#momtext') or 'Maroine' not in c.input_value('#momtext'):
        problems.append('console: the message to her mother is missing')
    c.evaluate("localStorage.clear()")
    c.evaluate("location.hash='home'"); c.wait_for_timeout(150)
    c.screenshot(path=str(SHOTS / 'console_home.png'), full_page=False)
    c.close()

    DBS.clear(); DBS['s1'] = {'date': '2026-12-09', 'notes': 'from the database', 'saved': '2026-12-09T15:00'}
    c = b.new_page(viewport={'width': 1366, 'height': 768})
    js_errors(c, errs, 'console gate')
    c.route('https://qfdektgfjivrqsouteuh.supabase.co/**', fake)
    c.clock.install(time=datetime.datetime.fromisoformat('2026-12-10T11:00+00:00'))
    c.goto(CON + '#s3'); c.wait_for_timeout(300)
    if not c.is_visible('#gate') or c.is_visible('#main') or c.is_visible('header.bar') or (c.text_content('#main') or '').strip():
        problems.append('console gate: before signing in, the console content is shown')
    c.evaluate("localStorage.setItem('ielts-console-log', JSON.stringify({s0: {date: '2026-12-06', notes: 'local first call', saved: '2026-12-06T10:00'}}))")
    c.fill('#g-email', 'teacher@example.com'); c.fill('#g-pass', 'wrong')
    c.click('#gate button'); c.wait_for_timeout(300)
    if 'Wrong email or password' not in (c.text_content('#gate [data-sbmsg]') or '') or c.is_visible('#main'):
        problems.append('console gate: a wrong password does not say so, or opens the console')
    c.fill('#g-pass', 'right'); c.click('#gate button'); c.wait_for_timeout(500)
    if c.is_visible('#gate') or 'Lesson 3' not in (c.text_content('#main') or ''):
        problems.append('console gate: the right password does not open the console at the lesson asked for')
    if 's0' not in DBS:
        problems.append('console db: lessons saved in the browser did not move to the database')
    c.evaluate("location.hash='home'"); c.wait_for_timeout(200)
    if 'Signed in as teacher@example.com' not in (c.text_content('[data-where]') or ''):
        problems.append('console db: Home does not say who is signed in')
    if 'from the database' not in (c.text_content('#homeprev') or ''):
        problems.append('console db: Home does not show notes loaded from the database')
    c.reload(); c.wait_for_timeout(500)
    if c.is_visible('#gate'):
        problems.append('console gate: sign-in did not survive a reload')
    c.click('[data-pastebtn]')
    c.fill('[data-pastetext]', _json.dumps({'kind': 'ielts-console-log', 'logs': {'s3': {'date': '2026-12-16', 'notes': 'pasted', 'saved': '2026-12-16T15:00'}}}))
    c.click('[data-pastego]'); c.wait_for_timeout(300)
    if DBS.get('s3', {}).get('notes') != 'pasted':
        problems.append('console db: pasting a log from the claude.ai copy did not import it')
    # progress chart on the Student page: starting level plus a band check against the 6.0 target
    DBS['diag'] = {'Listening': 4, 'Reading': 4.5, 'Writing': 4, 'Speaking': 4.5, 'overall': 4.5, 'saved': '2026-12-13T12:00'}
    c.reload(); c.wait_for_timeout(500)
    c.evaluate("location.hash='student'"); c.wait_for_timeout(200)
    c.fill('#b-label', 'Mock test 1'); c.fill('#b-date', '2027-03-01')
    for k, v in (('Listening', '5'), ('Reading', '5'), ('Writing', '4.5'), ('Speaking', '5')):
        c.select_option('#b-' + k, v)
    c.click('#b-save'); c.wait_for_timeout(300)
    if len((DBS.get('bands') or {}).get('checks') or []) != 1 or c.locator('#bandchart circle').count() != 2 or 'Target 6.0' not in (c.text_content('#bandchart') or ''):
        problems.append('console student: adding a band check does not save it or show it on the progress chart')
    c.click('[data-sbout]'); c.wait_for_timeout(200)
    if not c.is_visible('#gate') or (c.text_content('#main') or '').strip():
        problems.append('console gate: signing out does not go back to the login page')
    c.screenshot(path=str(SHOTS / 'console_login.png'))
    c.close()
    # goals she reaches: pick a goal, tick a success list, rate herself, say what she learned; My progress lists it
    g = b.new_page(viewport={'width': 390, 'height': 844})
    js_errors(g, errs, 'workbook goals')
    g.clock.install(time=datetime.datetime.fromisoformat('2026-12-17T10:00+00:00'))
    g.goto(WB + '#lesson3/two-truths-and-a-lie-school'); g.wait_for_timeout(200)
    g.click('[data-canpick="3:1"]'); g.fill('[data-cantxt="l3:own"]', 'I can talk about my teachers.')
    g.goto(WB + '#lesson3/write-it'); g.wait_for_timeout(200)
    if g.locator('.okbox [data-ok]').count() != 4:
        problems.append('workbook: the Lesson 3 writing step has no success list to tick')
    if g.locator('#main textarea.gap.big').count() != 1:
        problems.append('workbook: the Lesson 3 writing step has no big box to write in')
    else:
        g.fill('#main textarea.gap.big', 'I would like a school day like Finland’s.')
    if g.locator('.okfold[open]').count():
        problems.append('workbook: the success list should stay closed until she has finished')
    g.click('.okfold > summary')
    g.check('[data-ok="l3-write:0"]')
    g.goto(WB + '#lesson3/ask-me-then-say-what-you-learned'); g.wait_for_timeout(200)
    if g.locator('.rate li').count() != 4 or 'my choice' not in g.text_content('.rate'):
        problems.append('workbook: What I learned today should list the 3 goals, her own goal, and mark her choice')
    g.click('[data-canrate="l3:r1"][data-v="nearly"]')
    g.fill('[data-cantxt="l3:learned"]', 'use the present continuous for now')
    g.fill('[data-cantxt="l3:example"]', 'This year I’m studying for the bac.')
    g.reload(); g.wait_for_timeout(300)
    can = g.evaluate("JSON.parse(localStorage.getItem('ielts-workbook-v1')).can")
    if can.get('l3:pick') != 1 or can.get('ok:l3-write:0') is not True or can.get('l3:r1') != 'nearly' or g.input_value('[data-cantxt="l3:learned"]') != 'use the present continuous for now':
        problems.append('workbook: her goal, ticks, ratings or sentence were not saved: ' + str(can))
    g.goto(WB + '#cando'); g.wait_for_timeout(300)
    txt = g.text_content('#main')
    if 'Things I can do' not in txt or 'Today I learned to use the present continuous for now.' not in txt or 'Nearly' not in txt or 'Lesson 4' in txt:
        problems.append('workbook: My progress should list what she can do, in her words, for open lessons only')
    if g.evaluate('document.documentElement.scrollWidth') > 392:
        problems.append('workbook: Things I can do is wider than a 390 px phone')
    g.close()
    # the console's lesson plans use the same “I can” lines as her workbook
    canre = r"const CANDO = \{\n.*?\n\};"
    wbc = re.search(canre, (ROOT / 'workbook' / 'index.html').read_text(), re.S)
    coc = re.search(canre, (ROOT / 'console' / 'index.html').read_text(), re.S)
    if not wbc or not coc or wbc.group(0) != coc.group(0):
        problems.append('console: CANDO differs from the workbook (change both)')
    # her step numbers: the console's WBSTEPS is her workbook's step list, and every console stage points at her steps in order
    problems += step_sync_problems()

    # workbook extras: progress page, 60-second sprint, Task 1 chart, map labelling
    w = b.new_page(viewport={'width': 390, 'height': 844})
    js_errors(w, errs, 'workbook extras')
    w.clock.install(time=datetime.datetime.fromisoformat('2027-01-04T10:00+00:00'))
    w.goto(WB + '#progress'); w.wait_for_timeout(300)
    if 'My progress' not in (w.text_content('#main') or '') or not w.is_visible('#sp-go'):
        problems.append('workbook: My progress or the word sprint is missing')
    w.click('#sp-go'); w.wait_for_timeout(100)
    w.fill('#sp-in', 'zzz'); w.press('#sp-in', 'Enter'); w.wait_for_timeout(100)
    if not (w.text_content('#sp-fr') or '').strip() or '0 correct' not in (w.text_content('#sp-score') or ''):
        problems.append('workbook: the word sprint does not move on after an answer')
    if w.evaluate("document.body.scrollWidth > 392"):
        problems.append('workbook: My progress is wider than a 390 px phone')
    w.goto(WB + '?preview#task/w4-task1'); w.wait_for_timeout(300)  # switched off for her (2 tasks per lesson); the teacher preview still shows it
    if w.locator('.chart svg rect.bar').count() != 5:
        problems.append('workbook: the Task 1 bar chart does not show five bars')
    w.goto(WB + '#lesson8/extra-label-the-map'); w.wait_for_timeout(300)
    if w.locator('.chart svg circle.spot').count() != 7:
        problems.append('workbook: the Lesson 8 map does not show places A–G')
    w.close()

    b.close()

problems += errs
if problems:
    print('PROBLEMS:')
    for x in problems:
        print(' -', x)
    sys.exit(1)
print('All checks passed.')
