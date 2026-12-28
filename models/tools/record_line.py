#!/usr/bin/env python3
"""Record one new line with Kokoro, for the films that keep their voices in vo/ and lip sync in words.json.

    python models/tools/record_line.py workspace/new-film v1 "Tree-ripened. So there's a tree." --character "Detective Shrimp"
    python models/tools/record_line.py workspace/new-film v2 "Halt!" --voice am_puck+bm_fable --speed .85 --pitch -1

--character takes the voice from models/voices-kokoro.json. Two voices with a + are an even blend of both.
--pitch plays the recording faster or slower, which also makes the speaker sound smaller or bigger. --lift raises only
the voice, for characters who shout or squeak. Anything you give beside --character replaces that setting.
A character can also have a tone: [Hz, dB] points that make the voice duller or brighter.
Writes vo/v1.mp3 and adds the line to film/words.json. Kokoro is free and runs on your own computer: no account, no key.
The first run downloads its model (about 350 MB) to workspace/avatar-assets, which setup_avatar_film.py uses too.

Needs ffmpeg, and `pip install kokoro-onnx soundfile numpy pyworld`. The avatar films record all their lines with their own voices.py.
"""
import argparse, json, os, re, subprocess, sys
import numpy as np
from setup_avatar_film import KOKORO, M, fetch

CAST = f'{M}/voices-kokoro.json'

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
    a = a.parse_args(); cast = json.load(open(CAST)); c = {}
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
    for s in re.findall(r'\S.*?(?:(?<!\bMr)(?<!\bMs)(?<!\bDr)(?<!\bMrs)[.!?]+(?=\s|$)|$)', a.text):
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
