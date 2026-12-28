#!/usr/bin/env python3
"""Build a ready-to-render working folder for one film.

    python models/tools/setup_film.py al-dente                 # makes ./workspace/al-dente
    python models/tools/setup_film.py al-dente --to D:/films/x # or anywhere else
    python models/tools/setup_film.py --list

What it does, in order:
 1. copies the film's code, voices and pictures from models/films/<film>/
 2. adds the files several films share (models/assets) and the people and furniture kit (models/kit)
 3. rewrites the `~/w` paths in the code so they point at the new folder
 4. downloads the film's Poly Haven assets (CC0) and CMU motion capture clips it names
 5. writes inaudible stand-ins for the sound effects, which are not in this repository (see SOUNDS.md)

Needs only the Python standard library. Rendering then needs Python 3.13 with
`pip install bpy==5.3.1 numpy scipy pillow`, and ffmpeg for sound and video.
Run it again at any time: finished downloads and your own sound effects are kept.
"""
import argparse, concurrent.futures as cf, json, math, os, re, shutil, struct, sys, urllib.request, wave
M = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXT = ('.py', '.sh', '.md', '.json', '.txt')
# scripts that build a scenery file the film loads; run once before rendering
PREP = {'a-regular-day': ['make_flora.py'], 'the-bowl': ['game.py', 'crowd.py 0 1']}
UA = {'User-Agent': 'film-kit/1.0'}

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as r: return r.read()

def save(path, url):
    if os.path.exists(path): return
    os.makedirs(os.path.dirname(path), exist_ok=True); data = get(url)
    with open(path + '.part', 'wb') as f: f.write(data)
    os.replace(path + '.part', path)

def link(src, dst):
    """A folder link where the system allows it, else a copy."""
    if os.path.lexists(dst): return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    try: os.symlink(src, dst, target_is_directory=True)
    except OSError: shutil.copytree(src, dst)

def polyhaven(item, dl):
    """item is kind:name, kind t (texture), m (model) or h (sky)"""
    kind, name = item.split(':'); f = json.loads(get('https://api.polyhaven.com/files/' + name)); d = os.path.join(dl, name)
    if kind == 'm':
        g = f['gltf']['1k']['gltf']; save(f'{d}/{name}.gltf', g['url'])
        for p, i in g['include'].items(): save(os.path.join(d, p), i['url'])
    elif kind == 'h': save(d + '.hdr', f['hdri']['4k' if '4k' in f['hdri'] else '2k']['hdr']['url'])
    else:
        # the films use two naming habits for the same maps
        for key, names in dict(Diffuse=['Diffuse'], Rough=['Rough'], nor_gl=['Normal', 'nor_gl'], Displacement=['Disp']).items():
            if key not in f: continue
            save(f'{d}/{names[0]}.jpg', f[key]['2k']['jpg']['url'])
            for n in names[1:]:
                if not os.path.exists(f'{d}/{n}.jpg'): shutil.copy(f'{d}/{names[0]}.jpg', f'{d}/{n}.jpg')

def clip(name, w):
    p = f'{w}/cmu/data/{int(name.split("_")[0]):03d}/{name}.bvh'
    save(p, f'https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/{int(name.split("_")[0]):03d}/{name}.bvh')
    q = f'{w}/bvh/{name}.bvh'; os.makedirs(os.path.dirname(q), exist_ok=True)
    if not os.path.exists(q): shutil.copy(p, q)

def standin(path, secs):
    """An 8 Hz tone nobody can hear. True silence would divide by zero in the mixers. WAV data; ffmpeg does not mind the .mp3 name."""
    if os.path.exists(path): return
    os.makedirs(os.path.dirname(path), exist_ok=True); r = 8000; n = int(max(secs, .5) * r)
    with wave.open(path, 'wb') as o:
        o.setnchannels(1); o.setsampwidth(2); o.setframerate(r)
        o.writeframes(b''.join(struct.pack('<h', int(8000 * math.sin(2 * math.pi * 8 * i / r))) for i in range(n)))

