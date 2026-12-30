"""dance.py : the four steps of the Shrimp Dance for any Actor, on the beat. They are arrest orders: Hands up. Get down. Little legs. Step back.
D=routine([(beat,'up'),(beat,'down'),...], b0=beat of the shot's second 0, ph=beats late, k=how big) -> dict(dance=..., hands=..., root=...) for an Actor. Steps: idle nod groove sway up down legs back freeze.
A step holds until the next one. 'back' hops backwards twice and stays there; 'home' comes forward again while grooving."""
import math
from mathutils import Vector
from motion import smooth
from beats import BT
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi
bump=lambda b,k=3.:math.exp(-(b%1)*k)
def tri(x): x%=1; return smooth(2*x) if x<.5 else smooth(2-2*x)
# ---- what the body does; b is beats since the step began (counted on the beat)
def idle(b): return dict(hip=(.008*sin(b*pi/2),0,-.004),knee=.25)
def nod(b): q=bump(b,3.5); return dict(hip=(0,0,-.012-.030*q),pelvis=(4*q,0,0),chest=(2+3*q,0,0),knee=.3)
def sway(b): s=sin(b*pi+pi/4); s=math.copysign(abs(s)**.6,s); return dict(hip=(.07*s,0,-.03-.03*bump(b)),pelvis=(2,-9*s,6*s),chest=(3,5*s,-4*s),knee=.35)
def groove(b):
    c=(b/2)%2; s=1 if c<1 else -1; u=smooth((c%1)*2.4); x=.14*(s*(2*u-1)); lift=sin(pi*min(1,(c%1)*2))*.10; L=(.04+max(0,x)*.9,0,lift if s<0 else 0,14); R=(.04+max(0,-x)*.9,0,lift if s>0 else 0,14)
    return dict(hip=(x,0,-.055-.035*bump(b)),pelvis=(6,-12*sin(b*pi/2-pi/4),10*sin(b*pi/2)),chest=(4+3*bump(b),7*sin(b*pi/2-pi/4),-12*sin(b*pi/2)),knee=.5,feet=dict(Left=L,Right=R))
def up(b): q=bump(b,3.); s=1 if int(b)%2==0 else -1; return dict(hip=(.03*s*q,0,-.02-.06*q),pelvis=(-3,-4*s*q,0),chest=(-6+5*q,3*s*q,4*s*q),knee=.45,feet=dict(Left=(.08,0,0,16),Right=(.08,0,0,16)))
def down(b): q=bump(b,3.); u=smooth(b/.35); return dict(hip=(.02*sin(b*pi),-.16*u,(-.30-.035*q)*u),pelvis=(30*u,0,3*sin(b*pi)),chest=((66+5*q)*u,0,5*sin(b*pi)),knee=.7,feet=dict(Left=(.10,0,0,24),Right=(.10,0,0,24)))
def legs(b):
    f=b*4; a=sin(f*pi); z=lambda s:(.07,0,.055*max(0,s*a),16); return dict(hip=(.025*a,-.05,-.10-.02*abs(a)),pelvis=(10,0,7*a),chest=(20,3*a,-5*a),knee=.55,feet=dict(Left=z(1),Right=z(-1)))
def back(b):
    u=min(b,2.); h=sin(pi*min(1,(u%1)*1.35)) if u<2 else 0; return dict(hip=(0,-.14,-.20+.03*h-.07*(b>=2)*math.exp(-(b-2)*3)),pelvis=(30,0,0),chest=(58,0,0),knee=.7,up=.13*max(0,h),feet=dict(Left=(.10,0,0,22,-18*h),Right=(.10,0,0,22,-18*h)))
def freeze(b): return dict(hip=(0,0,-.03),chest=(-4,0,0),knee=.4,feet=dict(Left=(.08,0,0,16),Right=(.08,0,0,16)))
BODY=dict(idle=idle,nod=nod,sway=sway,groove=groove,home=groove,up=up,down=down,legs=legs,back=back,freeze=freeze)
# ---- what the arms do, hung on the chest
def pose(t,a,f,frame='body'):
    c,_=a.chest(t); R=a.world(t).to_3x3(); C=a.chest(t)[1] if frame=='chest' else R; o={}
    for S,sx in(('Left',1),('Right',-1)): d=f(sx); o[S]=dict(at=c+C@V(d['at']),dir=C@V(d['dir']),palm=C@V(d['palm']),grip=d.get('grip',10),pole=R@V(d.get('pole',(sx*.9,.1,-.6))),thumb=d.get('thumb',10))
    return o
