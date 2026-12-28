# batch1.py film worker seconds : SH = shots ; claims 8-frame chunks and renders the missing ones until time runs out
import sys,time,os;QT0=time.time();QF,QW,QLIM=sys.argv[1],sys.argv[2],float(sys.argv[3]);sys.argv=['film.py','x'];exec(open('~/w/'+QF).read());setup(1280,720,int(os.environ.get('SPP','2')),int(os.environ.get('TH','4')))
last=30;FULL=os.environ.get('FULL','').split(',');NAMES=os.environ.get('SH') or ','.join(n for n,*_ in ED);D={n:(a,k) for n,a,k,_ in ED}
for n in NAMES.split(','):
    a,k=D[n]
    for c in range(a,a+k,8):
        todo=[f for f in range(c,min(c+8,a+k)) if not os.path.exists(f'~/w/ex/{f:05d}.exr')]
        if not todo:continue
        try:os.mkdir(f'~/w/cl/{c}')
        except FileExistsError:continue
        for f in todo:
            if time.time()-QT0+last*1.4>QLIM:os._exit(0)
            if n not in FULL and (f-a)%2 and f!=a+k-1:
                if not os.path.exists(f'~/w/ex/{f:05d}.json'):[fn for m,_,_,fn in ED if m==n][0]((f-a)/FPS);anchors(f'~/w/ex/{f:05d}.json')
                continue
            t=time.time();o=f'~/w/st{QF[:2]}{QW}.exr';draw(f,o);os.replace(o[:-4]+'.json',f'~/w/ex/{f:05d}.json');os.replace(o,f'~/w/ex/{f:05d}.exr');last=time.time()-t
os._exit(0)
