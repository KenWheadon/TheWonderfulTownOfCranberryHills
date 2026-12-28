"""fetch.py kind:name[:res] ... : Poly Haven (CC0) gltf models, textures, hdris -> ~/w/dl"""
import sys,json,os,urllib.request,concurrent.futures as cf
D=os.path.expanduser('~/w/dl/')
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'film-kit'}),timeout=120).read()
def save(u,p):
    os.makedirs(os.path.dirname(p),exist_ok=True)
    if not os.path.exists(p): b=get(u); open(p,'wb').write(b)
def one(a):
    k,n,*r=a.split(':'); r=r[0] if r else '1k'
    try:
        f=json.loads(get('https://api.polyhaven.com/files/'+n)); jobs=[]
        if k=='m': g=f['gltf'][r]['gltf']; jobs=[(g['url'],f'{D}{n}/{n}.gltf')]+[(v['url'],f'{D}{n}/{q}') for q,v in g['include'].items()]
        if k=='h': jobs=[(f['hdri'][r]['hdr']['url'],f'{D}{n}.hdr')]
        if k=='t': jobs=[(f[m][r]['jpg']['url'],f'{D}{n}/{o}.jpg') for m,o in(('Diffuse','Diffuse'),('Rough','Rough'),('nor_gl','Normal'),('Displacement','Disp')) if m in f]
        for u,p in jobs: save(u,p)
        return a+' ok %d'%len(jobs)
    except Exception as e: return a+' '+repr(e)[:120]
for x in cf.ThreadPoolExecutor(6).map(one,sys.argv[1:]): print(x)
