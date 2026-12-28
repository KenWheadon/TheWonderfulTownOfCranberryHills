"""Shot list for "Rug Pull 3: The Omega Thread". Metres and seconds."""
import math,numpy as np
from mathutils import Vector,Matrix
from motion import curve,smooth
import p1
from p1 import eat,bagL,eatR,world,blend,tip,snackfn,bagfn,eating,place,burst,up,sway,snake_up,E,HX,HY,BAGP,SBAG,HANGL,HANGR,HEADL,HEADR,UPL,UPR,CTX,scatter,seated
import under as U
V=Vector
sit_hands=lambda ef:(lambda t,w:{'Left':world(bagL(p=SBAG),w),'Right':world(eatR(ef(t),SBAG),w)})
def clown(**k): return {**dict(at=(.70,.02),heading=-52),**k}
puff=lambda ef,bag=BAGP,on=lambda t:True:('puff',snackfn(ef,on,bag))
held=lambda e,bag=BAGP:('puff',lambda t,c:(place(c['at'](c['c'],t),*tip(eatR(e,bag)),20,-50,30),1.))
# ---- the snake man away from his hole: along the floor from (tx,ty), then up at (x,y) to chest height z
def crawl(x,y,z,face,tail,amp=.02,rise=None):
    def f(t):
        h=curve(z,t) if isinstance(z,list) else z; T=V((*tail,.17)); B=V((x,y,.17)); d=B-T; n=V((-d.y,d.x,0)).normalized(); P=[]
        for k in range(12): u=k/12; P.append(T.lerp(B,u)+n*(.30*math.sin(u*9+1)*math.sin(math.pi*u)**.6+.012*math.sin(t*2+k)))
        s=sway(t,amp); q=d.normalized(); P[-1]=B-q*.42; P+= [V((x,y,.30))-q*.10,V((x+s[0]*.5,y+s[1]*.5,.17+(h-.17)*.60)),V((x+s[0],y+s[1],h))]; return P,(curve(face,t) if isinstance(face[0],list) else face)
    return f
WALK=.82
def slink(t):
    """beside the clown down the tunnel; the rest of him follows in his own track, out of sight"""
    yh=-.10-WALK*t; X=-.62; P=[V((X+.20*math.sin(1.9*(yh+d)),yh+d,.17)) for d in np.arange(17,.4,-.5)]; s=sway(t,.03,2.2); return P+[V((X+.05*math.sin(1.9*yh),yh+.16,.42)),V((X+s[0]*.5,yh+.03,.78)),V((X+s[0],yh,1.08))],(.30,-1,0)
# ---- into the hole
JT=3.25
def hop(t):
    u=t-JT
    if u<0: q=smooth((t-2.75)/.45); return Matrix.Translation((0,0,-.05*math.sin(math.pi*min(1,q))))
    x=-.80*min(1,u/.30); z=1.9*u-4.9*u*u*1.15; return Matrix.Translation((x,0,z))
def hop_hands(t,w):
    u=smooth((t-2.0)/.6); L=dict(at=None,w=1,p=(.16,-.10,1.96),dir=(-.1,-.1,1),palm=(-.3,-.9,.1),grip=.45,pole=(.8,.2,.1)); N=dict(at=None,w=1,p=(-.075,-.235,p1.MOUTH[2]-.06),dir=(.35,.62,.72),palm=(.75,.45,-.35),grip=.55,pole=(-.8,.1,-.5)); return {'Left':world(blend(bagL(),L,u),w),'Right':world(blend(eatR(0),N,u),w)}
def hop_bag(t,c):
    w=c['at'](c['c'],t); u=smooth((t-2.0)/.6); q=V(BAGP).lerp(V((.055,-.13,2.02)),u); return place(w,*q,-14*(1-u),0,8),1.
# ---- eating as fast as they can
def fast(t): return eat(t,.80,.1)
E_=lambda t:curve([[0,.9],[.25,1],[.6,0]],t)
def empty_hands(t,l,r):
    a=dict(bagL(),p=(.34,-.32,1.36)); k=smooth((t-.75)/.35); R=blend(eatR(E_(t)),dict(at=None,w=1,p=(-.20,-.30,1.38),dir=(.6,-.3,.75),palm=(.6,.5,.4),grip=.2,pole=(-.8,.1,-.7)),k); return blend(l,a,k),R
