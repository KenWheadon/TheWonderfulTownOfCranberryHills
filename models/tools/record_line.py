#!/usr/bin/env python3
"""Record one new line with Kokoro, for the films that keep their voices in vo/ and lip sync in words.json.

    python models/tools/record_line.py workspace/new-film v1 "Tree-ripened. So there's a tree." --character "Shrimp Detective"
    python models/tools/record_line.py workspace/new-film v2 "Halt!" --voice am_puck+bm_fable --speed .85 --pitch -1

--character takes the voice from models/voices-kokoro.json. Two voices with a + are an even blend of both.
--pitch plays the recording faster or slower, which also makes the speaker sound smaller or bigger. --lift raises only
the voice, for characters who shout or squeak. Anything you give beside --character replaces that setting.
A character can also have a tone: [Hz, dB] points that make the voice duller or brighter.
Writes vo/v1.mp3 and adds the line to film/words.json. Kokoro is free and runs on your own computer: no account, no key.

Characters who had an ElevenLabs voice (models/voices.json) use it again when ElevenLabs is connected and has credits:

    python models/tools/record_line.py --elevenlabs-check "Detective Shrimp" "Tree-ripened. So there's a tree."
    python models/tools/record_line.py workspace/new-film v1 "Tree-ripened. So there's a tree." --character "Detective Shrimp" --elevenlabs

The key is read from ELEVENLABS_API_KEY. --elevenlabs-check says whether that character can be recorded with ElevenLabs
now (a voice id, a key, and enough credits left for the text) and exits 0 if so, 1 if not; then use Kokoro.
The first run downloads its model (about 350 MB) to workspace/avatar-assets, which setup_avatar_film.py uses too.

Needs ffmpeg, and `pip install kokoro-onnx soundfile numpy pyworld`. The avatar films record all their lines with their own voices.py.
"""
import argparse, json, os, re, subprocess, sys
import numpy as np
from setup_avatar_film import KOKORO, M, fetch

CAST = f'{M}/voices-kokoro.json'; ELEVEN = f'{M}/voices.json'; API = 'https://api.elevenlabs.io/v1'

