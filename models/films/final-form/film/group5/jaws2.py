"""The second set of jaws that eels have. After EE.done(...): J=Jaws2(EE) once, then J.pose(out 0..1, open 0..1) every frame; J.show(False) hides it.
They slide out of the throat along the open mouth; use with EE open near 1."""
from cast import *
class Jaws2:
    def __init__(s,eel):
        s.e=eel;fl=mat('j2flesh',color=(.40,.11,.09),rough=.30,coat=.5);dk=mat('j2dark',color=(.10,.015,.012),rough=.6);tm=mat('j2tooth',color=(.80,.73,.55),rough=.35,coat=.3);s.h=[]
        for sg in(1,-1):
            V=[];F=[];M=[];n=17;m=12;L,W,T=.092,.030,.017
            for i in range(m+1):              # half shell, y 0 (hinge) .. -L (tip), bulging away from the bite plane
                u=i/m;w=W*(1-.55*u**2.2)*(.75+.25*min(1,u*5));t=T*(1-.60*u**1.6)
                if i==m:w*=.45;t*=.5
                for j in range(n):a=math.pi*j/(n-1);V.append((w*math.cos(a),-L*u,sg*t*math.sin(a)))
            for i in range(m):
                for j in range(n-1):q=(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j);F.append(q if sg>0 else q[::-1]);M.append(0)
                F.append((i*n,(i+1)*n,(i+1)*n+n-1,i*n+n-1));M.append(1)
            F.append(tuple(m*n+j for j in range(n)));M.append(0);r=random.Random(3+sg)
            for g in(1,-1):
                for k in range(6):            # hooked teeth, biggest in front
                    u=.18+.155*k;w=W*(1-.55*u**2.2)*.86;l=.012+.011*u+r.uniform(-.002,.002);b=len(V);c=Vector((g*w,-L*u,0));d=Vector((-.15*g,.34,-sg)).normalized();nn=7
                    for q,f in((-.12,1.),(.35,.72),(.72,.36)):
                        for x in range(nn):a=2*math.pi*x/nn;p=c+d*l*q+Vector((0,.003*q*q,0));V.append((p.x+.0032*f*math.cos(a),p.y+.0036*f*math.sin(a),p.z))
                    V.append(tuple(c+d*l+Vector((0,.006,0))))
                    for y in range(2):
                        for x in range(nn):F.append((b+y*nn+x,b+y*nn+(x+1)%nn,b+(y+1)*nn+(x+1)%nn,b+(y+1)*nn+x));M.append(2)
                    for x in range(nn):F.append((b+2*nn+x,b+2*nn+(x+1)%nn,b+3*nn));M.append(2)
            o=newm('jaw2',V,F,fl)
            for q in(dk,tm):o.data.materials.append(q)
            o.data.polygons.foreach_set('material_index',M);s.h.append((o,sg))
        k=20;N=16;V=[(.026*(1+.10*math.sin(i*1.9))*math.cos(2*math.pi*j/k),.16*i/(N-1),.019*(1+.10*math.sin(i*1.9))*math.sin(2*math.pi*j/k)) for i in range(N) for j in range(k)];s.st=newm('j2stalk',V,gridf(N,k,True)+[tuple(range(k))],fl);s.ob=[o for o,_ in s.h]+[s.st]
        for o in s.ob:o.pass_index=2
        s.show(False)
    def show(s,on=True):
        for o in s.ob:o.hide_render=not on
    def pose(s,out,open=0.,t=0):
        s.show(out>.01);A_=s.e.fh.H@Matrix.Translation((.0015*math.sin(t*13),-(.018+.125*out),-.030-.020*out))@Matrix.Rotation(math.radians(13),4,'X')
        s.st.matrix_world=A_
        for o,sg in s.h:o.matrix_world=A_@Matrix.Rotation(math.radians((-30 if sg>0 else 34)*open),4,'X')
