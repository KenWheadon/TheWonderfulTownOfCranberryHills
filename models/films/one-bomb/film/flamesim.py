"""flamesim.py : makes fire, smoke and water spray once and stores them as picture atlases (8x8 frames, looping).
flame.png: a flame that burns upwards; ball.png: a burst of fire (age 0..1); smoke.png: a puff of smoke (age); spray.png: a burst of water (age)."""
import numpy as np, sys, os
from scipy.ndimage import map_coordinates, gaussian_filter
from PIL import Image
OUT=os.path.dirname(os.path.abspath(__file__))+'/gen/'
def ramp(T):
    """temperature -> colour (scene values) and cover"""
    x=np.clip(T,0,1.2); k=np.array([0,.10,.25,.45,.70,1.0,1.2]); R=np.interp(x,k,[0,.25,.75,1.,1.,1.,1.]); G=np.interp(x,k,[0,.02,.12,.32,.62,.86,.95]); B=np.interp(x,k,[0,.0,.008,.02,.08,.30,.55]); a=np.interp(x,[0,.06,.22,.5,1],[0,.12,.62,.92,1]); return R,G,B,a
def atlas(F,name,size):
    n=8; w,h=size; O=np.zeros((h*n,w*n,4),np.uint8)
    for i,(R,G,B,A) in enumerate(F):
        im=np.stack([R,G,B,A],-1); Z=np.asarray(Image.fromarray((np.clip(im,0,1)*255).astype(np.uint8),'RGBA').resize((w,h),Image.LANCZOS)); O[i//n*h:(i//n+1)*h,i%n*w:(i%n+1)*w]=Z
    Image.fromarray(O,'RGBA').save(OUT+name)
def edge(H,W,m=.10): 
    y=np.linspace(0,1,H)[:,None]; x=np.linspace(0,1,W)[None]; s=lambda d:np.clip(d/m,0,1); return s(x)*s(1-x)*s(y)
def noise(r,H,W,s,n=1): return gaussian_filter(r.normal(size=(H,W)),s,mode='wrap')
def fbm(r,N,base=.16,oct=5):
    o=np.zeros((N,N))
    for k in range(oct): g=noise(r,N,N,N*base/2**k); o+=g/g.std()/1.7**k
    return o/o.std()
def puff(kind,seed,N=192,frames=64):
    """a round burst that rolls outwards: warped noise on a growing ball"""
    r=np.random.default_rng(seed); Y,X=np.mgrid[0:N,0:N]; x=(X-N/2)/(N/2); y=(Y-N/2)/(N/2); q=np.hypot(x,y)+1e-6; n1,n2,n3=fbm(r,N),fbm(r,N,.22,3),fbm(r,N,.22,3); F=[]
    for f in range(frames):
        u=f/(frames-1); g=.28+.62*u**.55; roll=.05+.09*u
        z=1/(1+.5*u); m=np.clip(q,0,1); sx=(X-N/2)*z+N/2+n2*N*(.03+.05*u); sy=(Y-N/2)*z+N/2+n3*N*(.03+.05*u)+u*20; n=map_coordinates(n1,[sy,sx],order=1,mode='wrap')
        d=1-(q/g)**1.6+.34*n                       # >0 inside
        if kind=='ball': T=np.clip(d*1.25,0,1.3)*np.interp(u,[0,.25,.6,1],[1.1,1.0,.62,.0])+.0; T=np.clip(T-.30*u*np.clip(.5-n,0,2)*.6,0,1.2); R,G,B,A=ramp(T); F.append((R,G,B,A*np.clip((1-q)*6,0,1)))
        if kind=='smoke': a=np.clip(d*1.1,0,1)**1.2*np.interp(u,[0,.12,.5,1],[0,.9,.62,0]); s=np.clip(.55+.16*n-.22*y,.1,1); F.append((s,s,s,a*np.clip((1-q)*6,0,1)))
        if kind=='spray': 
            streak=np.clip(n1*.5+.7,0,2); a=np.clip(d*1.0,0,1)**1.4*np.interp(u,[0,.08,.4,1],[.2,.85,.55,0])*np.clip(.55+.45*n,0,1.4); s=np.clip(.82+.14*n,.3,1); F.append((s,s,s,np.clip(a,0,1)*np.clip((1-q)*6,0,1)))
    return F
def tongues(seed,H=280,W=200,frames=64,blend=18):
    """tongues of flame: noise that streams upwards and eats into a flame-shaped body"""
    r=np.random.default_rng(seed); Y,X=np.mgrid[0:H,0:W].astype(float); y=1-Y/(H-1); x=(X-W/2)/(W/2); M=512
    def tile(b,o): 
        g=sum(noise(r,M,M,M*b/2**k)/noise(r,M,M,M*b/2**k).std()/1.75**k for k in range(o)); return g/g.std()
    A,B,D=tile(.055,5),tile(.03,4),tile(.09,3); out=[]
    for f in range(frames+blend):
        up=f*7.5; wx=map_coordinates(D,[Y*.8+up*.55,X*.8],order=1,mode='wrap'); wy=map_coordinates(D,[Y*.8+up*.6+200,X*.8+130],order=1,mode='wrap')
        n=.62*map_coordinates(A,[Y*.62+up*.62+wy*9,X*1.05+wx*13*(.3+y)],order=1,mode='wrap')+.38*map_coordinates(B,[Y*.7+up+wy*7,X*1.2+wx*16*(.3+y)],order=1,mode='wrap')
        w=.80*np.clip(1-y,0,1)**.62*np.clip(.70+y*3,0,1); xx=x+.10*y*wx
        d=1-(np.abs(xx)/np.maximum(w,.02))**2; T=np.minimum(d*1.1,.95-.62*y)+n*(.13+.50*y)-.05; T=np.where(d<-3,0,T); T*=np.clip(y/.10,0,1)**.5; out.append(np.clip(T,0,1.2))
    A=np.stack(out); o=A[:frames].copy()
    for i in range(blend): q=i/blend; o[i]=A[frames+i]*(1-q)+A[i]*q
    return o
def one(k):
    if k<2:
        T=tongues(11+k*7); E=edge(*T.shape[1:],.07); F=[]
        for t in T: R,G,B,A=ramp(t); F.append((R,G,B,A*np.minimum(1,E)))
        atlas(F,f'flame{k}.png',(160,224))
    else: atlas(puff(('ball','smoke','spray')[k-2],k*3+1),('ball','smoke','spray')[k-2]+'.png',(160,160))
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p: p.map(one,range(5),1)