def eleven(path, body=None):
    import urllib.request
    key = os.environ.get('ELEVENLABS_API_KEY')
    if not key: raise RuntimeError('ELEVENLABS_API_KEY is not set')
    q = urllib.request.Request(API + path, data=None if body is None else json.dumps(body).encode(), headers={'xi-api-key': key, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(q, timeout=120) as r: return json.load(r)

def eleven_ready(character, text):
    """(voice id, None) when this character can be recorded with ElevenLabs now, else (None, the reason)"""
    v = next((x for x in json.load(open(ELEVEN)) if x['character'] == character), None)
    if not v or not v.get('id'): return None, f'{character} has no ElevenLabs voice in {ELEVEN}'
    try: sub = eleven('/user/subscription')
    except Exception as e: return None, f'ElevenLabs is not reachable: {e}'
    left = sub.get('character_limit', 0) - sub.get('character_count', 0)
    if left < len(text): return None, f'ElevenLabs has {left} characters of credit left, the line needs {len(text)}'
    return v['id'], None

def sentences(text): return re.findall(r'\S.*?(?:(?<!\bMr)(?<!\bMs)(?<!\bDr)(?<!\bMrs)[.!?]+(?=\s|$)|$)', text)

def record_eleven(voice_id, text, model, mp3):
    """one request; the word timings come from ElevenLabs' character alignment"""
    import base64
    r = eleven(f'/text-to-speech/{voice_id}/with-timestamps', {'text': text, 'model_id': model})
    os.makedirs(os.path.dirname(mp3), exist_ok=True); open(mp3, 'wb').write(base64.b64decode(r['audio_base64']))
    al = r.get('alignment') or r.get('normalized_alignment'); st, en = al['character_start_times_seconds'], al['character_end_times_seconds']
    times = []; i = 0
    for s in sentences(text):
        j = text.index(s, i); k = j + len(s) - 1; i = k + 1; j, k = min(j, len(st) - 1), min(k, len(en) - 1)
        times.append([round(st[j], 2), round(en[k], 2), re.sub('[^a-z ]', '', s.lower().replace('-', ' ')).strip()])
    return times

def lifted(v, sr, semitones):
    import pyworld
    v = v.astype(np.float64); f, t = pyworld.harvest(v, sr)
    return pyworld.synthesize(f * 2 ** (semitones / 12), pyworld.cheaptrick(v, f, t, sr), pyworld.d4c(v, f, t, sr), sr)

def toned(v, sr, points):
    f = np.fft.rfftfreq(len(v), 1 / sr); hz, db = zip(*points)
    return np.fft.irfft(np.fft.rfft(v) * 10 ** (np.interp(f, hz, db) / 20), len(v))

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('film', help='working folder made by setup_film.py'); a.add_argument('name', help='name of the line, such as v1'); a.add_argument('text')
    a.add_argument('--character', help='name in voices-kokoro.json'); a.add_argument('--voice', help='Kokoro voice, or two with a +'); a.add_argument('--speed', type=float)
    a.add_argument('--pitch', type=float, help='semitones up or down'); a.add_argument('--lift', type=float, help='semitones up, same size of speaker'); a.add_argument('--pause', type=float, default=.35, help='seconds between sentences')
    a.add_argument('--code', default='film', help='code folder, only some older films call it something else, such as bowl')
    a.add_argument('--assets', default='workspace/avatar-assets'); a.add_argument('--redo', action='store_true', help='replace a recording that exists')
    a.add_argument('--elevenlabs', action='store_true', help="record with the character's ElevenLabs voice; stops if it cannot")
    a.add_argument('--model', default='eleven_v4', help='ElevenLabs model')
    if len(sys.argv) > 1 and sys.argv[1] == '--elevenlabs-check':
        if len(sys.argv) != 4: sys.exit('--elevenlabs-check CHARACTER "TEXT"')
        vid, why = eleven_ready(sys.argv[2], sys.argv[3]); print(f'ElevenLabs ready: voice {vid}' if vid else f'Use Kokoro: {why}'); sys.exit(0 if vid else 1)
    a = a.parse_args(); cast = json.load(open(CAST)); c = {}
    if a.elevenlabs:
        if not a.character: sys.exit('--elevenlabs needs --character, the name in voices.json')
        code = f'{a.film}/{a.code}'; words = f'{code}/words.json'; mp3 = f'{a.film}/vo/{a.name}.mp3'
        if not os.path.isdir(code): sys.exit(f'There is no folder {code}.')
        if os.path.exists(mp3) and not a.redo: sys.exit(f'{mp3} exists. Use another name, or --redo to replace it.')
        vid, why = eleven_ready(a.character, a.text)
        if not vid: sys.exit(f'Not recorded: {why}. Record it with Kokoro instead.')
        times = record_eleven(vid, a.text, a.model, mp3)
        W = json.load(open(words)) if os.path.exists(words) else {}
        W[a.name] = times; json.dump(W, open(words, 'w')); print(mp3, 'ElevenLabs', times); return
    if a.character:
        c = cast.get(a.character) or sys.exit(f'{a.character} is not in {CAST}. It has: ' + ', '.join(cast))
    elif not a.voice: sys.exit('Give --character or --voice.')
    voice, speed, pitch, lift = (c.get(n, d) if getattr(a, n) is None else getattr(a, n) for n, d in (('voice', None), ('speed', 1.), ('pitch', 0.), ('lift', 0.)))
    code = f'{a.film}/{a.code}'; words = f'{code}/words.json'; mp3 = f'{a.film}/vo/{a.name}.mp3'
    if not os.path.isdir(code): sys.exit(f'There is no folder {code}. Make the working folder with setup_film.py, or name its code folder with --code.')
    if os.path.exists(mp3) and not a.redo: sys.exit(f'{mp3} exists. Use another name, or --redo to replace it.')
    for n in ('kokoro-v1.0.onnx', 'voices-v1.0.bin'): fetch(f'{a.assets}/{n}', KOKORO + n)
    from kokoro_onnx import Kokoro
    k = Kokoro(f'{a.assets}/kokoro-v1.0.onnx', f'{a.assets}/voices-v1.0.bin')
    names = voice.split('+'); style = sum(k.get_voice_style(n) for n in names) / len(names)
    lang = 'en-gb' if voice[0] == 'b' else 'en-us'; r = 2 ** (pitch / 12); parts = []; times = []; at = .05
    # one sentence at a time, so that the start and end of each are known exactly for the lips
    for s in sentences(a.text):
        v, sr = k.create(s, voice=style, speed=min(max(speed / r, .5), 2.), lang=lang); v = np.asarray(v).squeeze()
        v = np.interp(np.arange(int(len(v) / r)) * r, np.arange(len(v)), v)                      # pitch, by playing it faster or slower
        if lift: v = lifted(v, sr, lift)
        on = np.where(abs(v) > .01)[0]; v = v[on[0]:on[-1] + 1]; d = len(v) / sr
        v = v / np.sqrt((v[abs(v) > .03] ** 2).mean())                                           # every sentence as loud
        parts += [np.zeros(int((a.pause if times else at) * sr)), v]; at += a.pause if times else 0
        times.append([round(at, 2), round(at + d, 2), re.sub('[^a-z ]', '', s.lower().replace('-', ' ')).strip()]); at += d
    v = np.concatenate(parts + [np.zeros(int(.1 * sr))])
    if c.get('tone') and a.voice is None: v = toned(v, sr, c['tone'])
    v = v / abs(v).max() * .8
    os.makedirs(os.path.dirname(mp3), exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-q:a', '2', mp3], input=v.astype('<f4').tobytes(), check=True)
    W = json.load(open(words)) if os.path.exists(words) else {}
    W[a.name] = times; json.dump(W, open(words, 'w'))
    print(mp3, f'{len(v) / sr:.2f} s', times)

if __name__ == '__main__': main()
