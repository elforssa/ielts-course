#!/usr/bin/env python3
"""Put the lesson recordings in her workbook, so she can replay and shadow them at home.

Copies the recorded mp3s from console/audio to workbook/audio and rewrites the LISTEN
block in workbook/index.html (between /* LISTEN:BEGIN */ and /* LISTEN:END */) from
tools/audio_tracks.json. Only tracks in HOME below are copied, and only once their mp3s
exist. Run it after tools/make_audio.py, then run the checks:

  python3 tools/workbook_audio.py
"""
import json, os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
SRC = os.path.join(ROOT, 'console', 'audio')
DST = os.path.join(ROOT, 'workbook', 'audio')
PAGE = os.path.join(ROOT, 'workbook', 'index.html')

# id: (lesson, the workbook step it belongs to (its <h4> text), title she sees[, homework id])
# A track with a homework id is played inside that homework task, and Listen again links back to it.
HOME = {
    'a1': (1, 'Listening: Riverside Sports Centre', 'Riverside Sports Centre (a phone call)'),
    'a3d': (4, 'Race: numbers and words', 'Dictation: names, numbers and times'),
    'a3': (4, 'Listen once: Greenfield College', 'Greenfield College (a phone call)'),
    'h4': (4, '', 'Parkview Community Centre (homework)', 'w2-listen'),
    'a8': (8, 'Part 2: your note grid', 'My laptop (a short talk)'),
    'a7d': (8, 'Exercise 1: Spot the distractor', 'Spot the distractor (4 short dialogues)'),
    'a7': (8, 'Exercise 2: Riverside Digital Library', 'Riverside Digital Library (a guide)'),
    'a7m': (8, 'Extra: label the map', 'The library map (a guide)'),
}


def main():
    tracks = {t['id']: t for t in json.load(open(os.path.join(HERE, 'audio_tracks.json'), encoding='utf-8'))}
    os.makedirs(DST, exist_ok=True)
    out = []
    for tid, (lesson, step, title, *task) in HOME.items():
        t = tracks[tid]
        if 'lines' in t:
            segs = [[k, l[0] if l[0] not in ('Model', 'Guide') else '', l[1]] for k, l in enumerate(t['lines']) if l[0] != 'Pause']
        else:
            segs = [[k, '', text] for k, text in enumerate(t['items'])]
        files = [os.path.join(SRC, f'{tid}-{k:02d}.mp3') for k, _, _ in segs]
        if not all(os.path.exists(f) for f in files):
            print(f'{tid}: not recorded yet, skipped')
            continue
        for f in files:
            shutil.copy2(f, DST)
        out.append(dict({'id': tid, 'lesson': lesson, 'step': step, 'title': title, 'segs': segs}, **({'task': task[0]} if task else {})))
        print(f'{tid}: {len(files)} files')
    block = '/* LISTEN:BEGIN (made by tools/workbook_audio.py; do not edit by hand) */\nconst LISTEN = ' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n/* LISTEN:END */'
    page = open(PAGE, encoding='utf-8').read()
    new, n = re.subn(r'/\* LISTEN:BEGIN.*?/\* LISTEN:END \*/', lambda m: block, page, flags=re.S)
    if n != 1:
        raise SystemExit('LISTEN block not found in workbook/index.html')
    open(PAGE, 'w', encoding='utf-8').write(new)
    print(f'workbook: {len(out)} recordings')


if __name__ == '__main__':
    main()
