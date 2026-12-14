#!/usr/bin/env python3
"""Build the HyperFrames composition for "My school days" with Mr Karim.

Reads voice/scene1..6.json (ElevenLabs with-timestamps alignment) and writes
index.html: six illustrated scenes, the voice and music as timed <audio>
clips, and big subtitles timed to the words. Without the JSON files it uses a
fake, even timing so the layout can be checked before the voice exists.

  python3 build.py            # then: npx hyperframes check / snapshot / render

To reuse the format: copy this folder, change voice/script.json and the SCENE
art below, record the voice (voice/make_vo.py on Maroine's Mac), run build.py.
"""
import json, os, re, html

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1920, 1080
LOGO = 2.0        # EH logo at the start and the end
LEAD = 1.3        # each scene starts this long before its first word
TAIL = 1.5        # and holds this long after its last word
Q_HOLD = 3.0      # the big question stays after the last words of scene 6
FAKE_CPS = 13.5   # characters per second for the fake timing

# The voice comes from ElevenLabs quiet (about -35 dB average): it plays at 2.8x (+9 dB), plain gain, no other processing.
# Workbook colours
INK, ACC, SOFT, LINE = '#14110f', '#1d2bd8', '#f4f5fb', '#e2e4ec'
ACC2, ACC3 = '#5b67f0', '#c9cdfb'          # lighter blues
AMB, AMB2 = '#f1b53c', '#fdf4e2'           # warm amber (workbook "try" colour family)
OK, OK2 = '#17703f', '#bfe6cf'
SKIN, SKIN2, HAIR = '#d9a074', '#c48a5f', '#2b1d14'
SLEEVE = '#1621a8'


# ---------- timings ----------
def words_of(alignment, text):
    """Word list [(word, start, end)] from a character alignment."""
    chars = alignment['characters']
    st, en = alignment['character_start_times_seconds'], alignment['character_end_times_seconds']
    out, cur, s0, e0 = [], '', None, None
    for c, s, e in zip(chars, st, en):
        if c.isspace():
            if cur: out.append([cur, s0, e0]); cur = ''
            continue
        if not cur: s0 = s
        cur += c; e0 = e
    if cur: out.append([cur, s0, e0])
    return out


def fake_alignment(text):
    t, chars, st, en = 0.0, [], [], []
    for c in text:
        d = 1 / FAKE_CPS * (5 if c in '.!?' else 3 if c in ',:' else 1)
        chars.append(c); st.append(t); en.append(t + d); t += d
    return {'characters': chars, 'character_start_times_seconds': st, 'character_end_times_seconds': en}


def mp3_duration(path):
    import subprocess
    try:
        r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                           capture_output=True, text=True)
        return float(r.stdout.strip())
    except Exception:
        return None


lines = json.load(open(os.path.join(HERE, 'voice', 'script.json'), encoding='utf-8'))
SC, t, FAKE = [], LOGO, False
for i, text in enumerate(lines, 1):
    jp, mp = (os.path.join(HERE, 'voice', f'scene{i}.{x}') for x in ('json', 'mp3'))
    if os.path.exists(jp):
        al = json.load(open(jp, encoding='utf-8'))['alignment']
    else:
        al, FAKE = fake_alignment(text), True
    ws = words_of(al, text)
    vdur = (mp3_duration(mp) if os.path.exists(mp) else None) or ws[-1][2] + 0.3
    start = t
    vstart = start + LEAD
    end = vstart + max(vdur, ws[-1][2]) + TAIL + (Q_HOLD if i == len(lines) else 0)
    SC.append({'n': i, 'text': text, 'start': start, 'end': end, 'vstart': vstart, 'vdur': vdur,
               'words': [[w, vstart + s, vstart + e] for w, s, e in ws], 'mp3': os.path.exists(mp)})
    t = end
TOTAL = t + LOGO


def cue(n, word, nth=1, at='start'):
    """Absolute time of the nth word in scene n that starts with `word` (case and punctuation ignored)."""
    k = 0
    for w, s, e in SC[n - 1]['words']:
        if re.sub(r'[^a-z0-9’\']', '', w.lower()).startswith(word.lower()):
            k += 1
            if k == nth: return s if at == 'start' else e
    raise SystemExit(f'cue word "{word}" not found in scene {n}')


def r(x): return round(x, 3)


# ---------- the timeline (GSAP calls, all at absolute times) ----------
TL = []
def tl(s): TL.append(s)


# ---------- Mr Karim (one character for the whole video) ----------
KARIM = f'''
<svg id="karim" viewBox="0 0 420 900" width="420" height="900">
  <g id="k-all">
    <g id="k-armL"><path d="M122 368 C86 460 76 560 86 650 L130 652 C130 560 140 470 152 400 Z" fill="{SLEEVE}"/>
      <circle cx="108" cy="664" r="28" fill="{SKIN}"/></g>
    <path id="k-body" d="M122 360 C160 334 260 334 298 360 C322 380 324 470 322 900 L98 900 C96 470 98 380 122 360 Z" fill="{ACC}"/>
    <path d="M99 700 L321 700 L322 900 L98 900 Z" fill="#2f3550"/><rect x="99" y="688" width="223" height="22" fill="{HAIR}"/><line x1="210" y1="712" x2="210" y2="900" stroke="#1f2338" stroke-width="5"/>
    <path d="M175 342 L210 400 L245 342 Z" fill="#ffffff"/>
    <path d="M203 398 L217 398 L222 470 L210 485 L198 470 Z" fill="{AMB}"/>
    <rect x="186" y="300" width="48" height="56" rx="18" fill="{SKIN2}"/>
    <g id="k-head">
      <ellipse cx="210" cy="225" rx="98" ry="112" fill="{SKIN}"/>
      <ellipse cx="112" cy="232" rx="16" ry="24" fill="{SKIN2}"/><ellipse cx="308" cy="232" rx="16" ry="24" fill="{SKIN2}"/>
      <path d="M112 215 C105 130 150 100 210 100 C275 100 318 130 308 215 C298 175 280 160 255 150 C225 165 170 165 140 150 C125 165 118 185 112 215 Z" fill="{HAIR}"/>
      <path d="M128 265 C140 335 185 345 210 345 C235 345 280 335 292 265 C285 300 260 318 210 318 C160 318 135 300 128 265 Z" fill="{HAIR}"/>
      <path id="k-browL" d="M152 188 Q172 176 192 186" stroke="{HAIR}" stroke-width="8" fill="none" stroke-linecap="round"/>
      <path id="k-browR" d="M228 186 Q248 176 268 188" stroke="{HAIR}" stroke-width="8" fill="none" stroke-linecap="round"/>
      <g id="k-eyes">
        <ellipse id="k-eyeL" cx="172" cy="220" rx="9" ry="12" fill="{INK}"/>
        <ellipse id="k-eyeR" cx="248" cy="220" rx="9" ry="12" fill="{INK}"/>
      </g>
      <g fill="none" stroke="{INK}" stroke-width="5"><circle cx="172" cy="220" r="28"/><circle cx="248" cy="220" r="28"/><path d="M200 218 Q210 210 220 218"/></g>
      <path d="M205 238 Q210 262 216 262" stroke="{SKIN2}" stroke-width="6" fill="none" stroke-linecap="round"/>
      <path id="k-mc" d="M182 285 Q210 305 238 285" stroke="#7a2e1f" stroke-width="7" fill="none" stroke-linecap="round"/>
      <g id="k-mo" opacity="0"><ellipse cx="210" cy="290" rx="22" ry="15" fill="#7a2e1f"/><ellipse cx="210" cy="298" rx="12" ry="6" fill="#e0776b"/></g>
      <g id="k-my" opacity="0"><ellipse cx="210" cy="292" rx="24" ry="30" fill="#7a2e1f"/><ellipse cx="210" cy="306" rx="14" ry="9" fill="#e0776b"/></g>
      <circle cx="150" cy="268" r="14" fill="#e88b7a" opacity="0.35"/><circle cx="270" cy="268" r="14" fill="#e88b7a" opacity="0.35"/>
    </g>
    <g id="k-armR"><path d="M298 368 C334 460 344 560 334 650 L290 652 C290 560 280 470 268 400 Z" fill="{SLEEVE}"/>
      <circle id="k-handR" cx="312" cy="664" r="28" fill="{SKIN}"/></g>
  </g>
</svg>'''

