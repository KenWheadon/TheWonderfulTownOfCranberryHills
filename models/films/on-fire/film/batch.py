# batch.py worker seconds : claims 8-frame chunks and renders the missing ones until time runs out
import sys,time,os;QT0=time.time();QW,QLIM=sys.argv[1],float(sys.argv[2]);sys.argv=['film.py','x'];exec(open('~/w/film.py').read());setup(1280,720,4,1)
ORDER='hero f8 ext f1 wide ignite paper mm cool inhale stuff f2 sign three d1 b2 f3 huh f0 d2 f5 f6 b3 roof i1 i2'.split();os.makedirs('~/w/cl',exist_ok=True);last=40
for n in ORDER:
    a,k=[(a,k) for m,a,k,_ in ED if m==n][0]
    for c in range(a,a+k,8):
        todo=[f for f in range(c,min(c+8,a+k)) if not os.path.exists(f'~/w/ex/{f:05d}.exr')]
        if not todo:continue
        try:os.mkdir(f'~/w/cl/{c}')
        except FileExistsError:continue
        for f in todo:
            if time.time()-QT0+last*1.4>QLIM:os._exit(0)
            t=time.time();o=f'~/w/st{QW}.exr';draw(f,o);os.replace(o[:-4]+'.json',f'~/w/ex/{f:05d}.json');os.replace(o,f'~/w/ex/{f:05d}.exr');last=time.time()-t
