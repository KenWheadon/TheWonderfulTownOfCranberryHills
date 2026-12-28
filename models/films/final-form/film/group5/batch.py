# batch.py script worker seconds : claims 8-frame chunks of the shots in $SH (or all) and renders the missing ones until time runs out
import sys,time,os;QT0=time.time();QS,QW,QLIM=sys.argv[1],sys.argv[2],float(sys.argv[3]);sys.argv=['x','x'];exec(open(QS).read());setup(1280,720,int(os.environ.get('SPP','3')),int(os.environ.get("TH","1")));QD='~/w/'+SCN;last=30
[os.makedirs(QD+'/'+k,exist_ok=True) for k in('ex','fr','cl')]
FULL=os.environ.get('FULL','').split(',')
for ph in(0,1):
  for n in [q[0] for q in SHOTS]:
    a,k,fn=[(a,k,fn) for m,a,k,fn in ED if m==n][0]
    if ph and n not in FULL:continue
    for c in range(a,a+k,8):
        made=lambda f:(f-a)%2==1 and f!=a+k-1
        todo=[f for f in range(c,min(c+8,a+k)) if made(f)==bool(ph) and not os.path.exists(f'{QD}/ex/{f:05d}.exr')]
        if not ph:
            for f in range(c,min(c+8,a+k)):
                if made(f) and not os.path.exists(f'{QD}/ex/{f:05d}.json') and n not in FULL and todo:
                    FXL.clear();fn((f-a)/FPS);jt=f'{QD}/j{QW}.json';anchors(jt);os.replace(jt,f'{QD}/ex/{f:05d}.json')
        if not todo:continue
        try:os.mkdir(f'{QD}/cl/{ph}_{c}')
        except FileExistsError:continue
        for f in todo:
            if time.time()-QT0+last*1.4>QLIM:os._exit(0)
            t=time.time();o=f'{QD}/st{QW}.exr';draw(f,o);os.replace(o[:-4]+'.json',f'{QD}/ex/{f:05d}.json');os.replace(o,f'{QD}/ex/{f:05d}.exr');last=time.time()-t
os._exit(0)
