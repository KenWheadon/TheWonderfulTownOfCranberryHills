import json,urllib.request,os,sys
import os.path
DL=os.path.expanduser('/home/claude/w/i-saw-that/dl/')
def g(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'blender-film/1.0'}),timeout=120).read()
def tex(a,res='2k'):
    f=json.loads(g('https://api.polyhaven.com/files/'+a)); os.makedirs(DL+a,exist_ok=True)
    for k,o in(('Diffuse','Diffuse'),('Rough','Rough'),('nor_gl','Normal')):
        if k in f: open(f'{DL}{a}/{o}.jpg','wb').write(g(f[k][res]['jpg']['url']))
    print(a,'ok')
def model(a,res='1k'):
    f=json.loads(g('https://api.polyhaven.com/files/'+a))['gltf'][res]['gltf']; os.makedirs(DL+a,exist_ok=True)
    open(f'{DL}{a}/{a}.gltf','wb').write(g(f['url']))
    for p,i in f['include'].items():
        q=f'{DL}{a}/{p}'; os.makedirs(os.path.dirname(q),exist_ok=True); open(q,'wb').write(g(i['url']))
    print(a,'ok')
def hdri(a,res='4k'):
    f=json.loads(g('https://api.polyhaven.com/files/'+a))['hdri'][res]['hdr']; open(f'{DL}{a}.hdr','wb').write(g(f['url'])); print(a,'ok')
if __name__=='__main__':
    for x in sys.argv[1:]:
        k,a=x.split(':')
        try: {'t':tex,'m':model,'h':hdri}[k](a)
        except Exception as e: print(a,e)