# Karim's position per scene: (x, y, scale, flip)
KPOS = {1: (1330, 175, 1.0), 2: (80, 175, 1.0), 4: (1420, 175, 1.0), 5: (1440, 175, 1.0), 6: (1500, 205, 0.95)}

# ---------- shared art ----------
CONT = [  # simple continents on an 800 x 400 map
    'M60 60 L200 40 L300 62 L282 110 L232 140 L205 190 L172 200 L150 172 L112 142 L70 110 Z',
    'M292 24 L342 18 L332 58 L302 60 Z',
    'M212 212 L262 216 L292 252 L272 302 L242 352 L226 332 L216 282 Z',
    'M372 60 L442 48 L452 90 L412 110 L382 102 Z',
    'M382 130 L452 120 L492 162 L482 222 L452 292 L422 292 L406 232 L376 182 Z',
    'M452 50 L642 38 L722 82 L702 132 L642 162 L602 192 L562 172 L522 152 L482 122 L456 90 Z',
    'M622 252 L692 246 L712 290 L652 302 L622 282 Z',
]
def continents(fill, dx=0):
    return ''.join(f'<path d="{p}" fill="{fill}" transform="translate({dx} 0)"/>' for p in CONT)


def clock(cx, cy, rad, hid, mid, bells=False):
    ticks = ''.join(
        f'<line x1="{cx}" y1="{cy - rad + 14}" x2="{cx}" y2="{cy - rad + (34 if k % 3 == 0 else 24)}" stroke="{INK}" stroke-width="{7 if k % 3 == 0 else 4}" stroke-linecap="round" transform="rotate({k * 30} {cx} {cy})"/>'
        for k in range(12))
    nums = ''.join(f'<text x="{cx + (rad - 62) * __import__("math").sin(k * 3.14159 / 6)}" y="{cy - (rad - 62) * __import__("math").cos(k * 3.14159 / 6) + 16}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="{rad // 5}" fill="{INK}">{k or 12}</text>'
                   for k in (3, 6, 9, 0))
    b = (f'<circle cx="{cx - rad * 0.62}" cy="{cy - rad * 0.86}" r="{rad * 0.28}" fill="{AMB}" stroke="{INK}" stroke-width="6"/>'
         f'<circle cx="{cx + rad * 0.62}" cy="{cy - rad * 0.86}" r="{rad * 0.28}" fill="{AMB}" stroke="{INK}" stroke-width="6"/>'
         f'<rect x="{cx - rad * 0.55}" y="{cy + rad * 0.85}" width="18" height="{rad * 0.3}" rx="8" fill="{INK}" transform="rotate(25 {cx - rad * 0.55} {cy + rad * 0.85})"/>'
         f'<rect x="{cx + rad * 0.5}" y="{cy + rad * 0.85}" width="18" height="{rad * 0.3}" rx="8" fill="{INK}" transform="rotate(-25 {cx + rad * 0.5} {cy + rad * 0.85})"/>') if bells else ''
    return (f'{b}<circle cx="{cx}" cy="{cy}" r="{rad}" fill="#ffffff" stroke="{INK}" stroke-width="12"/>{ticks}{nums}'
            f'<line id="{hid}" x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - rad * 0.48}" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>'
            f'<line id="{mid}" x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - rad * 0.72}" stroke="{ACC}" stroke-width="10" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="14" fill="{INK}"/>')


def kid(x, y, shirt, hair, cid, girl=False):
    hairshape = (f'<path d="M-62 -10 C-70 -95 70 -95 62 -10 C66 40 60 70 52 80 L40 0 C20 -30 -20 -30 -40 0 L-52 80 C-60 70 -66 40 -62 -10 Z" fill="{hair}"/>' if girl else
                 f'<path d="M-60 -20 C-62 -85 62 -85 60 -20 C50 -50 -50 -50 -60 -20 Z" fill="{hair}"/>')
    return f'''<g id="{cid}" transform="translate({x} {y})">
      <path d="M-80 420 L-80 200 C-80 120 -50 95 0 95 C50 95 80 120 80 200 L80 420 Z" fill="{shirt}"/>
      <rect x="-16" y="60" width="32" height="40" rx="12" fill="{SKIN2}"/>
      <ellipse cx="0" cy="0" rx="60" ry="68" fill="{SKIN}"/>{hairshape}
      <path d="M-30 -5 Q-20 -15 -10 -5 M10 -5 Q20 -15 30 -5" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>
      <path d="M-24 24 Q0 50 24 24 Z" fill="#7a2e1f"/>
      <circle cx="-38" cy="18" r="9" fill="#e88b7a" opacity="0.45"/><circle cx="38" cy="18" r="9" fill="#e88b7a" opacity="0.45"/>
    </g>'''