def empty_bag(t,c):
    w=c['at'](c['c'],t); k=smooth((t-.75)/.35); sh=math.sin(t*27)*k*(t<2.2); return place(w,BAGP[0]+.17*k,BAGP[1]+.0*k,BAGP[2]+.25*k+.02*sh,-14+(180+14)*k,8*sh,8),1.
# ---- the heap of empty bags
HC=(1.30,1.75); STAGE=[(0,.95,.20,80),(.62,1.45,.62,300),(1.24,1.95,1.12,720)]
def stage_h(t):
    t=max(t,0); return [h for a,_,h,_ in STAGE if t>=a-1e-6][-1]
def on_heap(t):
    t=max(t,0)
    h=stage_h(t); a=[a for a,*_ in STAGE if t>=a-1e-6][-1]; return Matrix.Translation((0,0,h+.05*math.exp(-(t-a)*9)*abs(math.sin((t-a)*22))+.02))@seated(t)
def heaps(only=None):
    def f(c,fr,fps,shot):
        L=STAGE if only is None else STAGE[only:]
        for i,(a,R,h,n) in enumerate(L):
            b=L[i+1][0] if i+1<len(L) else 99
            for o in U.bag_heap(HC,R,h,n,i+4): U.key(o,'hide_render',lambda t:not((only is not None or a<=t+1e-6) and t+1e-6<b),fr,fps)
    return f
# ---- the pull
PT=1.95
TH=V((U.TX,U.TY,1.44))
def grab(t):
    """where the hand holds the thread, relative to its resting place"""
    d=.24*smooth((t-PT)/.16); return V((0,-.10*smooth((t-PT)/.16),-d))
def pull_hands(t,w):
    u=smooth((t-.95)/.45); g=TH+grab(t)+V((.02,-.035,-.02)); q=w.cur.inverted()@g; q.z-=w.ground; R=dict(at=None,w=1,p=tuple(q+V((-.055,.075,-.055))),dir=(.45,-.55,.45),palm=(.7,.35,-.35),grip=.75,pole=(-.7,.2,-.7)); return {'Left':world(bagL(),w),'Right':world(blend(eatR(0),R,u),w)}
def th_rest(t): return [(TH.x,TH.y,2.35),(TH.x+.012*math.sin(t*1.3),TH.y,1.95),(TH.x+.02*math.sin(t*1.3+.6),TH.y,1.5),(TH.x+.025*math.sin(t*1.3+1.),TH.y,1.05),(TH.x+.06,TH.y-.02,.92),(TH.x+.09,TH.y,.99),(TH.x+.05,TH.y+.02,1.03)]
def th_pull(t):
    k=smooth((t-1.15)/.3); g=TH+grab(t); R=[V(p) for p in th_rest(t)]; s=smooth((t-PT-.25)/.6); top=V((TH.x,TH.y,2.35)); a=[top,V(R[1]).lerp(top.lerp(g,.5)+V((.05*s*math.sin(t*7),.02*s,-.05*s)),k),V(R[2]).lerp(g,k)]; return a+[g+V((.01,.0,-.35)) if k>.99 else V(R[3]).lerp(g+V((.01,0,-.35)),k),V(R[4]).lerp(g+V((.05,0,-.47)),k),V(R[5]).lerp(g+V((.08,0,-.40)),k)]
