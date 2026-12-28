#!/usr/bin/env python3
"""Record one new line with Kokoro, for the films that keep their voices in vo/ and lip sync in words.json.

    python models/tools/record_line.py workspace/new-film v1 "Tree-ripened. So there's a tree." --voice bm_george --speed .85 --pitch -1

Writes vo/v1.mp3 and adds the line to film/words.json. Kokoro is free and runs on your own computer: no account, no key.
The first run downloads its model (about 350 MB) to workspace/avatar-assets, which setup_avatar_film.py uses too.

Needs ffmpeg, and `pip install kokoro-onnx soundfile numpy`. The avatar films record all their lines with their own voices.py.
"""
import argparse, json, os, re, subprocess, sys
import numpy as np
from setup_avatar_film import KOKORO, fetch

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('film', help='working folder made by setup_film.py'); a.add_argument('name', help='name of the line, such as v1'); a.add_argument('text')
    a.add_argument('--voice', required=True, help='Kokoro voice, see VOICES.md'); a.add_argument('--speed', type=float, default=1.)
    a.add_argument('--pitch', type=float, default=0., help='semitones up or down'); a.add_argument('--pause', type=float, default=.35, help='seconds between sentences')
    a.add_argument('--code', default='film', help='code folder, only some older films call it something else, such as bowl')
    a.add_argument('--assets', default='workspace/avatar-assets'); a.add_argument('--redo', action='store_true', help='replace a recording that exists')
    a = a.parse_args()
    code = f'{a.film}/{a.code}'; words = f'{code}/words.json'; mp3 = f'{a.film}/vo/{a.name}.mp3'
    if not os.path.isdir(code): sys.exit(f'There is no folder {code}. Make the working folder with setup_film.py, or name its code folder with --code.')
    if os.path.exists(mp3) and not a.redo: sys.exit(f'{mp3} exists. Use another name, or --redo to replace it.')
    for n in ('kokoro-v1.0.onnx', 'voices-v1.0.bin'): fetch(f'{a.assets}/{n}', KOKORO + n)
    from kokoro_onnx import Kokoro
    k = Kokoro(f'{a.assets}/kokoro-v1.0.onnx', f'{a.assets}/voices-v1.0.bin')
    lang = 'en-gb' if a.voice[0] == 'b' else 'en-us'; r = 2 ** (a.pitch / 12); parts = []; times = []; at = .05
    # one sentence at a time, so that the start and end of each are known exactly for the lips
    for s in re.findall(r'\S.*?(?:(?<!\bMr)(?<!\bMs)(?<!\bDr)(?<!\bMrs)[.!?]+(?=\s|$)|$)', a.text):
        v, sr = k.create(s, voice=a.voice, speed=a.speed / r, lang=lang); v = np.asarray(v).squeeze()
        v = np.interp(np.arange(int(len(v) / r)) * r, np.arange(len(v)), v)                      # pitch, by playing it faster or slower
        on = np.where(abs(v) > .01)[0]; v = v[on[0]:on[-1] + 1]; d = len(v) / sr
        parts += [np.zeros(int((a.pause if times else at) * sr)), v]; at += a.pause if times else 0
        times.append([round(at, 2), round(at + d, 2), re.sub('[^a-z ]', '', s.lower().replace('-', ' ')).strip()]); at += d
    v = np.concatenate(parts + [np.zeros(int(.1 * sr))]); v = v / abs(v).max() * .8
    os.makedirs(os.path.dirname(mp3), exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-q:a', '2', mp3], input=v.astype('<f4').tobytes(), check=True)
    W = json.load(open(words)) if os.path.exists(words) else {}
    W[a.name] = times; json.dump(W, open(words, 'w'))
    print(mp3, f'{len(v) / sr:.2f} s', times)

if __name__ == '__main__': main()