# ---------- scenes ----------
def scene1():
    win = ''.join(f'<rect x="{x}" y="{y}" width="70" height="80" rx="8" fill="{ACC3}"/>'
                  for x in (620, 730, 840, 1050, 1160, 1270) for y in (430, 560))
    city = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{900 - y}" fill="{c}"/>' for x, y, w, c in
                   [(40, 330, 170, 'url(#c1)'), (230, 260, 130, 'url(#c1)'), (380, 360, 150, 'url(#c1)'),
                    (1440, 300, 160, 'url(#c1)'), (1620, 230, 140, 'url(#c1)'), (1780, 340, 140, 'url(#c1)')])
    return f'''<svg viewBox="0 0 1920 1080" width="1920" height="1080">
  <defs><linearGradient id="sky1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dfe3ff"/><stop offset="1" stop-color="#ffffff"/></linearGradient>
  <linearGradient id="c1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ACC3}"/><stop offset="1" stop-color="#e6e8fd"/></linearGradient></defs>
  <rect width="1920" height="1080" fill="url(#sky1)"/>
  <circle id="s1-sun" cx="1650" cy="150" r="70" fill="{AMB}" opacity="0.85"/>
  <g id="s1-cloud"><ellipse cx="300" cy="150" rx="110" ry="40" fill="#fff"/><ellipse cx="360" cy="125" rx="70" ry="45" fill="#fff"/><ellipse cx="1100" cy="120" rx="90" ry="32" fill="#fff"/></g>
  {city}
  <g id="s1-school">
    <rect x="580" y="380" width="780" height="520" fill="#fff" stroke="{ACC}" stroke-width="8"/>
    <path d="M550 390 L970 230 L1390 390 Z" fill="{ACC}"/>
    <rect x="770" y="300" width="400" height="70" rx="10" fill="#fff"/>
    <text x="970" y="350" text-anchor="middle" font-family="Inter" font-weight="800" font-size="46" fill="{ACC}" letter-spacing="6">SCHOOL</text>
    {win}
    <rect x="915" y="700" width="110" height="200" rx="8" fill="{AMB}"/>
    <rect x="560" y="890" width="820" height="20" fill="{ACC}"/>
    <line x1="1390" y1="220" x2="1390" y2="390" stroke="{INK}" stroke-width="6"/><path id="s1-flag" d="M1390 222 L1470 245 L1390 268 Z" fill="#d6403a"/>
  </g>
  <g transform="translate(330 560)"><g id="s1-badge"><circle r="120" fill="{AMB}"/><circle r="104" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="10 10"/>
    <text y="-12" text-anchor="middle" font-family="Inter" font-weight="700" font-size="30" fill="{INK}">THE</text>
    <text y="48" text-anchor="middle" font-family="Spectral" font-weight="700" font-size="72" fill="{INK}">1990s</text></g></g>
</svg>
<div id="s1-title" class="title-card"><div class="tc-k">Homework video</div><div class="tc-t">My school days</div><div class="tc-s">with Mr Karim</div></div>'''


def scene2():
    gx, gy, gr = 1440, 450, 240
    mapw = 800
    return f'''<svg viewBox="0 0 1920 1080" width="1920" height="1080">
  <defs><clipPath id="gclip"><circle cx="{gx}" cy="{gy}" r="{gr}"/></clipPath>
  <radialGradient id="gshade" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#fff" stop-opacity="0.35"/><stop offset="0.6" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.28"/></radialGradient></defs>
  <rect width="1920" height="1080" fill="{SOFT}"/>
  <g opacity="0.55">{''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="1080" stroke="{LINE}" stroke-width="3"/>' for x in range(0, 1920, 120))}{''.join(f'<line x1="0" y1="{y}" x2="1920" y2="{y}" stroke="{LINE}" stroke-width="3"/>' for y in range(0, 1080, 120))}</g>
  <g transform="translate(520 150) scale(0.78)"><g id="s2-map">
    <rect x="-20" y="-20" width="840" height="420" rx="24" fill="#fff" stroke="{ACC3}" stroke-width="8"/>{continents(OK2)}<text x="400" y="460" text-anchor="middle" font-family="Inter" font-weight="800" font-size="52" fill="{ACC}">I loved maps!</text></g></g>
  <g id="s2-globe-all">
    <rect x="{gx - 18}" y="{gy + gr - 10}" width="36" height="90" fill="{INK}"/>
    <rect x="{gx - 120}" y="{gy + gr + 70}" width="240" height="30" rx="15" fill="{INK}"/>
    <path d="M{gx - gr - 40} {gy} A{gr + 40} {gr + 40} 0 0 1 {gx + gr + 40} {gy}" stroke="{AMB}" stroke-width="16" fill="none" transform="rotate(-20 {gx} {gy})"/>
    <circle cx="{gx}" cy="{gy}" r="{gr}" fill="{ACC2}"/>
    <g clip-path="url(#gclip)"><g id="s2-spin" transform="translate({gx - gr} {gy - gr})">
      <g transform="scale(1.25)">{continents('#7fd6a3')}{continents('#7fd6a3', mapw)}{continents('#7fd6a3', 2 * mapw)}</g></g></g>
    <circle cx="{gx}" cy="{gy}" r="{gr}" fill="url(#gshade)"/>
  </g>
  <g id="s2-pins">{''.join(f'<g class="s2-pin" transform="translate({x} {y})"><path d="M0 0 C-22 -30 -22 -58 0 -58 C22 -58 22 -30 0 0 Z" fill="#d6403a"/><circle cy="-38" r="8" fill="#fff"/></g>' for x, y in [(1320, 380), (1530, 340), (1440, 530), (1590, 480)])}</g>
  <g transform="translate(1440 70)"><g id="s2-label"><rect x="-260" y="-10" width="520" height="96" rx="48" fill="{ACC}"/>
    <text y="56" text-anchor="middle" font-family="Inter" font-weight="800" font-size="50" fill="#fff" letter-spacing="4">GEOGRAPHY</text></g></g>
  <g transform="translate(1790 330)"><g id="s2-star"><path d="M0 -60 L17 -20 L60 -18 L26 10 L37 52 L0 28 L-37 52 L-26 10 L-60 -18 L-17 -20 Z" fill="{AMB}"/></g></g>
</svg>'''


