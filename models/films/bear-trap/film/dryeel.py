"""Dry Eye Eel (and his gummy bears) from the avatar films, working inside a film of the other kind. His modules in dry/ have the same names as ours (eel.py, cast.py, ...), so they are imported apart.
make() -> E, an Eel. E.put(x,y,yaw,...), hands, then E.done(t,open=,head=(forward,up,left),pitch=,yaw=,lid=,...) once per picture. gummies() -> gummy.Gummies"""
import sys,os,re,importlib.abc,importlib.util
HERE=os.path.dirname(os.path.abspath(__file__)); D=HERE+'/dry'; NAMES=[f[:-3] for f in os.listdir(D) if f.endswith('.py')]; M={}
AV=os.environ.get('AVATAR_WS',os.path.expanduser('~/ws/bs'))      # a workspace made by setup_avatar_film.py blind-spot: his body, clothes and painted skin
class _Find(importlib.abc.MetaPathFinder,importlib.abc.Loader):
    def find_spec(s,name,path,target=None): return importlib.util.spec_from_loader(name,s) if name in NAMES else None
    def create_module(s,spec): return None
    def exec_module(s,m): exec(compile(open(f'{D}/{m.__name__}.py').read().replace('~/w/',AV+'/'),f'{D}/{m.__name__}.py','exec'),m.__dict__)
def load():
    fd=_Find(); sys.meta_path.insert(0,fd)
    keep={n:sys.modules.pop(n,None) for n in NAMES}
    try:
        import eel,gummy; M.update(eel=eel,gummy=gummy)
    finally:
        sys.meta_path.remove(fd); [sys.modules.pop(n,None) for n in NAMES]; sys.modules.update({n:m for n,m in keep.items() if m})
def make(long=0.):
    """long: metres of neck that the shot may need (see EelHead.pose: at, via, gulps)"""
    os.environ['EEL_LONG']=str(long); load(); e=M['eel']; E=e.Eel(); am=e.mat('amber',color=(.80,.27,.015),rough=.35,coat=.5,sss=.3)
    for q in E.fh.eyes: q['big'].data.materials.clear(); q['big'].data.materials.append(am)
    return E
def parts(E): return list(E.objs.values())+E.xt
def gummies(vox=.032):
    if 'gummy' not in M: load()
    return M['gummy'].Gummies(vox)