def a_swing(b): w=sin(b*pi/2); return lambda sx:dict(at=(sx*.21-.05*w,-.24-.12*sx*w,-.09+.10*sx*w),dir=(-sx*.25,-1,.45),palm=(-sx,0,.1),grip=58,pole=(sx*.8,.5,-.7))
def a_up(b): w=sin(b*pi); return lambda sx:dict(at=(sx*(.25+.03*sx*w),-.09,.40+.03*bump(b)),dir=(sx*(.22+.18*sx*w),-.10,1),palm=(0,-1,.1),grip=4+8*tri(b*2),pole=(sx*1.,.05,-.35))
def a_down(b): return lambda sx:dict(at=(sx*.075,-.20,.03+.01*sin(b*2*pi)),dir=(-sx*.15,-.35,.9),palm=(-sx*.9,-.2,0),grip=46,pole=(sx*.45,.1,-1))
def a_legs(b): return lambda sx:dict(at=(sx*(.15+.02*sin(b*8*pi+sx)),-.33,.085+.045*sin(b*8*pi+(sx>0)*pi)),dir=(-sx*.1,-.62,-.75),palm=(0,.8,-.5),grip=8+50*tri(b*4+(sx>0)*.5),pole=(sx*1.,.0,-.2))
def a_hang(b): return lambda sx:dict(at=(sx*.23,-.05,-.50),dir=(0,-.1,-1),palm=(-sx,0,0),grip=26,pole=(sx*.3,1,0))
ARMS=dict(idle=a_hang,nod=a_hang,sway=a_swing,groove=a_swing,home=a_swing,up=a_up,down=a_down,legs=a_legs,back=a_down,freeze=a_up); FR=dict(down='chest',back='chest',legs='chest')
def blend(x,y,u):
    f=lambda a,c,n:tuple(p+(q-p)*u for p,q in zip(tuple(a or ())+(0,)*n,tuple(c or ())+(0,)*n))[:n]; o={k:f(x.get(k),y.get(k),3) for k in('hip','pelvis','chest')}; o['up']=x.get('up',0)*(1-u)+y.get('up',0)*u; o['knee']=x.get('knee',.35)*(1-u)+y.get('knee',.35)*u; o['feet']={S:f(x.get('feet',{}).get(S),y.get('feet',{}).get(S),5) for S in('Left','Right')}; return o
BACK=.30            # metres to a hop
def routine(seq,b0=0.,ph=0.,k=1.,blend_=.42,arms=None,start=0.):
    """seq in the same beats as b0"""
    seq=sorted(seq); beat=lambda t:b0+t/BT-ph
    def at(t):
        b=beat(t); i=max([j for j,(q,_) in enumerate(seq) if b>=q-blend_/2] or [0]); u=smooth((b-seq[i][0]+blend_/2)/blend_) if i else 1.; return b,i,u
    big=lambda d:d if k==1 else {**d,**{n:tuple(x*k for x in d[n]) for n in('hip','pelvis','chest') if n in d}}
    def body(j,b): n=seq[j][1]; q=max(0,b-seq[j][0]) if n in('down','back','legs') else b; return big(BODY[n](q))
    def dance(t): b,i,u=at(t); x=body(i,b); return x if u>=1 else blend(body(i-1,b),x,u)
    def arm(j,b,t,a): n=seq[j][1]; return pose(t,a,ARMS[n](b),FR.get(n,'body'))
    def hands(t,a):
        b,i,u=at(t); o=arm(i,b,t,a)
        if u<1:
            q=arm(i-1,b,t,a)
            for S in o: x,y=q[S],o[S]; o[S]={**y,**{n:x[n].lerp(y[n],u) for n in('at','dir','palm','pole')},'grip':x['grip']*(1-u)+y['grip']*u}
        if arms: o.update({S:h for S,h in arms(t,a).items() if h})
        return o
    def root(t):
        b=beat(t); y=start
        for q,n in seq:
            if n=='back' and b>q: v=min(2.,b-q); y+=BACK*(int(v)+smooth(min(1,(v%1)*1.35)) if v<2 else 2)
            if n=='home' and b>q: y*=1-smooth((b-q)/3.)
        return (0,y,0)
    return dict(dance=dance,hands=hands,root=root)
