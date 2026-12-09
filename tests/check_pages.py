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
    if 'Welcome' not in pg.text_content('#main') or pg.locator('details.lesson').count():
        problems.append('workbook: before 9 Dec it should show only the welcome, no lessons')
    pg.goto(WB + '#lesson3'); pg.wait_for_timeout(200)
    if pg.locator('#lesson3').count():
        problems.append('workbook: a future lesson opened from a direct link')
    pg.close()

    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    js_errors(pg, errs, 'workbook')
    at(pg, '2026-12-17T10:00')  # day after Lesson 3
    pg.goto(WB); pg.wait_for_timeout(300)
    if 'Lesson 3' not in pg.text_content('.whead h2'):
        problems.append('workbook 17 Dec: Today is not Lesson 3')
    if pg.locator('#lesson4').count() or 'Week 3' in pg.text_content('body'):
        problems.append('workbook 17 Dec: a future lesson or week is visible')
    groups = pg.eval_on_selector_all('#homework .grp', 'e => e.map(x => x.textContent)')
    if groups != ['After Lesson 3']:
        problems.append(f'workbook 17 Dec: homework groups are {groups}')
    pg.goto(WB + '#earlier'); pg.wait_for_timeout(200)
    if pg.locator('#lesson1').count() != 1 or pg.locator('#lesson2').count() != 1 or pg.locator('#hw1').count() != 1:
        problems.append('workbook: Earlier lessons should list Lessons 1–2 and Week 1 homework')
    pg.goto(WB + '#lesson3/exam-words'); pg.wait_for_timeout(200)
    if not pg.evaluate("document.getElementById('lesson3').open"):
        problems.append('workbook: #lesson3 link did not open the lesson')
    pg.close()

    # Her view on a date (?date=): today is really 8 Dec, the link shows 17 Dec
    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    js_errors(pg, errs, 'workbook date view')
    at(pg, '2026-12-08T12:00')
    pg.goto(WB + '?date=2026-12-17'); pg.wait_for_timeout(300)
    if 'Lesson 3' not in pg.text_content('.whead h2') or pg.locator('#lesson4').count():
        problems.append('workbook ?date=2026-12-17: Today is not Lesson 3, or a later lesson shows')
    if 'Thursday 17 December 2026' not in (pg.text_content('.preview') or ''):
        problems.append('workbook ?date: the teacher note does not name the date')
    pg.goto(WB + '?date=2026-12-09T08:00'); pg.wait_for_timeout(300)
    if 'Lesson 1' not in pg.text_content('.whead h2'):
        problems.append('workbook ?date=2026-12-09: Today is not Lesson 1')
    pg.close()

    # Teacher preview: every lesson and its quick check
    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    js_errors(pg, errs, 'workbook preview')
    at(pg, '2026-12-08T12:00')
    pg.goto(WB + '?preview#earlier'); pg.wait_for_timeout(300)
    for n in range(1, 9):
        pg.evaluate(f"location.hash='lesson{n}'"); pg.wait_for_timeout(100)
        if not pg.is_visible(f'#lesson{n} .ws'):
            problems.append(f'workbook: lesson {n} does not open in preview')
        if pg.eval_on_selector_all(f'#lesson{n} .lquiz .opt, #lesson{n} .lquiz .qinput', 'e => e.length') == 0:
            problems.append(f'workbook: lesson {n} quick check missing')
        if pg.locator(f'#lesson{n} .secnav a').count() < 3:
            problems.append(f'workbook: lesson {n} has no section list')
    for w in range(1, 5):
        pg.evaluate(f"location.hash='week{w}'"); pg.wait_for_timeout(100)
        if pg.locator(f'#hw{w} .hw .item').count() == 0:
            problems.append(f'workbook: week {w} has no homework')
    # console section links land on a section
    pg.evaluate("location.hash='lesson3/exercise-2-the-form'"); pg.wait_for_timeout(150)
    top = pg.evaluate("document.getElementById('l3-exercise-2-greenfield-college').getBoundingClientRect().top")
    if not (0 <= top < 120):
        problems.append(f'workbook: section link did not scroll to the section (top={top})')
    pg.close()

    # Quizzes: an empty check marks nothing; marking keeps the best score; answers survive a reload
    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    js_errors(pg, errs, 'workbook quiz')
    at(pg, '2026-12-10T10:00')
    pg.goto(WB + '#homework'); pg.wait_for_timeout(300)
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
    wa = urllib.parse.unquote(pg.get_attribute('[data-wa="1"]', 'href'))
    if 'Done:' not in wa or 'Still to do:' not in wa or wa.index('Done:') > wa.index('Still to do:'):
        problems.append('workbook: WhatsApp summary should list done first, then still to do')
    if pg.get_attribute('.item [href*="docs.google.com"]', 'target') != '_blank' or pg.get_attribute('#journal', 'target') != '_blank':
        problems.append('workbook: Writing journal does not open in a new tab')
    # timer survives a change of tab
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
    for h in ['#today', '#lesson8', '#earlier', '#mistakes', '#homework']:
        m.goto(WB + h); m.wait_for_timeout(200)
        if m.evaluate('document.documentElement.scrollWidth') > 392:
            problems.append(f'workbook mobile {h}: page wider than the screen')
        if m.evaluate('[...document.querySelectorAll(".tab")].some(t => t.getBoundingClientRect().right > 390)'):
            problems.append(f'workbook mobile {h}: a tab is cut off')
    m.goto(WB + '#today'); m.wait_for_timeout(200)
    m.screenshot(path=str(SHOTS / 'workbook_mobile.png'))

    # ---------- console (outside claude.ai: signed in, saving to the database) ----------
    # ---------- console: Supabase is faked in the browser ----------
    import json as _json
    DBS = {'s1': {'date': '2026-12-09', 'notes': 'from the database', 'saved': '2026-12-09T15:00'}}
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
            return route.fulfill(status=200, content_type='application/json', body=_json.dumps(DBS))
        if u.endswith('/rpc/ielts_put'):
            a = _json.loads(body); DBS[a['p_id']] = a['p_data']
            return route.fulfill(status=204, body='')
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
            # teaching guide: rows run from 0 to the stage's minutes with no gaps; Lesson 1 has one on every stage
            rows = c.eval_on_selector_all('#sguide .gt li', 'e => e.map(x => [+x.dataset.a, +x.dataset.b])')
            mins = int(re.search(r'(\d+) minutes', c.text_content('#sn') or '').group(1))
            if rows:
                at = 0
                for r in rows:
                    if r[0] != at or r[1] <= r[0]:
                        problems.append(f'console S{n} stage {i}: guide row {r} does not follow minute {at}'); break
                    at = r[1]
                if at != mins:
                    problems.append(f'console S{n} stage {i}: guide ends at {at} but the step is {mins} minutes')
            elif n > 0:
                problems.append(f'console S{n} stage {i}: no teaching guide')
            link = c.get_attribute('#sshow a', 'href') if c.locator('#sshow a').count() else None
            if n > 0 and link and not link.startswith('https://ielts.english-hills.com/?preview#'):
                problems.append(f'console S{n} stage {i}: workbook link is {link}')
            if c.locator('#stools [data-play]').count() == 0 and 'Play' in (c.text_content('#sdo') or '') and n > 0:
                problems.append(f'console S{n} stage {i}: says play but has no Play button')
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
    if c.text_content('#clock') != '03:55':
        problems.append('console: timer is not counting real time: ' + c.text_content('#clock'))
    c.keyboard.press('ArrowRight'); c.wait_for_timeout(100)
    if c.text_content('#sname') != 'Goal':
        problems.append('console: arrow key changed the stage')
    c.click('.menu summary'); c.click('#resetbtn'); c.wait_for_timeout(100)
    if c.text_content('#clock') != '03:55' or not c.is_visible('#resetyes'):
        problems.append('console: Restart lesson did not ask first')
    c.click('#resetno')
    c.reload(); c.wait_for_timeout(300); c.clock.run_for(2000); c.wait_for_timeout(300)
    if not ('03:40' <= c.text_content('#clock') < '03:55') or c.text_content('#startbtn') != 'Pause':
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
    c.click('#copywb'); c.wait_for_timeout(100)
    wb = c.evaluate('window.__c') or ''
    if "lesson: 3" not in wb or "date: '16 Dec'" not in wb or "right: 'I agree with you.'" not in wb or "wrong: 'She don\\'t like maths.'" not in wb:
        problems.append('console: workbook export looks wrong:\n' + wb)
    c.click('[data-open="logbox"]')
    c.fill('#l-notes', 'test note'); c.click('#l-savecopy'); c.wait_for_timeout(200)
    if 's3' not in DBS or 'Ag' not in DBS['s3'].get('errors', ''):
        problems.append('console: lesson did not save to the database')
    c.evaluate("location.hash='s4'"); c.wait_for_timeout(150)
    c.click('[data-go="0"]')
    if 'test note' not in (c.text_content('#sprev') or ''):
        problems.append('console: Lesson 4 does not show the notes from Lesson 3')
    if c.locator('a[href^="http"]:not([target="_blank"])').count():
        problems.append('console: some outside links open in the same tab')
    c.screenshot(path=str(SHOTS / 'console_lesson.png'), full_page=False)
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
    c.click('[data-sbout]'); c.wait_for_timeout(200)
    if not c.is_visible('#gate') or (c.text_content('#main') or '').strip():
        problems.append('console gate: signing out does not go back to the login page')
    c.screenshot(path=str(SHOTS / 'console_login.png'))
    c.close()
    b.close()

problems += errs
if problems:
    print('PROBLEMS:')
    for x in problems:
        print(' -', x)
    sys.exit(1)
print('All checks passed.')
