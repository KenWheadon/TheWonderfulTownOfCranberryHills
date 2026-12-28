"""seams.py: the lapels, hems and buttons that are only painted on the suits, found as thin lines in each suit's own colour"""
import numpy as np,cv2
def seams(alb,oi,S,pct=94.5,k=1.):
    A=np.sqrt(np.clip(alb,0,1)@np.array([.3,.55,.15],np.float32)).astype(np.float32); out=np.zeros(S.shape,bool)
    for o in np.unique(oi[S]):
        m=S&(oi==o); ys,xs=np.where(m)
        if len(ys)<4000*k*k: continue
        c=np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1]; f=m[c].astype(np.float32); a=A[c]*f; b=lambda s:cv2.GaussianBlur(a,(0,0),s*k)/np.maximum(cv2.GaussianBlur(f,(0,0),s*k),1e-3)
        w=b(7); r=np.abs(b(1.7)-w)/np.maximum(w,1e-3); n=int(15*k)|1; e=cv2.erode(f.astype(np.uint8),np.ones((n,n)))>0
        if e.sum()<500: continue
        t=max(.0035,np.percentile(r[e],pct)); q=((r>t)&e).astype(np.uint8); _,lb,st,_=cv2.connectedComponentsWithStats(q,connectivity=8); ok=(np.maximum(st[:,2],st[:,3])>55*k); ok[0]=False; out[c]|=ok[lb]
    return out