def thread(fn): return lambda c,fr,fps,shot:U.Thread(fn,c['tm'],fr,fps)
# ---- every rug in the shop goes down the hole
def exodus(c,fr,fps,shot):
    import bpy,street as ST,random
    r=random.Random(8); H=V((HX,HY,.0)); L=[o for o in bpy.data.objects if o.name.startswith('Cylinder')]; ws=[o for o in bpy.data.objects if o.name.startswith('hang')]
    for i,o in enumerate(sorted(ws,key=lambda o:-abs(o.data.vertices[0].co.x))):
        t0=.25+.10*i; U.key(o,'location',lambda t:(0,.0,-14*max(0,t-t0)**2 if t<t0+.7 else -7),fr,fps); ST.linear(o)
    ms=[m for m in bpy.data.materials if m.name.startswith('Rug_')]
    for k in range(20): m=U.hang((0,0),1.3,-1.0,1.0,ms[k%len(ms)],'fly'); L.append(m)
    for i,o in enumerate(L):
        cyl=o.name.startswith('Cylinder'); P0=o.location.copy() if cyl else V((r.uniform(-.75,.75),6.6,1.5+r.uniform(-.3,.3))); t0=.55+.13*i if cyl else .55+.115*(i-8); D=.62; o.rotation_mode='QUATERNION'; q0=o.rotation_quaternion.copy() if not cyl else None
        base=o.matrix_world.to_quaternion() if cyl else None; sp=r.uniform(-5,5)
        for f in fr:
            t=(f-1)/fps; u=max(0,(t-t0)/D); e=min(1,u)**1.5; p=P0.lerp(H,e)+V((0,0,1.5*4*e*(1-e)*.75+(0)))
            if u>1: p=H+V((0,0,-6*(u-1)))
            d=(H-P0).normalized(); T=(d+V((0,0,1.5*3*(1-2*e)/((H-P0).length)))).normalized() if u<1 else V((0,0,-1)); q=T.to_track_quat('Z','Y')
            if cyl: q=base.slerp(q,smooth(u*3))
            else: q=q@Matrix.Rotation(math.radians(65)+.5*math.sin(sp*t),4,'Z').to_quaternion()
            k=1 if u<.72 else max(.30,1-(u-.72)*2.5); o.location=p; o.rotation_quaternion=q; o.scale=((k,k,1) if cyl else (k*.85,1,1)); o.hide_render=(u<=0 and not cyl) or u>1.35
            for a in('location','rotation_quaternion','scale','hide_render'): o.keyframe_insert(a,frame=f)
        ST.linear(o)
# ---- under the rugs
PC=(.30,1.55); MP=(-.72,1.50)
def pile(x,y):
    a=.33*np.exp(-(((np.asarray(x)-PC[0]-.05)/.78)**2+((np.asarray(y)-PC[1]-.10)/.72)**2)**1.5); b=.42*np.exp(-(((np.asarray(x)-MP[0])/.60)**2+((np.asarray(y)-MP[1]-.08)/.62)**2)**1.6); return np.maximum(a,b)+.10*np.exp(-(((np.asarray(x)+.2)/1.9)**2+((np.asarray(y)-1.6)/1.3)**2)**2)
def buried(c,fr,fps,shot):
    import street as ST,bpy
    ms=[ST.rug_mat('teal',ST.TEAL,3),ST.rug_mat('persian',ST.PERSIAN,7),ST.rug_mat('cream',ST.CREAM,5),ST.rug_mat('plum',ST.PLUM,9)]
    L=[(-.2,1.6,10),(.9,1.9,60),(-1.2,1.9,-40),(.3,2.1,-5),(1.05,1.1,-30),(-.95,.95,25),(.15,.95,4),(-.1,2.3,40),(.75,1.45,80),(-.75,1.45,-75),(.22,1.42,-16),(-.70,1.30,12)]
    D=U.rug_heap(pile,L,ms); 
    for i,o in enumerate(D[-4:]):
        t0=(-.3,.0,.22,.50)[i]; U.key(o,'location',lambda t:(0,0,max(0,3.2-4.9*max(0,t-t0+.0)**2*1.6) if t<t0+.64 else 0),fr,fps); ST.linear(o)