def main():
    L = json.load(open(M + '/films/layout.json')); S = json.load(open(M + '/films/sounds.json'))
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('film', nargs='?'); a.add_argument('--to'); a.add_argument('--list', action='store_true'); a.add_argument('--no-download', action='store_true')
    a = a.parse_args()
    if a.list or not a.film: print('\n'.join(L)); return
    if a.film not in L: sys.exit(f'No film called {a.film}. Try --list.')
    f = L[a.film]; w = os.path.abspath(a.to or f'workspace/{a.film}').replace('\\', '/'); src = f'{M}/films/{a.film}'; code = f'{w}/{f["code"]}'
    if ' ' in w: sys.exit('Please choose a folder without spaces in its path: the shell scripts do not quote it.')
    for r, _, names in os.walk(src):
        for n in names:
            p = os.path.join(r, n); q = os.path.join(w, os.path.relpath(p, src)); os.makedirs(os.path.dirname(q), exist_ok=True)
            if n.endswith(TEXT):
                t = open(p, encoding='utf8').read(); t = re.sub(r'~/w(?![A-Za-z0-9_-])', lambda _: w, t)
                open(q, 'w', encoding='utf8', newline='\n').write(t)
            else: shutil.copy(p, q)
            if n.endswith('.sh'): os.chmod(q, 0o755)
    for q, n in f['shared'].items():
        os.makedirs(os.path.dirname(f'{w}/{q}'), exist_ok=True); shutil.copy(f'{M}/assets/shared/{n}', f'{w}/{q}')
    for d in ('human', 'mpfb', 'library'): link(f'{M}/kit/{d}', f'{code}/{d}')
    link(f'{M}/kit/library', f'{code}/lib')
    for d in ('dl', 'out', 't/log', 'log', 'look', 'animals', 'mocap'): os.makedirs(f'{w}/{d}', exist_ok=True)
    link(f'{M}/assets/ph', f'{w}/dl/ph'); shutil.copy(f'{M}/assets/cars/car.glb', f'{w}/dl/car.glb')
    for n in os.listdir(M + '/assets/animals'):
        if n.endswith('.npz'): shutil.copy(f'{M}/assets/animals/{n}', f'{w}/animals/{n}')
    link(f'{w}/animals', f'{code}/animals_data')          # some films look for the animals beside the code
    seal = f'{w}/ext/3-dreams-of-black/tests/morph_colors_extractor2/results/seal.js'
    os.makedirs(os.path.dirname(seal), exist_ok=True); shutil.copy(M + '/assets/animals/seal.js', seal)
    for d, names in S.get(a.film, {}).items():
        for n, s in names.items(): standin(f'{w}/{d}/{n}.mp3', s)
    bad = []
    if not a.no_download:
        jobs = [(polyhaven, i, w + '/dl') for i in f['polyhaven']] + [(clip, i, w) for i in f['mocap']]
        def run(j):
            for k in range(3):
                try: j[0](*j[1:]); return
                except Exception as e: err = e
            bad.append(f'{j[1]}: {err}')
        with cf.ThreadPoolExecutor(6) as ex: list(ex.map(run, jobs))
        print(f'{len(jobs) - len(bad)} of {len(jobs)} downloads ready')
        for b in bad: print('  missing', b)
    main_ = next(n for n in ('film.py', 'film2.py', 'film3.py') if os.path.exists(f'{code}/{n}'))
    extra = 'last_light.json ' if a.film == 'last-light' else ''
    print(f'Ready: {w}\nOne test picture:\n  cd {code}')
    for x in PREP.get(a.film, []): print(f'  python {x}      (once)')
    print(f'  python {main_} {extra}board --shot S01')
    if bad: sys.exit(1)

if __name__ == '__main__': main()
