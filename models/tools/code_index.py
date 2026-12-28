#!/usr/bin/env python3
"""Rebuilds CODE-INDEX.md and AVATAR-CODE-INDEX.md: every reusable module, from the newest film that has it."""
import ast, glob, json, os, re
M = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
L = json.load(open(M + 'films/layout.json'))
# code index: newest copy of every module
best={}
for s,l in L.items():
    for p in sorted(glob.glob(M+f'films/{s}/{l["code"]}/*.py')): best.setdefault(os.path.basename(p)[:-3],[]).append((s,p))
OLD=re.compile(r'^(shots|film|mix|sheet|story|storyboard|sound|gaps|redo|run|runs|cut|cutvo|vocut|check|snap|rows|edit|p\d|card|fetch|getph|look|test\d|noir0|sheet\w|shots_\w+|film_\w+|mix_\w+|film\d|shots0|vo_angel|board_sheet|vo)$')
o=['# Code index','','Every reusable module, taken from the newest film that has it. Older films keep their own copy, so a film always renders with the code it was made with. When you start a new film, copy from the film named here. Shot lists, renderers and mixers are per film and not listed.','','Made by reading the code; signatures are exact. `python models/tools/code_index.py` rebuilds it.','']
def sig(n):
    a=n.args; A=[x.arg for x in a.args]; D=[ast.unparse(x) for x in a.defaults]; k=len(A)-len(D)
    A=[x if i<k else f'{x}={D[i-k]}' for i,x in enumerate(A)]
    if A and A[0] in('self','s') and isinstance(n,ast.FunctionDef) and n.name=='__init__': A=A[1:]
    if a.vararg: A.append('*'+a.vararg.arg)
    A+=[x.arg+('='+ast.unparse(v) if v else '') for x,v in zip(a.kwonlyargs,a.kw_defaults)]
    if a.kwarg: A.append('**'+a.kwarg.arg)
    return ', '.join(A)
for m in sorted(best):
    if OLD.match(m): continue
    s,p=best[m][-1]; t=ast.parse(open(p).read()); doc=' '.join((ast.get_docstring(t) or '').split())
    o+=[f'## {m}','',f'[`{os.path.relpath(p,M)}`]({os.path.relpath(p,M)}) (in {len(best[m])} films)','']
    if doc: o+=[doc,'']
    for n in t.body:
        if isinstance(n,ast.FunctionDef) and not n.name.startswith('_'): d_=ast.get_docstring(n); o.append(f'- `{n.name}({sig(n)})`'+(': '+' '.join(d_.split()) if d_ else ''))
        elif isinstance(n,ast.ClassDef):
            i=next((x for x in n.body if isinstance(x,ast.FunctionDef) and x.name=='__init__'),None); ms=[x.name for x in n.body if isinstance(x,ast.FunctionDef) and not x.name.startswith('_')]
            d_=ast.get_docstring(n); o.append(f'- class `{n.name}({sig(i) if i else ""})`'+(f', methods {", ".join(ms)}' if ms else '')+(': '+' '.join(d_.split()) if d_ else ''))
    o.append('')
open(M+'CODE-INDEX.md','w').write('\n'.join(o))

# the same for the avatar films. The kit of the long episode counts as newest; code of its single parts is not listed
best={}
A=[x for x in json.load(open(M+'films/layout-avatar.json')) if x!='final-form']
for s in A:
    for p in sorted(glob.glob(M+f'films/{s}/film/*.py')): best.setdefault(os.path.basename(p)[:-3],[]).append((s,p))
for p in sorted(glob.glob(M+'films/final-form/film/kit/*.py')): best.setdefault(os.path.basename(p)[:-3],[]).append(('final-form',p))
SKIP=re.compile(r'^(audio\w*|voices\w*|tts\d?|batch|film|cv|shots|edit|sheet|sh|strip\d?|look\d?|seq|fxall|fxloop|render|sim|base|wanted)$')
o=['# Code index of the avatar films','','Every reusable module of the films in [AVATAR-FILMS.md](AVATAR-FILMS.md), taken from the newest film that has it. Shot lists, renderers and sound are per film and not listed. In `sets`, `props`, `cast` and `people` the content differs from film to film, so look in [SETS-AND-PROPS.md](SETS-AND-PROPS.md) and [CHARACTERS.md](CHARACTERS.md) for the right one.','','Made by reading the code. `python models/tools/code_index.py` rebuilds it.','']
for m in sorted(best):
    if SKIP.match(m): continue
    for s,p in (best[m] if m in ('sets','props') else best[m][-1:]):
        r=os.path.relpath(p,M); t=ast.parse(open(p).read()); doc=ast.get_docstring(t) or ''
        o+=[f'## {m}'+(f' ({s})' if m in ('sets','props') else ''),'',f'[`{r}`]({r})','']
        if doc: o+=['```',doc.strip(),'```','']
        for n in t.body:
            if isinstance(n,ast.FunctionDef) and not n.name.startswith('_') and len(n.name)>2: o.append(f'- `{n.name}({sig(n)})`')
            elif isinstance(n,ast.ClassDef) and not n.name.startswith('_'):
                i=next((x for x in n.body if isinstance(x,ast.FunctionDef) and x.name=='__init__'),None); ms=[x.name for x in n.body if isinstance(x,ast.FunctionDef) and not x.name.startswith('_')]
                o.append(f'- class `{n.name}({sig(i) if i else ""})`'+(f', methods {", ".join(ms)}' if ms else ''))
        o.append('')
open(M+'AVATAR-CODE-INDEX.md','w').write('\n'.join(o))