def scene3():
    desks = ''.join(f'<g><rect x="{x}" y="800" width="260" height="34" rx="8" fill="#b07a4a"/><rect x="{x + 20}" y="834" width="18" height="70" fill="#8a5a33"/><rect x="{x + 222}" y="834" width="18" height="70" fill="#8a5a33"/></g>'
                    for x in (180, 560, 1240, 1560))
    return f'''<svg viewBox="0 0 1920 1080" width="1920" height="1080">
  <rect width="1920" height="1080" fill="#fbf7ee"/>
  <rect y="760" width="1920" height="320" fill="#efe5d2"/>
  <g id="s3-bigmap" transform="translate(330 90)">
    <rect x="-30" y="-30" width="1260" height="640" rx="18" fill="#8a5a33"/>
    <rect x="-10" y="-10" width="1220" height="600" rx="10" fill="#e7f0ff"/>
    <g transform="scale(1.5)">{continents('#9fdcb5')}</g>
    <path id="s3-route" d="M200 160 C400 40 560 80 650 150 C760 240 860 190 940 260 C1020 330 1060 420 990 470" fill="none" stroke="#d6403a" stroke-width="8" stroke-dasharray="20 16" stroke-linecap="round"/>
    {''.join(f'<circle cx="{x}" cy="{y}" r="14" fill="#d6403a"/>' for x, y in [(200, 160), (650, 150), (940, 260), (990, 470)])}
    <g id="s3-plane"><g transform="translate(-40 -30)"><path d="M0 30 L80 22 L100 30 L80 38 Z" fill="#fff" stroke="{INK}" stroke-width="4"/><path d="M40 28 L58 0 L68 0 L60 28 Z M40 32 L58 60 L68 60 L60 32 Z" fill="{ACC}"/><path d="M6 28 L0 14 L10 14 L18 28 Z" fill="{ACC}"/></g></g>
  </g>
  {desks}
  <g id="s3-benali" transform="translate(1500 300)">
    <path d="M-110 600 C-110 330 -80 250 0 250 C80 250 110 330 110 600 Z" fill="#3a8f6a"/>
    <rect x="-22" y="200" width="44" height="60" rx="14" fill="{SKIN2}"/>
    <path d="M-95 120 C-110 -10 110 -10 95 120 C98 190 60 250 0 250 C-60 250 -98 190 -95 120 Z" fill="#6b3d7a"/>
    <ellipse cx="0" cy="120" rx="70" ry="84" fill="{SKIN}"/>
    <path d="M-72 90 C-60 20 60 20 72 90 C40 60 -40 60 -72 90 Z" fill="#6b3d7a"/>
    <g fill="none" stroke="{INK}" stroke-width="4"><circle cx="-28" cy="120" r="20"/><circle cx="28" cy="120" r="20"/><path d="M-8 118 L8 118"/></g>
    <g id="s3-eyes"><ellipse cx="-28" cy="120" rx="6" ry="8" fill="{INK}"/><ellipse cx="28" cy="120" rx="6" ry="8" fill="{INK}"/></g>
    <path id="s3-mouth" d="M-20 165 Q0 182 20 165" stroke="#7a2e1f" stroke-width="6" fill="none" stroke-linecap="round"/>
    <g id="s3-arm"><path d="M-80 300 C-160 260 -230 200 -280 150 L-255 125 C-200 170 -140 220 -70 255 Z" fill="#3a8f6a"/><circle cx="-275" cy="135" r="22" fill="{SKIN}"/><line x1="-275" y1="135" x2="-360" y2="60" stroke="#8a5a33" stroke-width="8" stroke-linecap="round"/></g>
    <g transform="translate(0 420)"><rect x="-120" y="-34" width="240" height="68" rx="34" fill="#fff" stroke="{INK}" stroke-width="4"/>
      <text y="14" text-anchor="middle" font-family="Inter" font-weight="700" font-size="34" fill="{INK}">Mrs Benali</text></g>
  </g>
  <g transform="translate(330 620)"><g id="s3-best"><rect x="-10" y="-60" width="420" height="96" rx="48" fill="{AMB}"/>
    <text x="200" y="4" text-anchor="middle" font-family="Inter" font-weight="800" font-size="44" fill="{INK}">best lesson ever!</text></g></g>
  <g id="s3-tags">
    <g id="s3-strict" transform="translate(1290 220)"><rect x="-120" y="-44" width="240" height="88" rx="44" fill="{INK}"/><text y="16" text-anchor="middle" font-family="Inter" font-weight="800" font-size="44" fill="#fff">strict</text></g>
    <g id="s3-kind" transform="translate(1740 260)"><rect x="-110" y="-44" width="220" height="88" rx="44" fill="#d6403a"/><text y="16" text-anchor="middle" font-family="Inter" font-weight="800" font-size="44" fill="#fff">kind ♥</text></g>
  </g>
</svg>'''


def scene4():
    bus = f'''<g id="s4-bus" transform="translate(0 560)">
      <rect x="0" y="0" width="560" height="230" rx="34" fill="{AMB}"/>
      <rect x="0" y="150" width="560" height="22" fill="{INK}" opacity="0.15"/>
      {''.join(f'<rect x="{30 + k * 110}" y="30" width="90" height="80" rx="10" fill="#e7f0ff"/>' for k in range(4))}
      <rect x="470" y="30" width="66" height="130" rx="10" fill="#e7f0ff"/>
      <text x="200" y="205" text-anchor="middle" font-family="Inter" font-weight="800" font-size="34" fill="{INK}">SCHOOL BUS</text>
      <g id="s4-w1" transform="translate(120 240)"><circle r="46" fill="{INK}"/><circle r="18" fill="#bbb"/><rect x="-4" y="-40" width="8" height="30" fill="#bbb"/></g>
      <g id="s4-w2" transform="translate(440 240)"><circle r="46" fill="{INK}"/><circle r="18" fill="#bbb"/><rect x="-4" y="-40" width="8" height="30" fill="#bbb"/></g>
      <rect x="548" y="180" width="22" height="30" rx="6" fill="#fff6c9"/></g>'''
    return f'''<svg viewBox="0 0 1920 1080" width="1920" height="1080">
  <defs><linearGradient id="dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b3f9e"/><stop offset="0.55" stop-color="#f19a6b"/><stop offset="1" stop-color="#ffd9a0"/></linearGradient></defs>
  <rect width="1920" height="1080" fill="#f4f5fb"/>
  <g id="s4-sky" opacity="0"><rect width="1920" height="1080" fill="url(#dawn)"/>
    <circle id="s4-sun" cx="760" cy="860" r="120" fill="#ffd34d"/>
    <path d="M0 720 L200 560 L380 700 L560 540 L760 720 L960 580 L1180 720 L1400 600 L1640 720 L1920 590 L1920 1080 L0 1080 Z" fill="#7a5aa0" opacity="0.55"/>
    <rect y="800" width="1920" height="280" fill="#4a4a5e"/><g>{''.join(f'<rect x="{x}" y="835" width="80" height="12" rx="6" fill="#f4f5fb"/>' for x in range(40, 1920, 180))}</g>
    {bus}</g>
  <g id="s4-clock" transform="translate(0 0)">{clock(560, 430, 240, 's4-h', 's4-m', bells=True)}
    <text id="s4-time" x="560" y="80" text-anchor="middle" font-family="Inter" font-weight="800" font-size="72" fill="{INK}">6:30</text>
    <g id="s4-ring" stroke="#d6403a" stroke-width="10" stroke-linecap="round" fill="none"><path d="M230 220 Q200 260 230 300"/><path d="M190 200 Q150 260 190 320"/><path d="M890 220 Q920 260 890 300"/><path d="M930 200 Q970 260 930 320"/></g></g>
  <g id="s4-eight" opacity="0" transform="translate(1150 160)"><rect x="-40" y="-70" width="420" height="110" rx="20" fill="#fff" stroke="{INK}" stroke-width="5"/>
    <text x="170" y="8" text-anchor="middle" font-family="Inter" font-weight="800" font-size="54" fill="{INK}">School: 8:00</text></g>
  <g id="s4-class" opacity="0"><rect width="1920" height="1080" fill="#fbf7ee"/><rect y="760" width="1920" height="320" fill="#efe5d2"/>
    <rect x="160" y="140" width="900" height="520" rx="16" fill="#8a5a33"/><rect x="180" y="160" width="860" height="480" rx="8" fill="#24563f"/>
    <text x="610" y="330" text-anchor="middle" font-family="Spectral" font-weight="700" font-size="96" fill="#f4f5fb">Lesson 1</text>
    <text x="610" y="470" text-anchor="middle" font-family="Spectral" font-weight="600" font-size="80" fill="#ffd54a">8:00</text>
    <rect x="200" y="800" width="300" height="34" rx="8" fill="#b07a4a"/><rect x="620" y="800" width="300" height="34" rx="8" fill="#b07a4a"/></g>
  <g id="s4-zzz" font-family="Spectral" font-weight="700" fill="{ACC}"><text x="1440" y="230" font-size="70">Z</text><text x="1500" y="170" font-size="56">z</text><text x="1545" y="125" font-size="44">z</text></g>
</svg>'''


