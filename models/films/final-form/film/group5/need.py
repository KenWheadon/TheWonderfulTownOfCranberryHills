# SCN_=dir need.py thr shot... : how far the two halves of each made frame disagree (doubled eyes, ghosts); lists the frames that must be rendered
import sys;TH,*Q=sys.argv[1:];TH=float(TH);sys.argv=['x'];exec(open('~/w/g5/fxs.py').read().split('GW,GH=')[0]);D=os.environ['SCN_']
ED={n:(a,k) for n,a,k in json.load(open(D+'/edit.json'))};bad=[]
Gq=lambda a:(np.clip(a@np.array([.21,.71,.08],np.float32),0,2)/2)**.45*255
def score(f):
    A,B=load(f'{D}/ex/{f-1:05d}.exr'),load(f'{D}/ex/{f+1:05d}.exr');a,b=[cv2.GaussianBlur(Gq(q[0]).astype(np.uint8),(0,0),1) for q in(A,B)];H,W=a.shape;Y,X=np.mgrid[0:H,0:W].astype(np.float32)
    F=DIS.calc(a,b,None);R=DIS.calc(b,a,None);w=lambda q,F:cv2.remap(q,X-.5*F[...,0],Y-.5*F[...,1],1,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    d=abs(w(a,F)-w(b,R));return 100*cv2.blur((d>22).astype(np.float32),(60,60)).max()
for n in Q:
    a,k=ED[n];r=[(f,score(f)) for f in range(a+1,a+k-1,2) if not os.path.exists(f'{D}/ex/{f:05d}.exr')]
    b=[f for f,s in r if s>TH];bad+=b;print(n,'made',len(r),'over',len(b),' '.join(f'{f-a}:{s:.0f}' for f,s in r))
json.dump(bad,open(f'{D}/need_{"_".join(Q)}.json','w'))
