#!/usr/bin/env python3
"""Make the console's listening recordings with ElevenLabs.

Reads tools/audio_tracks.json and writes one mp3 per script line (or item) to
console/audio/<id>-<NN>.mp3. ['Pause', seconds, label] lines get no file (the
console waits). Files that already exist are skipped, so a re-run only pays for
new lines; delete a track's files (or use a new --out) to re-record it. Needs only Python 3 (no packages).

  python3 tools/make_audio.py --key-file ~/ielts-course/.elevenlabs-key [--only a1] [--out DIR]

The key can also come from the ELEVENLABS_API_KEY environment variable.
Never commit the key.
"""
import argparse, json, os, sys, time, urllib.request, urllib.error

API = 'https://api.elevenlabs.io/v1'
MODEL = 'eleven_v4'  # ElevenLabs v4: the most natural; no speed setting
HERE = os.path.dirname(os.path.abspath(__file__))


def call(key, path, body=None, soft=False):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode() if body else None,
                                 headers={'xi-api-key': key, 'Content-Type': 'application/json', 'Accept': 'audio/mpeg' if body else 'application/json'})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            msg = e.read().decode('utf-8', 'replace')[:300]
            if e.code in (429, 500, 502, 503) and attempt < 3:
                time.sleep(3 * (attempt + 1)); continue
            if soft and e.code in (400, 422):
                print(f'  (retrying without context: {msg[:120]})'); return None
            sys.exit(f'ElevenLabs said {e.code} for {path}: {msg}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--key-file')
    ap.add_argument('--only', help='comma-separated track ids, e.g. a1,a3')
    ap.add_argument('--out', default=os.path.join(HERE, '..', 'console', 'audio'))
    ap.add_argument('--tracks', default=os.path.join(HERE, 'audio_tracks.json'))
    a = ap.parse_args()
    key = os.environ.get('ELEVENLABS_API_KEY', '')
    if a.key_file:
        key = open(os.path.expanduser(a.key_file)).read().strip()
    if not key:
        sys.exit('No key: pass --key-file or set ELEVENLABS_API_KEY.')
    tracks = json.load(open(a.tracks, encoding='utf-8'))
    if a.only:
        want = set(a.only.split(','))
        tracks = [t for t in tracks if t['id'] in want]
    voices = {v['name'].split(' ')[0].split('-')[0].strip(): v['voice_id'] for v in json.loads(call(key, '/voices'))['voices']}
    os.makedirs(a.out, exist_ok=True)
    made = 0
    for t in tracks:
        if 'lines' in t:
            seq = [None if l[0] == 'Pause' else (t['voices'].get(l[0]) or t['voices'].get('*'), l[1]) for l in t['lines']]
        else:
            seq = [(t['voices']['*'], text) for text in t['items']]
        for k, item in enumerate(seq):
            if item is None:
                continue
            vname, text = item
            if vname not in voices:
                sys.exit(f'Voice "{vname}" is not in this ElevenLabs account. Available: {", ".join(sorted(voices))}')
            path = os.path.join(a.out, f"{t['id']}-{k:02d}.mp3")
            if os.path.exists(path) and os.path.getsize(path) > 1000:
                continue
            body = {'text': text, 'model_id': MODEL, 'voice_settings': {'stability': 0.5, 'similarity_boost': 0.75}}
            if 'lines' in t:  # neighbouring lines keep the conversation's flow natural (max 100 characters each)
                prev = next((x for x in reversed(seq[:k]) if x), None)
                nxt = next((x for x in seq[k + 1:] if x), None)
                if prev: body['previous_text'] = prev[1][-100:]
                if nxt: body['next_text'] = nxt[1][:100]
            url = f"/text-to-speech/{voices[vname]}?output_format=mp3_44100_128"
            audio = call(key, url, body, soft=True)
            if audio is None:  # the model refused the context fields: try without them
                body.pop('previous_text', None); body.pop('next_text', None)
                audio = call(key, url, body)
            open(path, 'wb').write(audio)
            made += 1
            print(f"{t['id']} {k:02d} {vname}: {len(audio) // 1024} KB")
    print(f'Done: {made} new file(s) in {os.path.abspath(a.out)}')
    print('Next: python3 tools/workbook_audio.py (copies the recordings into her workbook), then update REC in the console.')


if __name__ == '__main__':
    main()