def scene5():
    return f'''<svg viewBox="0 0 1920 1080" width="1920" height="1080">
  <rect width="1920" height="1080" fill="#eef8f1"/>
  <circle cx="1700" cy="140" r="90" fill="#ffd34d"/>
  <g id="s5-clockg">{clock(470, 420, 260, 's5-h', 's5-m')}
    <g transform="translate(470 790)"><g id="s5-nine"><rect x="-150" y="-56" width="300" height="100" rx="50" fill="{OK}"/><text y="20" text-anchor="middle" font-family="Inter" font-weight="800" font-size="58" fill="#fff">9:00</text></g></g></g>
  <g id="s5-kids">{kid(900, 560, ACC, HAIR, 's5-k1')}{kid(1110, 540, '#d6403a', '#4a2a1a', 's5-k2', girl=True)}{kid(1320, 560, OK, '#1a1a1a', 's5-k3')}</g>
  <g id="s5-zz" transform="translate(1110 330)"><rect x="-370" y="-60" width="740" height="100" rx="50" fill="#fff" stroke="{OK}" stroke-width="6"/>
    <text y="8" text-anchor="middle" font-family="Inter" font-weight="800" font-size="46" fill="{OK}">more sleep = better learning</text></g>
</svg>'''


def scene6():
    return f'''<svg viewBox="0 0 1920 1080" width="1920" height="1080"><rect width="1920" height="1080" fill="#ffffff"/>
  <circle cx="200" cy="170" r="300" fill="{SOFT}"/><circle cx="1800" cy="900" r="260" fill="{AMB2}"/></svg>
<div id="s6-what" class="s6-what">What about you?</div>
<div id="s6-q" class="s6-q">Who’s your <span class="hl">favourite&nbsp;teacher</span>,<br>and why?</div>
<div id="s6-wb" class="s6-wb"><span class="wb-ico">✎</span> Tell me in your workbook</div>'''


SCENES = {1: scene1, 2: scene2, 3: scene3, 4: scene4, 5: scene5, 6: scene6}


# ---------- captions ----------
MAXC = 62
BREAK_BEFORE = {'and', 'but', 'so', 'when', 'because', 'in', 'to', 'at', 'about', 'around'}


def clen(ws): return sum(len(w[0]) + 1 for w in ws) - 1


def split_long(ws):
    """Split a clause that is too long for one subtitle near its middle, before a joining word if possible."""
    if clen(ws) <= MAXC: return [ws]
    best, bk = None, None
    for k in range(2, len(ws) - 1):
        score = abs(clen(ws[:k]) - clen(ws[k:])) - (12 if ws[k][0].lower().strip(',.') in BREAK_BEFORE else 0)
        if best is None or score < best: best, bk = score, k
    return split_long(ws[:bk]) + split_long(ws[bk:])


def chunks(words):
    sents, cur = [], []
    for w in words:
        cur.append(w)
        if w[0][-1] in '.!?': sents.append(cur); cur = []
    if cur: sents.append(cur)
    out = []
    for se in sents:
        clauses, c = [], []
        for w in se:
            c.append(w)
            if w[0][-1] in ',:': clauses.append(c); c = []
        if c: clauses.append(c)
        acc = []
        for cl in clauses:
            if acc and clen(acc + cl) <= MAXC: acc = acc + cl; continue
            if acc: out += split_long(acc)
            acc = cl
        if acc: out += split_long(acc)
    # glue a very short subtitle to the one before it when it fits
    merged = []
    for c in out:
        if merged and ((len(c) <= 2 and merged[-1][-1][0][-1] not in '.!?') or clen(merged[-1]) <= 4) and clen(merged[-1] + c) <= MAXC: merged[-1] = merged[-1] + c
        else: merged.append(c)
    return merged


def esc(s): return html.escape(s.replace("'", '’'))


CAP, WID = [], 0
for s in SC:
    cs = chunks(s['words'])
    for k, c in enumerate(cs):
        a = c[0][1] - 0.05
        b = (cs[k + 1][0][1] - 0.05) if k + 1 < len(cs) else min(c[-1][2] + 0.5, s['end'])
        spans = []
        for w in c:
            WID += 1
            spans.append(f'<span id="w{WID}">{esc(w[0])}</span>')
            tl(f"tl.set('#w{WID}',{{color:'#ffd54a'}},{r(w[1])});tl.set('#w{WID}',{{color:'#ffffff'}},{r(max(w[2], w[1] + 0.12))});")
        CAP.append(f'<div id="cap{len(CAP) + 1}" class="cap clip" data-start="{r(a)}" data-duration="{r(b - a)}"><div class="cap-in">{" ".join(spans)}</div></div>')


# ---------- animation ----------
# scene crossfades
for s in SC:
    n, a, b = s['n'], s['start'], s['end']
    tl(f"tl.fromTo('#sc{n}',{{opacity:0}},{{opacity:1,duration:0.45,ease:'power1.out'}},{r(a)});")

# logo in and out
tl("tl.fromTo('#logo-in .lg',{opacity:1,scale:0.94},{opacity:1,scale:1,duration:1.4,ease:'power1.out'},0);")
tl(f"tl.to('#logo-in .lg',{{opacity:0,duration:0.35}},{r(LOGO - 0.4)});")
tl(f"tl.fromTo('#logo-out .lg',{{opacity:0,scale:0.9}},{{opacity:1,scale:1,duration:0.6,ease:'power2.out'}},{r(TOTAL - LOGO + 0.1)});")

# Karim: visible in scenes 1, 2, 4, 5, 6
first = True
for s in SC:
    n = s['n']
    if n in KPOS:
        x, y, sc = KPOS[n]
        if first:
            tl(f"tl.set('#kwrap',{{x:{x},y:{y},scale:{sc},opacity:0}},0);")
            tl(f"tl.fromTo('#kwrap',{{opacity:0,y:{y + 60}}},{{opacity:1,y:{y},duration:0.6,ease:'back.out(1.6)'}},{r(s['start'] + 0.1)});")
            first = False
        else:
            tl(f"tl.set('#kwrap',{{x:{x},y:{y + 60},scale:{sc}}},{r(s['start'])});")
            tl(f"tl.to('#kwrap',{{opacity:1,y:{y},duration:0.5,ease:'back.out(1.6)'}},{r(s['start'] + 0.15)});")
    else:
        tl(f"tl.to('#kwrap',{{opacity:0,duration:0.3}},{r(s['start'] - 0.05)});")
    nxt = SC[n] if n < len(SC) else None
    if n in KPOS and nxt and nxt['n'] not in KPOS:
        pass
    if n in KPOS and nxt and nxt['n'] in KPOS:
        tl(f"tl.to('#kwrap',{{opacity:0,duration:0.25}},{r(s['end'] - 0.25)});")
tl(f"tl.to('#kwrap',{{opacity:0,duration:0.3}},{r(SC[-1]['end'] - 0.3)});")

