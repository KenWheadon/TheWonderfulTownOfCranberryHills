#!/usr/bin/env python3
"""Build a ready-to-render working folder for one of the avatar-kit films.

    python models/tools/setup_avatar_film.py eel-cave                  # makes ./workspace/eel-cave
    python models/tools/setup_avatar_film.py final-form --group 5      # the long episode, one scene group at a time
    python models/tools/setup_avatar_film.py --list

These 16 films use other people and other voices than the films setup_film.py builds: bodies from
vrm-avatar-maker (CC0) and speech from Kokoro, which runs on your own computer. What it does:
 1. copies the film's code, and files it borrows from other films (films/layout-avatar.json)
 2. rewrites the `~/w` paths in the code so they point at the new folder
 3. downloads the bodies and clothes, and the Kokoro voice model, once for all films (about 500 MB)
 4. links the virtual environment that runs this script, records the voice lines and runs the film's preparation

Needs Linux or WSL, ffmpeg, the Liberation and DejaVu fonts, and Python 3.13 in a virtual environment with
    pip install -r models/tools/requirements-avatar.txt
Run it again at any time: finished downloads and voice lines are kept, code is copied again.
"""
import argparse, json, os, re, shutil, subprocess, sys, tarfile, urllib.request
M = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VRM = '1435345c66da752e0e7a3b6cbae2c09bb1766c98'
KOKORO = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'

def fetch(path, url):
    if os.path.exists(path): return
    os.makedirs(os.path.dirname(path), exist_ok=True); print('downloading', os.path.basename(path), flush=True)
    with urllib.request.urlopen(url, timeout=300) as r, open(path + '.part', 'wb') as f: shutil.copyfileobj(r, f)
    os.replace(path + '.part', path)

def assets(d):
    for n in ('kokoro-v1.0.onnx', 'voices-v1.0.bin'): fetch(f'{d}/{n}', KOKORO + n)
    if os.path.exists(f'{d}/vrm/web/assets'): return
    t = f'{d}/vrm.tar.gz'; fetch(t, f'https://codeload.github.com/ffunch/vrm-avatar-maker/tar.gz/{VRM}'); tmp = f'{d}/vrm.part'
    shutil.rmtree(tmp, ignore_errors=True)
    with tarfile.open(t) as a:                       # only the bodies, hair and clothes
        root = f'vrm-avatar-maker-{VRM}/'
        for m in a:
            if m.name.startswith(root + 'web/assets/') or m.name in (root + 'LICENSE', root + 'ASSETS.md'): a.extract(m, tmp, filter='data')
    os.replace(tmp + '/' + root, f'{d}/vrm'); shutil.rmtree(tmp); os.remove(t)

def copy(src, dst, w):
    """one file or a folder; ~/w becomes the working folder"""
    if os.path.isdir(src):
        for n in sorted(os.listdir(src)):
            if n != '__pycache__': copy(f'{src}/{n}', f'{dst}/{n}', w)
        return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if not src.endswith(('.py', '.sh', '.json', '.txt')): shutil.copy(src, dst); return
    t = open(src, encoding='utf8').read()
    open(dst, 'w', encoding='utf8', newline='\n').write(re.sub(r'~/w(?![A-Za-z0-9_-])', lambda _: w, t))
    if dst.endswith('.sh'): os.chmod(dst, 0o755)

def link(src, dst):
    if not os.path.lexists(dst): os.makedirs(os.path.dirname(dst), exist_ok=True); os.symlink(src, dst)

def main():
    L = json.load(open(M + '/films/layout-avatar.json'))
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('film', nargs='?'); a.add_argument('--to'); a.add_argument('--group', help='final-form only: 1 to 7, or tag')
    a.add_argument('--assets', default='workspace/avatar-assets', help='shared downloads'); a.add_argument('--list', action='store_true')
    a = a.parse_args()
    if a.list or not a.film: print('\n'.join(L)); return
    if a.film not in L: sys.exit(f'No film called {a.film}. Try --list.')
    f = L[a.film]
    if 'groups' in f:
        if a.group not in f['groups']: sys.exit('Choose a part with --group: ' + ', '.join(f['groups']))
        g = f['groups'][a.group]; f = {**f, **g, 'copy': f['copy'] + g['copy']}
    w = os.path.abspath(a.to or 'workspace/' + a.film + (f'-{a.group}' if a.group else ''))
    if ' ' in w: sys.exit('Please choose a folder without spaces in its path: the shell scripts do not quote it.')
    if sys.prefix == sys.base_prefix: sys.exit('Run this with the Python of your virtual environment, see the top of this file.')
    d = os.path.abspath(a.assets); assets(d)
    for s, t in f['copy']: copy(f'{M}/films/{s}', os.path.normpath(f'{w}/{t}'), w)
    for x in 't tts tex ex fr fr2 st cl out snd share/clips g4 g7'.split() + f.get('dirs', []): os.makedirs(f'{w}/{x}', exist_ok=True)
    link(d, w + '/assets'); link(sys.prefix, w + '/v'); link(w + '/tts', w + '/share/voices')
    for s, t in f.get('links', []): link(f'{w}/{s}', f'{w}/{t}')
    code = os.path.normpath(f'{w}/{f["code"]}'); py = w + '/v/bin/python'
    if not os.path.exists(w + '/.voices'):
        print('recording voices', flush=True); subprocess.run([py, f['voices']], cwd=code, check=True, stdout=subprocess.DEVNULL); open(w + '/.voices', 'w').close()
    for c in f.get('prep', []): print('preparing:', c, flush=True); subprocess.run(c, shell=True, cwd=code, check=True, stdout=subprocess.DEVNULL)
    print(f'Ready: {w}\nOne test picture:\n  cd {code}')
    for c in f['test']: print('  ' + c)
    print('  look in ' + w + '/' + f['picture'])

if __name__ == '__main__': main()
