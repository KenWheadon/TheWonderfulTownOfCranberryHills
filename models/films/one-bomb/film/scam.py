"""The card trick, running behind everything: the dealer shows a deck, the big one cuts it with a sword, the tongue takes the wallet.
tau: 0 deck up, 2.5 on the table, 5.0 the cut, 7.2-7.7 the tongue, 8.2 on: the victim looks for the wallet."""
import bpy, math
from mathutils import Vector, Matrix
import den as D, goods as GD, frogs as FR, uniform as U, shots as SH, people as Q
from motion import smooth as S
V=Vector; pi=math.pi
DECK=V((.24,0,.905))
def sword_at(k,at,yaw,t):
    a=b=k[0]
    for p,q in zip(k,k[1:]):
        if t>=p[0]: a,b=p,q
    u=S((t-a[0])/max(1e-6,b[0]-a[0])) if b[0]>a[0] else 0
    if t>=k[-1][0]: a=b=k[-1]
    A,B=SH.SW[a[1]],SH.SW[b[1]]; R=Matrix.Rotation(yaw,3,'Z'); o,d,e=(R@V(x).lerp(V(y),u) for x,y in zip(A,B)); return V((at[0],at[1],0))+o,d.normalized(),R@e if 0 else e
class Scam:
    def __init__(s,c,X):
        s.c=c; s.tau=c['tau']; s.yaw=math.radians(c['yaw']); s.M=Matrix.Translation((*c['at'],0))@Matrix.Rotation(s.yaw,4,'Z'); W=lambda x,y,z=0:s.M@V((x,y,z)); s.W=W; T=lambda t:t+s.tau; yw=c['yaw']; H=SH.H
        vic,dea,dk=W(-.18,.92,1.58),W(-.42,-.92,1.60),W(.24,0,.95); s.big=W(.30,-.99); xy=lambda p:(p.x,p.y)
        show=SH.hands(R=H([.15,.37,.08],(-.25,.35,1),(-.45,.9,0),34),L=H([.20,.30,-.30],(-.4,1,-.1),(0,0,-1),12)); bl=lambda f0,f1,u:lambda t,a:blend(f0(t,a),f1(t,a),u(t))
        dd=dict(look=lambda t:(vic.lerp(dk,S((T(t)-2.4)/.3)*(1-S((T(t)-5.6)/.3))),.8),hands=bl(show,SH.FOLD,lambda t:S((T(t)-2.4)/.35)),face={'gape':[[7.1-s.tau,0],[7.2-s.tau,.55],[7.65-s.tau,.5],[7.75-s.tau,0]],'croak':[[7.7-s.tau,0],[7.85-s.tau,.6],[8.2-s.tau,0]]},lean=lambda t:(2+6*S((T(t)-7.1)/.12)*(1-S((T(t)-7.7)/.3)),0))
        s.sw=[[0,'hip'],[3.4,'hip'],[4.2,'high'],[4.86,'high'],[5.0,'low'],[5.7,'low'],[6.3,'rest'],[99,'rest']]; by=s.yaw
        def grip(t,a,X=X): o,b,e=sword_at(s.sw,xy(s.big),by,T(t)); r=X.blade_hand(o,b,Matrix.Rotation(by,3,'Z')@e); r['pole']=Matrix.Rotation(by,3,'Z')@V((.7,-.5,-.5)); r['w']=1; l=SH.SIDE()(t,a)['Left']; return dict(Right=r,Left=l)
        gg=dict(look=lambda t:(vic.lerp(dk,S((T(t)-3.4)/.3)*(1-S((T(t)-5.9)/.3))),.8),hands=grip,lean=lambda t:(1+9*S((T(t)-4.86)/.14)*(1-S((T(t)-5.7)/.5)),0))
        rest=SH.hands(R=H([.17,.30,-.34],(-.4,1,-.2),(0,0,-1),12),L=H([.17,.30,-.34],(-.4,1,-.2),(0,0,-1),12)); pat=SH.PAT(8.5,.4)
        vv=dict(look=lambda t:(dea.lerp(dk,S((T(t)-2.6)/.3)*(1-S((T(t)-5.7)/.3))).lerp(W(-.05,.55,.7),S((T(t)-8.1)/.3)),.8),hands=bl(rest,pat,lambda t:S((T(t)-8.0)/.4)),lean=lambda t:(1.5+7*math.exp(-max(0,T(t)-7.42)*5)*(T(t)>7.38),0),face={'smile':[[7.3-s.tau,.5],[7.6-s.tau,-.1]],'shock':[[7.35-s.tau,0],[7.45-s.tau,1.]],'gape':[[8.3-s.tau,0],[8.6-s.tau,.25]]})
        s.spec=dict(d=SH.P(xy(W(-.42,-.92)),yw+180,1.,**dd),g=SH.P(xy(s.big),yw+180,2.,**gg),V=SH.P(xy(W(-.18,.92)),yw,1.7,**vv)); s.who=dict(d=lambda:FR.frog('deal'),g=lambda:FR.frog('big'),V=U.MAKE[c['who']])
        s.vo=[(n,q-s.tau) for n,q in(('d1',.1),('d2',2.7),('m2',5.9),('m3',8.5))]
    def props(s,A,fr,T,key,hide,TICK):
        R=Matrix.Rotation(s.yaw,4,'Z'); GD.card_table().matrix_world=s.M; tau=lambda f:T(f)+s.tau; k=D.katana(); g=A['g']; d=A['d']; v=A['V']
        for f in fr: key(k,g.grip('Right',T(f)),f)
        r90=Matrix.Rotation(pi/2,4,'Z')
        for sgn in(1,-1):
            o=D.half(-sgn)
            for f in fr: t=tau(f); e=0 if t<5 else .06*(1-math.exp(-(t-5)*9)); key(o,s.M@Matrix.Translation(DECK+V((sgn*e,.012*sgn*(e>0),0)))@Matrix.Rotation(-sgn*e*1.8,4,'Z')@r90,f); hide(o,t>=2.55,f)
        o=D.half(0); from film import basis
        for f in fr: M_=d.grip('Right',T(f)); Rr=s.M.to_3x3(); key(o,basis(Rr@V((-1,0,0)),Rr@V((.25,1,.10)),M_.translation+Rr@V((0,.028,.055)))@Matrix.Translation((0,0,-.012)),f); hide(o,tau(f)<2.55,f)
        h=v.p; ch=v.head['Spine2']; g0=list(h.garments)[0]; import numpy as np; G=h.garments[g0][0]; q=G[(np.abs(G[:,2]-ch.z)<.05)&(np.abs(G[:,0]+.09)<.05)]; CH=V((-.09,float(q[:,1].min())-.016,ch.z)); w=D.wallet(); wp=lambda t:v.point('Spine2',CH,t); mo=lambda t:d.mouth(t)+(d.world(t).to_3x3()@V((0,.05,0)))+V((0,0,-.012)); t0,t1,t2,t3=(x-s.tau for x in(7.2,7.38,7.48,7.72)); u=lambda t:S((t-t0)/(t1-t0))*(1-S((t-t2)/(t3-t2)))
        for f in fr:
            t=T(f); p=wp(t) if t<t1 else mo(t).lerp(wp(t2),max(.02,u(t) if t>t2 else 1)); W=v.world(t).to_3x3(); key(w,basis(W@V((1,0,0)),W@V((0,-1,0)),p),f); hide(w,t<t3-.02,f)
        TICK.append(D.Tongue(lambda t:D.lash(mo(t),wp(min(t,t2)),u(t),.06)))
def blend(A,B,k):
    if k<=0: return A
    if k>=1: return B
    o={}
    for s in('Left','Right'): p,q=A[s],B[s]; o[s]={**{x:V(p[x]).lerp(V(q[x]),k) for x in('at','dir','palm','pole')},'grip':p['grip']*(1-k)+q['grip']*k,'w':1}
    return o