# Karim's mouth follows his words (scenes where he is on screen)
yawn_t = cue(4, 'tired')
for s in SC:
    if s['n'] not in KPOS: continue
    for w, a, b in s['words']:
        if s['n'] == 4 and yawn_t - 0.1 <= a: continue
        b = max(b - 0.04, a + 0.1)
        tl(f"tl.set('#k-mo',{{opacity:1}},{r(a)});tl.set('#k-mc',{{opacity:0}},{r(a)});tl.set('#k-mo',{{opacity:0}},{r(b)});tl.set('#k-mc',{{opacity:1}},{r(b)});")


def blink(sel, at):
    tl(f"tl.to('{sel}',{{scaleY:0.1,duration:0.07,transformOrigin:'50% 50%'}},{r(at)});tl.to('{sel}',{{scaleY:1,duration:0.09,transformOrigin:'50% 50%'}},{r(at + 0.1)});")


for s in SC:
    if s['n'] in KPOS:
        k = s['start'] + 0.9
        while k < s['end'] - 0.5:
            if not (s['n'] == 4 and yawn_t - 0.5 < k < yawn_t + 2.6):
                blink('#k-eyeL,#k-eyeR', k)
            k += 2.7 + (k * 7 % 1.3)

# gentle idle sway
tl(f"tl.fromTo('#k-all',{{rotation:-1.2,svgOrigin:'210 900'}},{{rotation:1.2,svgOrigin:'210 900',duration:1.6,ease:'sine.inOut',repeat:{int(TOTAL / 1.6) - 1},yoyo:true}},0);")


def wave(at, times=2):
    tl(f"tl.to('#k-armR',{{rotation:-150,svgOrigin:'290 385',duration:0.35,ease:'power2.out'}},{r(at)});")
    for k in range(times):
        tl(f"tl.to('#k-armR',{{rotation:-125,svgOrigin:'290 385',duration:0.18,ease:'sine.inOut'}},{r(at + 0.35 + k * 0.36)});")
        tl(f"tl.to('#k-armR',{{rotation:-155,svgOrigin:'290 385',duration:0.18,ease:'sine.inOut'}},{r(at + 0.53 + k * 0.36)});")
    tl(f"tl.to('#k-armR',{{rotation:0,svgOrigin:'290 385',duration:0.4,ease:'power2.inOut'}},{r(at + 0.4 + times * 0.36)});")


def point(at, hold, side='R', ang=-70):
    sel, org = ('#k-armR', '300 390') if side == 'R' else ('#k-armL', '130 385')
    tl(f"tl.to('{sel}',{{rotation:{ang},svgOrigin:'{org}',duration:0.35,ease:'power2.out'}},{r(at)});")
    tl(f"tl.to('{sel}',{{rotation:0,svgOrigin:'{org}',duration:0.4,ease:'power2.inOut'}},{r(at + hold)});")


S = {s['n']: s for s in SC}
# Scene 1
wave(cue(1, 'hi') - 0.1)
tl(f"tl.fromTo('#s1-title',{{opacity:0,y:-30}},{{opacity:1,y:0,duration:0.5,ease:'power2.out'}},{r(S[1]['start'] + 0.2)});")
tl(f"tl.to('#s1-title',{{opacity:0,y:-20,duration:0.4}},{r(cue(1, 'today'))});")
tl(f"tl.fromTo('#s1-school',{{y:40,opacity:0.0}},{{y:0,opacity:1,duration:0.7,ease:'power2.out'}},{r(S[1]['start'])});")
tl(f"tl.fromTo('#s1-badge',{{scale:0,transformOrigin:'50% 50%'}},{{scale:1,transformOrigin:'50% 50%',duration:0.5,ease:'back.out(2)'}},{r(cue(1, 'nineties') - 0.1)});")
tl(f"tl.fromTo('#s1-cloud',{{x:-60}},{{x:80,duration:{r(S[1]['end'] - S[1]['start'])},ease:'none'}},{r(S[1]['start'])});")
tl(f"tl.fromTo('#s1-flag',{{scaleX:1,svgOrigin:'1390 245'}},{{scaleX:0.8,svgOrigin:'1390 245',duration:0.5,ease:'sine.inOut',repeat:{int((S[1]['end'] - S[1]['start']) / 0.5) - 1},yoyo:true}},{r(S[1]['start'])});")
point(cue(1, 'big'), 1.6, 'L', 60)

# Scene 2
d2 = S[2]['end'] - S[2]['start']
tl(f"tl.fromTo('#s2-spin',{{x:{1440 - 240}}},{{x:{1440 - 240 - 1000},duration:{r(d2)},ease:'none'}},{r(S[2]['start'])});")
tl(f"tl.fromTo('#s2-label',{{scale:0,transformOrigin:'50% 50%'}},{{scale:1,transformOrigin:'50% 50%',duration:0.45,ease:'back.out(2)'}},{r(cue(2, 'geography') - 0.1)});")
tl(f"tl.set('#s2-map',{{opacity:0}},{r(S[2]['start'])});")
tl(f"tl.fromTo('#s2-map',{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.5,ease:'power2.out'}},{r(cue(2, 'maps') - 0.15)});")
tl(f"tl.set('#s2-pins .s2-pin',{{opacity:0}},{r(S[2]['start'])});")
tl(f"tl.fromTo('#s2-pins .s2-pin',{{opacity:0,scale:0,transformOrigin:'50% 100%'}},{{opacity:1,scale:1,transformOrigin:'50% 100%',duration:0.35,stagger:0.25,ease:'back.out(2)'}},{r(cue(2, 'every') - 0.1)});")
tl(f"tl.fromTo('#s2-star',{{scale:0,rotation:-90,transformOrigin:'50% 50%'}},{{scale:1,rotation:0,transformOrigin:'50% 50%',duration:0.5,ease:'back.out(2)'}},{r(cue(2, 'interesting') - 0.1)});")
point(cue(2, 'loved'), 1.8, 'R', -95)
point(cue(2, 'opinion'), 1.6, 'R', -95)