E18=lambda t:curve([[0,0],[2.35,0],[2.85,1],[3.1,1],[3.5,.35]],t)
def heap_hands(t,w): return {'Left':world(dict(bagL(p=SBAG),p=(.17,-.20,.95)),w),'Right':world(eatR(max(.55,E18(t)),SBAG),w)}
CF=lambda x,y,z,tx,ty,tz,s,w:(x,y,z,tx,ty,tz,s,w)
under=dict(set='chamber')
SHOTS=[
 dict(id='S01',s=3.6,board=[1.9],name='One week later',size='Wide',what='The Rug Exchange. Every rug is still pulled. The clown is back on their feet, and back on the Cheetos.',litter=6,tick='a',tick0=1.0,vo=[],
  clown=clown(heading=-20,chew=[[0,1]],look_yaw=[[0,6]],look_pitch=[[0,5]],blinks=[1.2],face={'sad':[[0,.8]]},hands=eating(lambda t:eat(t,1.6,.1))),props=[('bag',bagfn()),puff(lambda t:eat(t,1.6,.1))],
  snake=dict(path=snake_up([[0,-.535],[1.5,-.535],[1.9,-.30],[3.0,.05],[3.6,.18]]),look_yaw=[[0,20]],look_pitch=[[0,-6]],blinks=[2.8]),
  cam=dict(at=[[0,(-1.5,-8.2,1.35)],[3.6,(-1.1,-6.4,1.35)]],look=[[0,(.1,3,2.55)],[3.6,(.15,3,2.05)]],lens=30,fstop=6,focus='c')),
 dict(id='S02',s=6.2,board=[1.6,5.0],name='We don\'t talk about it',size='Two-shot',what='The clown was a giant Cheeto. The manhole man was a rug. Only one of them is ready to talk.',litter=6,tick='a',vo=[('c21',.15),('m21',3.55)],
  clown=clown(look_yaw=[[0,24],[2.9,24],[3.4,-16]],look_pitch=[[0,-4],[1.6,-4],[2.2,4],[3.4,14]],blinks=[.9,3.2,5.1],face={'shock':[[0,.7],[3,.3]],'sad':[[0,.9]]},hands=eating(lambda t:.45)),props=[('bag',bagfn()),held(.45)],
  snake=dict(path=snake_up([[0,.20],[3.2,.24],[3.6,.36]]),look_yaw=[[0,34],[3.3,34],[3.7,-14],[5.3,-14],[5.7,-34]],look_pitch=[[0,-14],[3.3,-14],[3.7,-2]],blinks=[1.2,3.5,5.4],face={'frown':[[3.2,0],[3.7,.8]],'sad':[[0,.3]]}),
  fill=[(-.5,-3.2,1.9,.0,0,1.2,1.8,55)],cam=dict(at=[[0,(-.06,-3.45,1.32)],[6.2,(-.10,-3.05,1.28)]],look=[[0,(-.06,0,1.0)],[6.2,(-.10,0,1.0)]],lens=36,fstop=4)),
 dict(id='S03',s=7.0,board=[2.3,5.9],closeup=1,name='One thread',size='Close-up, slow push',what='Every rug in the world comes from one original thread. The sky goes dark when he says its name.',litter=6,tick='a',vo=[('m22',.05),('m23',4.95)],dim=[[4.7,1],[5.15,.55],[7,.55]],
  snake=dict(path=snake_up([[0,.45],[7,.50]],amp=.02),look_yaw=[[0,-20],[.5,24],[.95,6],[4.6,6],[5.0,2]],look_pitch=[[0,-4],[2.9,-6],[4.6,-2],[5.0,8],[5.6,4]],blinks=[.65,3.05,4.75],face={'frown':[[0,.3],[3.0,.9],[4.8,.4]],'shock':[[4.8,0],[5.2,.7]],'eyes_right':[[0,.8],[.4,0]],'eyes_left':[[.4,0],[.6,.8],[.95,0]]}),
  fill=[(.35,-1.7,1.0,HX,HY,1.0,1.1,30)],cam=dict(at=[[0,(-.20,-1.42,1.0)],[4.6,(-.28,-1.18,1.0)],[5.2,(-.42,-.96,1.0)],[7,(-.45,-.90,1.0)]],look=(HX+.02,HY,1.0),lens=48,fstop=2.6,focus='m',shake=[[4.9,0],[5.0,.008],[5.9,0]])),
 dict(id='S04',s=2.4,board=[1.2],closeup=1,name='The OMEGA Thread?!',size='Close-up',what='The clown stops chewing. That never happens.',litter=6,tick='a',vo=[('c22',.12)],dim=[[0,.55],[1.7,.55],[2.1,1]],
  clown=clown(look_yaw=[[0,-14]],look_pitch=[[0,6],[.3,-6]],blinks=[2.0],face={'shock':[[0,.3],[.25,1.2]]},hands=eating(lambda t:.72)),props=[('bag',bagfn()),('puff',lambda t,c:(held(.72)[1](t,c) if t<.35 else (lambda M,u:(Matrix.Translation((.1*u,-.3*u,.3*u-4.9*u*u))@M,1.))(held(.72)[1](.35,c)[0],t-.35)))],
  fill=[(-.7,-2.0,1.9,.70,.02,1.55,1.2,32)],cam=dict(at=[[0,(-.14,-1.42,1.60)],[2.4,(-.06,-1.22,1.60)]],look=(.67,-.04,1.54),lens=43,fstop=2.8)),
 dict(id='S05',s=4.7,board=[1.3,3.05,3.62],name='Bring snacks',size='Low wide',what='He slides back down. The clown holds the bag up, holds their nose, and jumps in after him.',litter=6,tick='a',tick0=6,vo=[('m24',.05)],
  clown=clown(at=(-.20,.02),heading=-40,move=hop,body='hop',look_yaw=[[0,-24],[1.8,-24],[2.4,-10]],look_pitch=[[0,16],[1.8,18],[2.6,0]],blinks=[.7,2.5],face={'smile':[[1.0,0],[1.6,.5],[2.4,.2]],'blink':[[2.7,0],[2.9,1]]},hands=hop_hands),props=[('bag',hop_bag)],
  snake=dict(path=snake_up([[0,.40],[1.95,.55],[2.15,.46],[3.0,-2.2]]),until=3.0,look_yaw=[[0,22]],look_pitch=[[0,-8],[1.6,-4]],blinks=[1.0],face={'smirk':[[0,.5],[1.3,1]]}),
  fill=[(-.5,-3.2,1.5,-.5,0,1.0,1.8,55)],cam=dict(at=[[0,(-1.35,-3.35,.78)],[4.7,(-1.20,-3.2,.74)]],look=[[0,(-.55,0,1.07)],[4.7,(-.60,0,1.06)]],lens=26.5,fstop=5.6)),
 dict(id='S06',s=5.4,board=[1.0,3.9],set='tunnel',name='How long ARE you?',size='Tracking wide',what='Down the tunnel. He slides along beside the clown, and the rest of him keeps coming out of the dark.',vo=[('c23',.35),('m25',3.0)],
  clown=clown(at=None,walk=((.35,0),WALK,None),heading=0,look_yaw=[[0,-8],[.3,-8],[1.0,-30],[2.6,-34],[3.4,-10]],look_pitch=[[0,2],[.4,2],[.9,14],[2.6,10],[3.4,0]],blinks=[.8,2.5,4.2],face={'shock':[[.6,0],[1.4,.7],[3.5,.3]]},hands=eating(lambda t:0)),props=[('bag',bagfn())],
  snake=dict(path=slink,rings=560,look_yaw=[[0,-14],[2.6,-14],[3.0,18],[4.6,18],[5.0,-14]],look_pitch=[[0,-2]],blinks=[1.1,2.8,4.7],face={'frown':[[2.7,0],[3.1,.7]]}),
  fill=[(.3,-5.0,1.7,-.1,-2.0,1.3,1.4,55),(.3,-8.2,1.9,-.1,-5.0,1.3,1.4,55)],cam=dict(at=[[0,(.50,-3.35,1.62)],[5.4,(.44,-3.25-WALK*5.4,1.60)]],look=[[0,(-.10,0,1.22)],[5.4,(-.10,-WALK*5.4,1.22)]],ease=0,lens=28,fstop=5.6)),
 dict(id='S07',s=4.6,board=[2.8],set='chamber',name='The door',size='Wide',what='At the end of the tunnel, an ancient door. Behind it, the Omega Thread. All they have to do is solve the puzzle.',vo=[('m26',1.45)],
  clown=clown(at=(1.02,-.2),heading=192,look_yaw=[[0,0],[3.4,18]],look_pitch=[[0,-6],[1.5,-16]],blinks=[1.],hands=eating(lambda t:0)),props=[('bag',bagfn())],
  snake=dict(path=crawl(-1.48,-.1,1.12,(.35,1,0),(-6.0,-4.4)),look_yaw=[[0,0],[1.2,0],[1.7,-34],[2.9,-34],[3.3,0]],look_pitch=[[0,-14]],blinks=[2.]),
  cam=dict(at=[[0,(-.25,-5.0,1.05)],[4.6,(-.12,-3.9,1.15)]],look=[[0,(.0,5,2.25)],[4.6,(.0,5,2.35)]],lens=26,fstop=7,focus='c')),
 dict(id='S08',s=2.8,board=[2.2],set='chamber',name='The puzzle',size='Insert, tilt down',what='It is the hardest puzzle in the rug business.',
  cam=dict(at=[[0,(-.3,.3,1.5)],[2.8,(-.1,.9,1.6)]],look=[[0,(0,5,4.7)],[.35,(0,5,4.7)],[1.6,(0,5,2.3)],[2.8,(0,5,2.25)]],lens=30,fstop=6,focus='look')),
 dict(id='S09',s=4.6,board=[3.4],closeup=1,set='chamber',name='I\'m gonna need more Cheetos',size='Close-up',what='The clown looks at the puzzle. The clown looks at the bag.',vo=[('c24',.05)],
  clown=clown(at=(.55,1.2),heading=180,look_yaw=[[0,6],[2.2,0]],look_pitch=[[0,-14],[2.1,-12],[2.6,16],[3.3,14],[3.7,-2]],blinks=[.5,2.3,4.2],face={'shock':[[0,.8],[2.2,.3]],'sad':[[0,.8]]},hands=eating(lambda t:0)),props=[('bag',bagfn())],
  snake=dict(path=crawl(-.22,.72,1.10,(.1,1,0),(-5.5,-4.)),look_yaw=[[0,0],[2.4,0],[2.8,-30]],look_pitch=[[0,-12],[2.4,-10],[2.8,2]],blinks=[1.5,3.4]),
  fill=[(1.3,3.0,2.1,.5,1.2,1.5,1.0,34)],cam=dict(at=[[0,(.38,3.15,1.60)],[4.6,(.42,2.80,1.60)]],look=(.32,1.2,1.50),lens=40,fstop=3.2,focus='c')),
 dict(id='S10',s=5.2,board=[1.0,4.2],closeup=1,set='chamber',name='Carry the rug',size='Close-up',what='Every Cheeto makes them a little bit smarter. The maths starts to appear.',vo=[('c25',.55)],
  clown=clown(at=(.45,1.75),heading=-8,chew=[[0,1]],look_yaw=[[0,-6],[1.2,-16],[2.4,14],[3.6,-8],[5,4]],look_pitch=[[0,-4],[1.5,-10],[3,-6],[4.6,-12]],blinks=[1.1,2.5,3.6],face={'frown':[[0,.6]],'eyes_up':[[0,.2],[1,.6]]},hands=eating(fast)),props=[('bag',bagfn()),puff(fast)],build=lambda c,fr,fps,s:U.maths((.45,1.72,1.62),(.36,-.05,1.55),fr,fps,lambda t:.10+.9*smooth((t-.2)/4.2)),
  fill=[(-.6,-.2,2.1,.45,1.75,1.5,1.0,30)],cam=dict(at=[[0,(.34,-.12,1.56)],[5.2,(.36,-.32,1.56)]],look=(.45,1.75,1.60),lens=40,fstop=3.6)),
 dict(id='S11',s=3.4,board=[1.5],closeup=1,set='chamber',name='I almost had it',size='Close-up',what='So close. Then the bag runs out, and so does the maths.',vo=[('c26',.55)],
  clown=clown(at=(.45,1.75),heading=-8,look_yaw=[[0,4],[.6,-8],[1.7,-6],[2.3,8]],look_pitch=[[0,-10],[.45,14],[1.0,-4],[1.7,-2],[2.5,-8]],blinks=[.5,1.9],face={'smile':[[0,.7],[.4,0]],'shock':[[.4,0],[.65,1.1],[1.8,.6]],'sad':[[.8,0],[1.6,1.2]]},hands=eating(lambda t:0,empty_hands)),props=[('bag',empty_bag)],build=lambda c,fr,fps,s:U.maths((.45,1.72,1.62),(.36,-.05,1.55),fr,fps,lambda t:1,drop=.75),
  fill=[(-.6,-.2,2.1,.45,1.75,1.5,1.0,30)],cam=dict(at=[[0,(.36,-.32,1.56)],[3.4,(.38,-.18,1.56)]],look=(.45,1.75,1.58),lens=36,fstop=3.6)),
 dict(id='S12',s=6.6,board=[.3,3.2,5.4],set='chamber',name='Nine hundred bags',size='Low wide',what='More Cheetos. More. More. The heap grows and the answer does not.',vo=[('m27',1.85),('c27',4.85)],build=heaps(),lit=0,
  clown=clown(at=HC,heading=-16,move=on_heap,body='sit',chew=[[0,1],[4.7,1],[4.85,0]],look_yaw=[[0,6],[3.0,6],[4.0,-22],[4.7,-22]],look_pitch=[[0,2],[3.8,2],[4.2,16]],blinks=[.9,2.6,4.1,6.2],face={'sad':[[1.2,0],[2.0,.9]],'shock':[[4.7,0],[5.0,.9]]},hands=sit_hands(lambda t:eat(t,.8,.1) if t<4.5 else 0)),props=[('bag',bagfn(SBAG)),puff(lambda t:eat(t,.8,.1),SBAG,lambda t:t<4.4)],
  snake=dict(path=crawl(-1.72,.55,[[0,1.10],[1.7,1.10],[2.2,1.22]],(.70,-.75,0),(-6.,-3.)),look_yaw=[[0,20],[1.9,20],[2.3,44]],look_pitch=[[0,-6],[2.2,-16]],blinks=[1.,3.4,5.2],face={'frown':[[0,.5]],'sad':[[4.8,0],[5.4,.8]]}),
  fill=[(-.8,-2.6,2.2,.0,1.4,1.5,1.8,75)],cam=dict(at=[[0,(-.10,-3.35,1.15)],[6.6,(-.05,-2.95,1.20)]],look=[[0,(.02,1.6,1.45)],[6.6,(.05,1.6,1.50)]],lens=27,fstop=6)),
 dict(id='S13',s=3.7,board=[2.1],closeup=1,set='chamber',name='I got nothing',size='Close-up',what='The clown gives up. Behind them, something clicks.',vo=[('c28',.15)],build=heaps(2),solved=2.95,
  clown=clown(at=HC,heading=-6,move=lambda t:Matrix.Translation((0,0,STAGE[2][2]+.02))@seated(t),body='sit',look_yaw=[[0,-8],[3.0,-8],[3.4,26]],look_pitch=[[0,2],[1.6,14],[2.8,18],[3.2,-4]],blinks=[.5,1.5,2.7],face={'sad':[[0,1.3],[2.9,1.2],[3.2,.2]],'shock':[[2.9,0],[3.2,1.]]},hands=sit_hands(lambda t:0)),props=[('bag',bagfn(SBAG))],
  fill=[(.5,-.3,2.5,HC[0],HC[1],1.8,1.0,32)],cam=dict(at=[[0,(1.80,-.20,1.92)],[3.7,(1.74,.10,1.90)]],look=(HC[0]+.16,HC[1],1.88),lens=40,fstop=4.5)),
 dict(id='S14',s=3.9,board=[.6,3.2],set='chamber',name='Correct',size='Insert, wide',what='One rug, minus one rug, is nothing. The door agrees.',solved=-1,door=lambda t:smooth((t-.95)/2.6)**1.2,threadfn=1,build=thread(th_rest),
  cam=dict(at=[[0,(.35,.4,1.55)],[3.9,(.05,1.7,1.55)]],look=[[0,(.35,5,2.15)],[1.2,(.2,5,2.1)],[3.9,(.05,5,1.95)]],lens=30,fstop=6,focus='look',shake=[[.8,0],[1.0,.009],[3.2,.007],[3.5,.016],[3.9,0]])),
 dict(id='S15',s=5.0,board=[1.4,4.4],set='chamber',door=1.,build=thread(th_rest),name='The Omega Thread',size='Wide',what='One golden thread, and every rug in the world hangs from it.',vo=[('m28',.45)],
  clown=clown(at=(.74,6.10),heading=214,look_yaw=[[0,0]],look_pitch=[[0,-12],[3.6,-10],[4.2,4]],blinks=[1.],hands=eating(lambda t:0)),props=[('bag',bagfn())],
  snake=dict(path=crawl(-.92,5.35,1.14,(.55,1,0),(-3.9,-1.6)),look_yaw=[[0,0],[2.6,0],[3.0,-50]],look_pitch=[[0,-18],[2.6,-14],[3.0,0]],blinks=[2.]),
  cam=dict(at=[[0,(.95,1.9,1.25)],[5.0,(.62,3.2,1.35)]],look=[[0,(.0,6.9,2.25)],[5.0,(.0,6.9,1.85)]],lens=28,fstop=6,focus='c')),
 dict(id='S16',s=3.4,board=[1.6,2.5],closeup=1,set='chamber',door=1.,build=thread(th_pull),name='Pull what? This?',size='Medium close-up',what='Of all the people in the world, the clown pulls it.',vo=[('c29',.15)],goldfn=lambda t:.20 if t<PT+.15 else .06+.16*abs(math.sin((t-PT)*17))*max(0,1-(t-PT-.15)/1.),
  clown=clown(at=(U.TX-.24,U.TY-.46),heading=180,look_yaw=[[0,18],[.8,18],[1.15,0]],look_pitch=[[0,-2],[1.1,0],[PT,8],[PT+.35,-24]],blinks=[.9,PT+.1],face={'smile':[[0,.6],[PT,.9],[PT+.3,0]],'shock':[[.0,.3],[PT+.1,.2],[PT+.4,1.3]]},hands=pull_hands),props=[('bag',bagfn())],
  snake=dict(path=crawl(1.12,5.75,1.20,(-.35,1,0),(3.9,-1.6)),look_yaw=[[0,24]],look_pitch=[[0,-2],[PT,-2],[PT+.4,-20]],blinks=[.6],face={'shock':[[.7,.3],[1.2,1.3]],'aa':[[1.3,0],[1.9,.8]]}),
  fill=[(-.6,8.6,2.0,.1,6.4,1.5,1.0,20)],cam=dict(at=[[0,(-.22,8.75,1.60)],[3.4,(-.14,8.50,1.60)]],look=(.32,6.4,1.50),lens=36,fstop=4,shake=[[PT,0],[PT+.1,.012],[3.4,.02]])),
 dict(id='S17',s=3.9,board=[1.15,2.2],name='All of them',size='Low wide',what='Up on the street, every rug in the shop leaves through the manhole.',litter=6,tick='d',tick0=-3.0,lid=lambda t:((0,0,-3.6),(0,0,0)),build=exodus,
  fill=[(-.6,-3.4,1.6,-.4,0,1.0,2.0,30)],cam=dict(at=[[0,(-1.55,-4.3,.80)],[3.9,(-1.45,-4.0,.78)]],look=(-.55,1.5,1.45),lens=25,fstop=7,focus=(-1,0,0),shake=[[.2,0],[.6,.008],[3.1,.010],[3.6,0]])),
 dict(id='S18',s=7.5,board=[.35,2.0,6.0],set='chamber',door=1.,nothread=1,name='Zero',size='Medium two-shot',what='A long silence under every rug in the world. One last Cheeto. And finally, much too late, it kicks in.',vo=[('m29',1.25),('c30',3.55)],build=buried,
  clown=clown(at=PC,heading=-10,move=seated,body='sit',chew=[[3.0,0],[3.1,1],[3.5,1],[3.6,0]],look_yaw=[[0,-4],[1.3,-4],[1.7,-34],[2.3,-34],[2.7,0],[5.4,0],[5.9,-28]],look_pitch=[[0,6],[2.6,8],[3.4,2],[3.8,-10],[5.6,-6]],blinks=[.75,1.5,2.5,3.5,6.9],face={'sad':[[0,1.2],[3.2,.8],[3.6,0]],'shock':[[3.4,0],[3.7,1.2],[5.4,.5]],'smile':[[5.3,0],[5.7,1]]},hands=heap_hands),props=[('puff',lambda t,c:held(max(.55,E18(t)),SBAG)[1](t,c) if t<2.95 else None)],
  snake=dict(path=lambda t:([V((MP[0],MP[1]+.9,-2.5+.35*k)) for k in range(5)]+[V((MP[0],MP[1]+.45,-.55)),V((MP[0],MP[1]+.12,-.05)),V((MP[0]+sway(t,.008)[0],MP[1],.46))],(.25,-1,0)),look_yaw=[[0,4],[.9,4],[1.3,30],[2.4,30],[2.9,4],[3.9,4],[4.3,34],[6.2,34],[6.7,0]],look_pitch=[[0,4],[1.2,-2],[6.2,-2],[6.8,12]],blinks=[.7,1.2,3.1,5.0,6.6],face={'frown':[[0,.7]],'sad':[[5.6,0],[6.4,1.]],'eyes_down':[[6.4,0],[6.8,.4]]}),
  fill=[(-.4,-1.9,1.7,-.2,1.5,.8,1.5,60)],cam=dict(at=[[0,(-.20,-1.70,1.12)],[3.3,(-.18,-1.45,1.10)],[7.5,(-.08,-1.15,1.08)]],look=[[0,(-.20,1.5,.80)],[7.5,(-.14,1.5,.84)]],lens=35,fstop=5,shake=[[.5,0],[.62,.010],[.85,0],[1.05,.012],[1.3,0]])),
]
START={}; _t=0
for s in SHOTS: START[s['id']]=_t; _t+=s['s']
TOTAL=_t
