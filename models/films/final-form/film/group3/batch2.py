# batch2.py worker : every second frame of each scene first, then the odd frames of the shots named in full.txt (read again before each shot)
import sys,os;sys.argv=['film.py','x'];QW=os.environ['QW'];exec(open('~/w/film3.py').read());setup(1280,720,3,4)
D={n:(a,k,fn) for n,a,k,fn in ED};os.makedirs('~/w/cl2',exist_ok=True)
for S in('s7b','s4','s3'):
    if S!='s7b':setup(1280,720,2,4)
    for odd in(0,1):
        for n in SC[S]:
            a,k,fn=D[n];full=n in open('~/w/full.txt').read().split(',')
            for c in range(a,a+k,8):
                R=[f for f in range(c,min(c+8,a+k)) if ((f-a)%2 and f!=a+k-1)==bool(odd)]
                todo=[f for f in R if not os.path.exists(f'~/w/ex/{f:05d}.exr') and (not odd or full or not os.path.exists(f'~/w/ex/{f:05d}.json'))]
                if not todo:continue
                try:os.mkdir(f'~/w/cl2/{c}_{odd}_{int(full)}')
                except FileExistsError:continue
                for f in todo:
                    if odd and not full:FL_[3].hide_render=True;fn((f-a)/24);anchors(f'~/w/ex/{f:05d}.json');continue
                    o=f'~/w/st{QW}.exr';draw(f,o);os.replace(o[:-4]+'.json',f'~/w/ex/{f:05d}.json');os.replace(o,f'~/w/ex/{f:05d}.exr')
print('WORKER DONE',flush=True);os._exit(0)