# Scene 3
s3 = S[3]
tl(f"tl.fromTo('#s3-bigmap',{{y:50,opacity:0}},{{y:90,opacity:1,duration:0.6,ease:'power2.out'}},{r(s3['start'] + 0.1)});")
tl(f"tl.fromTo('#s3-benali',{{x:1800}},{{x:1500,duration:0.6,ease:'power2.out'}},{r(cue(3, 'benali') - 0.3)});")
tl(f"tl.set('#s3-benali',{{x:1800}},{r(s3['start'])});")
tl(f"tl.set('#s3-plane',{{opacity:0}},{r(s3['start'])});")
planned = cue(3, 'planned')
fly = cue(3, 'world', 1, 'end') - planned + 0.8
tl(f"tl.fromTo('#s3-route',{{strokeDashoffset:1400,strokeDasharray:'1400 1400'}},{{strokeDashoffset:0,duration:{r(fly)},ease:'none'}},{r(planned)});")
tl(f"tl.set('#s3-route',{{strokeDasharray:'1400 1400',strokeDashoffset:1400}},{r(s3['start'])});")
tl(f"tl.set('#s3-plane',{{opacity:1}},{r(planned)});")
tl(f"tl.to('#s3-plane',{{motionPath:{{path:'#s3-route',align:'#s3-route',alignOrigin:[0.5,0.5],autoRotate:true}},duration:{r(fly)},ease:'none'}},{r(planned)});")
tl(f"tl.to('#s3-arm',{{rotation:12,transformOrigin:'100% 100%',duration:0.6,ease:'sine.inOut',repeat:5,yoyo:true}},{r(cue(3, 'brought'))});")
tl(f"tl.set('#s3-best',{{opacity:0}},{r(s3['start'])});")
tl(f"tl.fromTo('#s3-best',{{opacity:0,scale:0.6,transformOrigin:'50% 50%'}},{{opacity:1,scale:1,transformOrigin:'50% 50%',duration:0.45,ease:'back.out(2)'}},{r(cue(3, 'best') - 0.1)});")
tl(f"tl.set('#s3-strict,#s3-kind',{{opacity:0}},{r(s3['start'])});")
tl(f"tl.fromTo('#s3-strict',{{opacity:0,x:1290,y:250}},{{opacity:1,x:1290,y:220,duration:0.35,ease:'back.out(2)'}},{r(cue(3, 'strict') - 0.05)});")
tl(f"tl.fromTo('#s3-kind',{{opacity:0,x:1740,y:290}},{{opacity:1,x:1740,y:260,duration:0.35,ease:'back.out(2)'}},{r(cue(3, 'kind') - 0.05)});")
k = s3['start'] + 1.2
while k < s3['end'] - 0.4:
    blink('#s3-eyes', k); k += 3.1

# Scene 4
s4 = S[4]
six = cue(4, 'six')
tl(f"tl.set('#s4-h',{{rotation:195,svgOrigin:'560 430'}},{r(s4['start'])});tl.set('#s4-m',{{rotation:180,svgOrigin:'560 430'}},{r(s4['start'])});")
tl(f"tl.set('#s4-ring',{{opacity:0}},{r(s4['start'])});")
tl(f"tl.fromTo('#s4-ring',{{opacity:0}},{{opacity:1,duration:0.1}},{r(six)});")
tl(f"tl.fromTo('#s4-clock',{{rotation:-4,svgOrigin:'560 430'}},{{rotation:4,svgOrigin:'560 430',duration:0.07,ease:'none',repeat:23,yoyo:true}},{r(six)});")
tl(f"tl.to('#s4-ring',{{opacity:0,duration:0.2}},{r(six + 1.7)});")
eight = cue(4, 'eight')
tl(f"tl.set('#s4-eight',{{opacity:0}},{r(s4['start'])});")
tl(f"tl.to('#s4-eight',{{opacity:1,duration:0.3}},{r(eight - 0.1)});")
far = cue(4, 'far')
tl(f"tl.to('#s4-clock,#s4-eight',{{opacity:0,duration:0.4}},{r(far)});")
tl(f"tl.set('#s4-sky',{{opacity:0}},{r(s4['start'])});")
tl(f"tl.to('#s4-sky',{{opacity:1,duration:0.6}},{r(far)});")
busd = yawn_t - far - 0.3
tl(f"tl.fromTo('#s4-sun',{{y:260}},{{y:-20,duration:{r(busd + 1)},ease:'power1.out'}},{r(far)});")
tl(f"tl.fromTo('#s4-bus',{{x:-700}},{{x:1950,duration:{r(busd)},ease:'none'}},{r(far + 0.2)});")
tl(f"tl.fromTo('#s4-w1,#s4-w2',{{rotation:0,transformOrigin:'50% 50%'}},{{rotation:1440,transformOrigin:'50% 50%',duration:{r(busd)},ease:'none'}},{r(far + 0.2)});")
# Karim hides during the bus ride, then comes back yawning
tl(f"tl.to('#kwrap',{{opacity:0,duration:0.3}},{r(far)});")
tl(f"tl.to('#s4-sky',{{opacity:0,duration:0.5}},{r(yawn_t - 0.6)});")
tl(f"tl.set('#s4-class',{{opacity:0}},{r(s4['start'])});tl.to('#s4-class',{{opacity:1,duration:0.5}},{r(yawn_t - 0.6)});")
tl(f"tl.to('#kwrap',{{opacity:1,duration:0.4}},{r(yawn_t - 0.5)});")
tl(f"tl.set('#k-mc',{{opacity:0}},{r(yawn_t - 0.1)});tl.set('#k-my',{{opacity:1}},{r(yawn_t - 0.1)});")
tl(f"tl.to('#k-eyeL,#k-eyeR',{{scaleY:0.12,transformOrigin:'50% 50%',duration:0.2}},{r(yawn_t - 0.1)});")
tl(f"tl.to('#k-head',{{rotation:-6,svgOrigin:'210 330',duration:0.5,ease:'sine.inOut'}},{r(yawn_t - 0.1)});")
tl(f"tl.to('#k-armL',{{rotation:150,svgOrigin:'130 385',duration:0.5,ease:'power2.out'}},{r(yawn_t - 0.1)});")
yend = min(yawn_t + 2.2, s4['end'] - 0.4)
tl(f"tl.set('#k-my',{{opacity:0}},{r(yend)});tl.set('#k-mc',{{opacity:1}},{r(yend)});")
tl(f"tl.to('#k-eyeL,#k-eyeR',{{scaleY:1,transformOrigin:'50% 50%',duration:0.2}},{r(yend)});")
tl(f"tl.to('#k-head',{{rotation:0,svgOrigin:'210 330',duration:0.4}},{r(yend)});")
tl(f"tl.to('#k-armL',{{rotation:0,svgOrigin:'130 385',duration:0.4}},{r(yend)});")
tl(f"tl.set('#s4-zzz text',{{opacity:0}},{r(s4['start'])});")
tl(f"tl.fromTo('#s4-zzz text',{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3,stagger:0.25}},{r(yawn_t)});")
tl(f"tl.set('#kwrap',{{opacity:1}},{r(s4['start'] + 0.7)});")

# Scene 5
s5 = S[5]
nine = cue(5, 'nine')
tl(f"tl.set('#s5-h',{{rotation:240,svgOrigin:'470 420'}},{r(s5['start'])});tl.set('#s5-m',{{rotation:0,svgOrigin:'470 420'}},{r(s5['start'])});")
tl(f"tl.to('#s5-h',{{rotation:270,svgOrigin:'470 420',duration:1.2,ease:'power2.inOut'}},{r(nine - 0.6)});")
tl(f"tl.to('#s5-m',{{rotation:360,svgOrigin:'470 420',duration:1.2,ease:'power2.inOut'}},{r(nine - 0.6)});")
tl(f"tl.set('#s5-nine',{{opacity:0}},{r(s5['start'])});")
tl(f"tl.fromTo('#s5-nine',{{opacity:0,scale:0.5,transformOrigin:'50% 50%'}},{{opacity:1,scale:1,transformOrigin:'50% 50%',duration:0.4,ease:'back.out(2)'}},{r(nine + 0.5)});")
stu = cue(5, 'students')
tl(f"tl.set('#s5-kids,#s5-zz',{{opacity:0}},{r(s5['start'])});")
tl(f"tl.fromTo('#s5-kids',{{opacity:0,y:120}},{{opacity:1,y:0,duration:0.5,ease:'back.out(1.6)'}},{r(stu - 0.2)});")
for j, kidid in enumerate(('#s5-k1', '#s5-k2', '#s5-k3')):
    tl(f"tl.to('{kidid}',{{y:'-=26',duration:0.3,ease:'sine.out',repeat:5,yoyo:true}},{r(stu + 0.4 + j * 0.15)});")
