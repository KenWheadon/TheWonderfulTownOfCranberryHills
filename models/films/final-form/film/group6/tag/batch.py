# batch.py worker seconds : claims 8-frame chunks and renders the missing ones until time runs out
import sys,time,os;QT0=time.time();QW,QLIM=sys.argv[1],float(sys.argv[2]);FULL=os.environ.get('FULL','').split(',');sys.argv=['film.py','x'];exec(open('~/w/sm/film.py').read());setup(1280,720,3,1)
ORDER=sys.argv[3].split(',') if 0 else os.environ['SH'].split(',');os.makedirs('~/w/sm/cl',exist_ok=True);last=40
for n in ORDER:
    a,k=[(a,k) for m,a,k,_ in ED if m==n][0]
    for c in range(a,a+k,8):
        todo=[f for f in range(c,min(c+8,a+k)) if not os.path.exists(f'~/w/sm/ex/{f:05d}.exr')]
        if not todo:continue
        try:os.mkdir(f'~/w/sm/cl/{c}')
        except FileExistsError:continue
        for f in todo:
            if time.time()-QT0+last*1.4>QLIM:os._exit(0)
            if n not in FULL and (f-a)%2 and f!=a+k-1:
                if not os.path.exists(f'~/w/sm/ex/{f:05d}.json'):FXL.clear();[fn for m,_,_,fn in ED if m==n][0]((f-a)/FPS);anchors(f'~/w/sm/ex/{f:05d}.json')
                continue
            t=time.time();o=f'~/w/sm/st{QW}.exr';draw(f,o);os.replace(o[:-4]+'.json',f'~/w/sm/ex/{f:05d}.json');os.replace(o,f'~/w/sm/ex/{f:05d}.exr');last=time.time()-t
