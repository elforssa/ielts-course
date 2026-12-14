#!/usr/bin/env python3
"""Record Mr Karim's six lines with Maroine's ElevenLabs voice "Mar", with word timings.

Writes scene1.mp3 + scene1.json ... scene6.mp3 + scene6.json next to this file
(the JSON is the character alignment from the with-timestamps endpoint), and
music.mp3 (a quiet background bed) if the account can make music.
Files that already exist are skipped: to redo one line, move its mp3/json away first.
Needs only Python 3. Never commit the key.

  python3 tools/video/h1-mr-karim/voice/make_vo.py --key-file ~/ielts-course/.elevenlabs-key
"""
import argparse, base64, json, os, sys, time, urllib.request, urllib.error

API = 'https://api.elevenlabs.io/v1'
VOICE = 'baGazvgV6kDNveyu5KRa'   # "Mar" (same as the EH presenter ads)
MODEL = 'eleven_v4'
SETTINGS = {'stability': 0.45, 'similarity_boost': 0.85, 'style': 0.2,
            'use_speaker_boost': True, 'speed': 0.9}  # a little slower than the ads (1.0) for a B1 learner
HERE = os.path.dirname(os.path.abspath(__file__))


def read_key(path):
    raw = open(os.path.expanduser(path)).read()
    for line in raw.splitlines():
        line = line.strip()
        if line.startswith('ELEVENLABS_API_KEY'):
            return line.split('=', 1)[1].strip().strip('"\'')
    return raw.strip()


def post(key, path, body, accept='application/json'):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode(),
                                 headers={'xi-api-key': key, 'Content-Type': 'application/json', 'Accept': accept})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                return r.read(), None
        except urllib.error.HTTPError as e:
            msg = e.read().decode('utf-8', 'replace')[:300]
            if e.code in (429, 500, 502, 503) and attempt < 3:
                time.sleep(4 * (attempt + 1)); continue
            return None, f'{e.code}: {msg}'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--key-file', default='~/ielts-course/.elevenlabs-key')
    ap.add_argument('--no-music', action='store_true')
    a = ap.parse_args()
    key = os.environ.get('ELEVENLABS_API_KEY') or read_key(a.key_file)
    lines = json.load(open(os.path.join(HERE, 'script.json'), encoding='utf-8'))
    for i, text in enumerate(lines, 1):
        mp3, js = (os.path.join(HERE, f'scene{i}.{x}') for x in ('mp3', 'json'))
        if os.path.exists(mp3) and os.path.getsize(mp3) > 1000:
            print(f'scene{i}: already there'); continue
        body = {'text': text, 'model_id': MODEL, 'language_code': 'en', 'voice_settings': dict(SETTINGS)}
        if i > 1: body['previous_text'] = lines[i - 2][-200:]
        if i < len(lines): body['next_text'] = lines[i][:200]
        path = f'/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128'
        out, err = post(key, path, body)
        if out is None:  # some models refuse a field: drop the context, then the speed
            print(f'  retrying scene{i} without context ({err[:100]})')
            body.pop('previous_text', None); body.pop('next_text', None)
            out, err = post(key, path, body)
        if out is None:
            print(f'  retrying scene{i} without speed ({err[:100]})')
            body['voice_settings'].pop('speed', None)
            out, err = post(key, path, body)
        if out is None:
            sys.exit(f'ElevenLabs refused scene{i}: {err}')
        d = json.loads(out)
        open(mp3, 'wb').write(base64.b64decode(d['audio_base64']))
        json.dump({'text': text, 'settings': body['voice_settings'], 'alignment': d.get('normalized_alignment') or d.get('alignment'),
                   'raw_alignment': d.get('alignment')}, open(js, 'w'), ensure_ascii=False)
        print(f'scene{i}: ok ({len(text)} characters)')
    music = os.path.join(HERE, 'music.mp3')
    if not a.no_music and not os.path.exists(music):
        body = {'prompt': 'Gentle, warm, light acoustic background music for a friendly school video for teenagers. '
                          'Soft ukulele and piano, light percussion, calm and positive, 92 bpm, no vocals, steady, no big drops.',
                'music_length_ms': 120000}
        out, err = post(key, '/music?output_format=mp3_44100_128', body, accept='audio/mpeg')
        if out:
            open(music, 'wb').write(out); print('music: ok')
        else:
            print(f'music: not made ({err[:160]}); the video will use its own quiet music')
    print('Done.')


if __name__ == '__main__':
    main()