tl(f"tl.fromTo('#s5-zz',{{opacity:0,y:360}},{{opacity:1,y:330,duration:0.4}},{r(cue(5, 'sleep') - 0.1)});")
point(cue(5, 'change'), 1.4, 'L', 50)

# Scene 6
s6 = S[6]
tl(f"tl.fromTo('#s6-what',{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.45,ease:'power2.out'}},{r(cue(6, 'what') - 0.1)});")
tl(f"tl.fromTo('#s6-q',{{opacity:0,scale:0.92}},{{opacity:1,scale:1,duration:0.5,ease:'back.out(1.6)'}},{r(cue(6, 'who') - 0.1)});")
tl(f"tl.fromTo('#s6-wb',{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.45,ease:'power2.out'}},{r(cue(6, 'tell') - 0.1)});")
wave(cue(6, 'see') - 0.15, 2)

body = ''.join(f'<div id="sc{s["n"]}" class="scene clip" data-start="{r(s["start"])}" data-duration="{r(s["end"] - s["start"])}">{SCENES[s["n"]]()}</div>' for s in SC)
audio = ''.join(f'<audio id="vo{s["n"]}" class="clip" src="voice/scene{s["n"]}.mp3" data-start="{r(s["vstart"])}" data-duration="{r(s["vdur"])}" data-volume="2.8"></audio>'
                for s in SC if s['mp3'])
MUSIC = os.path.exists(os.path.join(HERE, 'voice', 'music.mp3'))
if MUSIC:
    audio += f'<audio id="music" class="clip" src="voice/music.mp3" data-start="0" data-duration="{r(TOTAL)}" data-volume="0.09" data-fade-in="1.5" data-fade-out="2.5"></audio>'

logo = ('<img class="lg" src="assets/eh-logo.png" alt="English Hills">' if os.path.exists(os.path.join(HERE, 'assets', 'eh-logo.png'))
        else '<div class="lg lg-text">English <b>Hills</b></div>')

page = f'''<!doctype html>
<html lang="en" data-resolution="landscape">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=1920, height=1080">
<!-- Generated by build.py. Edit build.py, not this file. -->
<script src="assets/vendor/gsap.min.js"></script>
<script src="assets/vendor/MotionPathPlugin.min.js"></script>
<style>
@font-face{{font-family:'Inter';font-weight:100 900;src:url(assets/fonts/inter.woff2) format('woff2')}}
@font-face{{font-family:'Spectral';font-weight:600;src:url(assets/fonts/spectral-600.woff2) format('woff2')}}
@font-face{{font-family:'Spectral';font-weight:700;src:url(assets/fonts/spectral-700.woff2) format('woff2')}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1920px;height:1080px;overflow:hidden;background:#fff}}
#root{{position:relative;width:1920px;height:1080px;overflow:hidden;font-family:Inter,sans-serif;color:{INK}}}
.clip{{position:absolute;inset:0}}
.scene{{position:absolute;inset:0;overflow:hidden}}
.scene svg{{position:absolute;left:0;top:0}}
#kwrap{{position:absolute;left:0;top:0;width:420px;height:900px;transform-origin:0 0;z-index:5}}
.logo{{display:flex;align-items:center;justify-content:center;background:#fff;z-index:20}}
.lg{{width:820px;height:auto}}
.lg-text{{font-family:Spectral,serif;font-size:120px;font-weight:700;color:{ACC}}}.lg-text b{{color:{INK}}}
.title-card{{position:absolute;left:90px;top:80px;background:#fff;border:4px solid {ACC};border-radius:28px;padding:26px 40px 30px}}
.tc-k{{font-size:28px;font-weight:700;color:{ACC};letter-spacing:3px;text-transform:uppercase}}
.tc-t{{font-family:Spectral,serif;font-size:88px;font-weight:700;line-height:1.05;margin-top:6px}}
.tc-s{{font-size:38px;font-weight:600;color:#5b6070;margin-top:6px}}
.s6-what{{position:absolute;left:140px;top:110px;font-size:56px;font-weight:800;color:{ACC}}}
.s6-q{{position:absolute;left:120px;top:210px;width:1400px;font-family:Spectral,serif;font-size:100px;font-weight:700;line-height:1.08}}
.s6-q .hl{{background:linear-gradient(transparent 58%,#ffd54a 58%)}}
.s6-wb{{position:absolute;left:140px;top:600px;font-size:54px;font-weight:700;background:{ACC};color:#fff;border-radius:60px;padding:22px 44px}}
.wb-ico{{display:inline-block;margin-right:10px}}
.cap{{z-index:30;display:flex;align-items:flex-end;justify-content:center;pointer-events:none}}
.cap-in{{margin-bottom:36px;max-width:1700px;background:rgba(13,14,24,.92);color:#fff;font-size:58px;font-weight:700;line-height:1.25;
  padding:18px 40px 22px;border-radius:22px;text-align:center;letter-spacing:.2px}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{r(TOTAL)}" data-width="1920" data-height="1080">
<div id="logo-in" class="logo clip" data-start="0" data-duration="{LOGO}">{logo}</div>
{body}
<div id="kwrap" class="clip" data-start="{r(SC[0]['start'])}" data-duration="{r(SC[-1]['end'] - SC[0]['start'])}">{KARIM}</div>
{''.join(CAP)}
<div id="logo-out" class="logo clip" data-start="{r(TOTAL - LOGO)}" data-duration="{LOGO}">{logo}</div>
{audio}
</div>
<script>
gsap.registerPlugin(MotionPathPlugin);
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(TL)}
tl.set({{}}, {{}}, {r(TOTAL)});
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
'''
open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8').write(page)
json.dump({'total': r(TOTAL), 'fake': FAKE, 'music': MUSIC,
           'scenes': [{'n': s['n'], 'start': r(s['start']), 'end': r(s['end']), 'voice': r(s['vstart'])} for s in SC]},
          open(os.path.join(HERE, 'timing.json'), 'w'), indent=1)
if os.environ.get('CUES'):
    print('stills:', [r(x) for x in (cue(1, 'nineties', at='end') + 0.8, cue(2, 'interesting', at='end') + 0.5, cue(3, 'kind', at='end') + 0.4, yawn_t + 1.0, cue(5, 'more', at='end') + 0.6, S[6]['end'] - 1.0)])
print(f'index.html written: {TOTAL:.1f} s, {len(CAP)} subtitles' + (' (FAKE timing: no voice yet)' if FAKE else '') + ('' if MUSIC else ', no music file'))
for s in SC: print(f"  scene {s['n']}: {s['start']:.1f}-{s['end']:.1f} s")
