# g7batch.py worker seconds film.py : like batch.py for any film file; SH = shots in order
import sys,time,os;QT0=time.time();QW,QLIM,QF=sys.argv[1],float(sys.argv[2]),sys.argv[3];sys.argv=[QF,'x'];exec(open('~/w/'+QF).read());setup(1280,720,int(os.environ.get('SPP','3')),int(os.environ.get('TH','1')))
os.makedirs('~/w/cl',exist_ok=True);last=30;HALF=os.environ.get('HALF','').split(',')
for n in (os.environ.get('SH') or ','.join(e[0] for e in ED)).split(','):
    a,k=[(a,k) for m,a,k,_ in ED if m==n][0]
    for c in range(a,a+k,8):
        todo=[f for f in range(c,min(c+8,a+k)) if not os.path.exists(f'~/w/ex/{f:05d}.exr')]
        if not todo:continue
        try:os.mkdir(f'~/w/cl/{c}')
        except FileExistsError:continue
        for f in todo:
            if time.time()-QT0+last*1.4>QLIM:os._exit(0)
            if n in HALF and (f-a)%2 and f!=a+k-1:
                if not os.path.exists(f'~/w/ex/{f:05d}.json'):[fn for m,_,_,fn in ED if m==n][0]((f-a)/FPS);anchors(f'~/w/ex/{f:05d}.json')
                continue
            t=time.time();o=f'~/w/st{QF[:-3]}{QW}.exr';draw(f,o);os.replace(o[:-4]+'.json',f'~/w/ex/{f:05d}.json');os.replace(o,f'~/w/ex/{f:05d}.exr');last=time.time()-t
