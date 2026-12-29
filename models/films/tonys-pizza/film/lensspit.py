"""lensspit.py : spit on the lens. on_glass(im, t) -> the picture seen through it, t seconds after it lands. A height field of round drops bends the picture behind it, with a dark rim and a window's shine."""
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter
R=np.random.default_rng(8); SM=[(R.uniform(-1,1),R.uniform(-1,1),R.uniform(.012,.034)) for _ in range(26)]
def height(t,w,h):
    y,x=np.mgrid[0:h,0:w].astype(np.float32)/h; F=np.zeros((h,w),np.float32); land=min(1,t/.07); q=1-(1-land)**2; slide=.030*t+.20*max(0,t-.22)**1.5
    def drop(cx,cy,rx,ry=None):
        ry=ry or rx; d=((x-cx)/rx)**2+((y-cy)/ry)**2; np.add(F,np.clip(1-d/2.6,0,None)**2,out=F)
    cx,cy=.70,.37; main=.115*q
    drop(cx,cy+slide,main*1.10,main*(1+.35*min(1,slide*5))); drop(cx+.10*q,cy-.035+slide*.80,main*.62); drop(cx-.11*q,cy+.03+slide*.92,main*.55); drop(cx+.035,cy+.10*q+slide*1.18,main*.50,main*.62)
    for k in range(9): u=k/9; drop(cx+.012*np.sin(k*1.7)+.02*(1-u),cy-.02+slide*u,.030*q*(1-.25*u))          # the trail it leaves
    for a,(px,py,r) in enumerate(SM): g=.20+.34*(px*px+py*py)**.5; drop(cx+px*g*q*1.25,cy+py*g*q*.8+(slide*.15 if a%4==0 else 0),r*q)
    return F
def on_glass(im,t):
    if t<0: return im
    A=np.asarray(im.convert('RGB'),np.float32)/255; h,w=A.shape[:2]; F=gaussian_filter(height(t,w,h),h/420); T=.30; m=np.clip((F-T)/.09,0,1); m=m*m*(3-2*m)
    u=np.clip((F-T)/.75,0,1); H=gaussian_filter(np.sqrt(np.clip(1-(1-u)**2,0,1)),h/190)*.030*h; gy,gx=np.gradient(H); g=np.hypot(gx,gy); yy,xx=np.mgrid[0:h,0:w].astype(np.float32)   # flat clear middle, steep round edge, height in pixels
    k=h*.030; q=1/np.sqrt(1+g*g); B=np.stack([map_coordinates(gaussian_filter(A[...,c],h/330),[np.clip(yy+k*gy*q,0,h-1),np.clip(xx+k*gx*q,0,w-1)],order=1) for c in range(3)],-1)
    lit=np.clip(-(gx*-.55+gy*-.83)*-1,-1,1)*q; edge=np.clip(g*q,0,1); C=B*(1-.20*edge[...,None]); C=C+(1-C)*(.13+.10*edge)[...,None]          # milky, darker at the rim
    hi=np.clip((lit-.34)/.22,0,1)**1.6; lo=np.clip((-lit-.40)/.3,0,1); C=C+(1-C)*(.85*hi+.22*lo)[...,None]
    fr=R2[:h,:w]; b=np.clip((F-T)/.25,0,1)*np.clip((.95-F)/.35,0,1)*fr; C=C+(1-C)*(.45*b)[...,None]                                    # little bubbles near the edge
    d=np.roll(gaussian_filter(m,h/160),(int(h*.008),int(h*.006)),(0,1)); A=A*(1-.20*d*(1-m))[...,None]
    return Image.fromarray((np.clip(A*(1-m[...,None])+C*m[...,None],0,1)*255+.5).astype(np.uint8))
def _bub(h=1080,w=1920):
    f=np.zeros((h,w),np.float32); r=np.random.default_rng(3); ys,xs,rs=r.integers(9,h-9,9000),r.integers(9,w-9,9000),r.uniform(1.6,4.6,9000); y,x=np.mgrid[-8:9,-8:9]
    for a,b,c in zip(ys,xs,rs): dd=np.hypot(x,y); f[a-8:a+9,b-8:b+9]=np.maximum(f[a-8:a+9,b-8:b+9],np.clip(1-np.abs(dd-c)/1.1,0,1)*.8+np.clip(1-np.hypot(x+c*.4,y+c*.4)/1.2,0,1))
    return np.clip(f,0,1)
R2=_bub()
if __name__=='__main__':
    import sys; im=Image.open(sys.argv[1]); [on_glass(im,float(t)).save(f'{sys.argv[2]}_{i}.png') for i,t in enumerate(sys.argv[3:])]
