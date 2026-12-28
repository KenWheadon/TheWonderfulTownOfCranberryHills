import numpy as np, numba as nb, os
R=.0165; N=11500; F=356
@nb.njit(cache=True)
def step(p,q,n,cell,start,nxt,obs,cyl,it,R):
    G=2*R; nx,ny,nz=int(6/G)+2,int(7.5/G)+2,int(1.2/G)+2
    head=-np.ones(nx*ny*nz,np.int32); link=-np.ones(n,np.int32)
    for i in range(n):
        c=min(nx-1,max(0,int((q[i,0]+.5)/G)))*ny*nz+min(ny-1,max(0,int((q[i,1]+3.4)/G)))*nz+min(nz-1,max(0,int(q[i,2]/G))); link[i]=head[c]; head[c]=i; cell[i]=c
    for _ in range(it):
        for i in range(n):
            cx=cell[i]//(ny*nz); cy=(cell[i]//nz)%ny; cz=cell[i]%nz
            for a in range(max(0,cx-1),min(nx,cx+2)):
                for b in range(max(0,cy-1),min(ny,cy+2)):
                    for c in range(max(0,cz-1),min(nz,cz+2)):
                        j=head[a*ny*nz+b*nz+c]
                        while j>=0:
                            if j>i:
                                dx=q[i,0]-q[j,0]; dy=q[i,1]-q[j,1]; dz=q[i,2]-q[j,2]; d2=dx*dx+dy*dy+dz*dz
                                if d2<G*G and d2>1e-12:
                                    d=d2**.5; s=.5*(G-d)/d*.9
                                    q[i,0]+=dx*s; q[i,1]+=dy*s; q[i,2]+=dz*s; q[j,0]-=dx*s; q[j,1]-=dy*s; q[j,2]-=dz*s
                                    for k in range(3):
                                        r=((q[i,k]-p[i,k])-(q[j,k]-p[j,k]))*.002; q[i,k]-=r; q[j,k]+=r
                            j=link[j]
        for i in range(n):
            x,y,z=q[i]
            fl=R*.72
            if 2.72<x<4.17 and 1.52<y<2.30: fl+=.013
            if z<fl:
                z=fl; x-=(x-p[i,0])*.004; y-=(y-p[i,1])*.004
            if x<R: x=R
            if x>4.38-R: x=4.38-R
            if y>3.5-R: y=3.5-R
            for k in range(len(obs)):
                o=obs[k]
                if o[0]-R<x<o[1]+R and o[2]-R<y<o[3]+R and z<o[4]+R:
                    e=(x-o[0]+R,o[1]+R-x,y-o[2]+R,o[3]+R-y,o[4]+R-z); m=0
                    for l in range(5):
                        if e[l]<e[m]: m=l
                    if m==0: x=o[0]-R
                    elif m==1: x=o[1]+R
                    elif m==2: y=o[2]-R
                    elif m==3: y=o[3]+R
                    else: z=o[4]+R
            for k in range(len(cyl)):
                c=cyl[k]; dx=x-c[0]; dy=y-c[1]; d=(dx*dx+dy*dy)**.5
                if d<c[2]+R and z<c[3]: x=c[0]+dx/d*(c[2]+R); y=c[1]+dy/d*(c[2]+R)
            q[i,0]=x; q[i,1]=y; q[i,2]=z
rng=np.random.default_rng(3)
obs=np.array([[1.42,1.58,2.42,3.5,2.5],[1.69,2.55,3.02,3.5,.8],[2.44,3.96,2.36,3.02,.72]]); cyl=np.array([[1.9,1.68,.17,.5],[1.82,1.42,.05,.2],[1.98,1.42,.05,.2],[4.08,3.14,.2,.5]])
p=np.zeros((N,3)); v=np.zeros((N,3)); n=0; out=np.full((F,N,3),-9,np.float32); rate=lambda f:0 if f<4 else 34 if f<24 else 66 if f<150 else 14 if f<300 else 0
for f in range(F):
    add=min(N-n,rate(f)); hh=min(.34,.10+f*.006)
    if add:
        p[n:n+add]=np.c_[rng.uniform(.08,1.38,add),rng.uniform(2.36,2.44,add),.02+hh*rng.uniform(0,1,add)**1.4]; v[n:n+add]=np.c_[rng.normal(.55,.5,add),rng.uniform(-2.9,-1.0,add),rng.uniform(-.2,.4,add)]; n+=add
    S=5; dt=1/24/S
    for _ in range(S):
        v[:n,2]-=9.8*dt; q=p[:n]+v[:n]*dt; q[:,1]=np.where((q[:,1]>2.45)&(q[:,0]<1.5),2.45,q[:,1]); step(p[:n],q,n,np.zeros(n,np.int64),None,None,obs,cyl,3,R)
        v[:n]=np.clip((q-p[:n])/dt,-3.2,3.2)*.996; p[:n]=q
    out[f,:n]=p[:n]
    if f%60==5: print(f,n,p[:n].min(0).round(2),p[:n].max(0).round(2),np.abs(v[:n]).mean().round(3),flush=True)
np.save('flood.npy',out)
