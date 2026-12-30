"""RUG COURT. 24 pictures a second, metres and seconds. c = the clown, d = Dennis, j = Judge Berber, p = the prosecutor.
Hands are given from the middle of the chest: [out to that side, forward, up] in metres, or world=1 for places in the room."""
import bpy, math
from mathutils import Vector, Matrix, Quaternion
from motion import curve, smooth
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi
def seq(*k): return [list(x) for x in k]
def ev(v,t): return v(t) if callable(v) else curve(v,t) if isinstance(v[0],(list,tuple)) else v
def H(at,dir=(0,1,.2),palm=(-1,0,0),grip=20,w=1.,pole=(.7,-.3,-.8),**k): return dict(at=at,dir=dir,palm=palm,grip=grip,w=w,pole=pole,**k)
def hands(**S):
    """R=..., L=...: each an H(), with values that may move in time"""
    def go(t,a):
        W=a.world(t); M=W.to_3x3(); P0=a.solve(t)[1]['Hips']-a.head['Hips']; c=a.head['Spine2']+V((P0.x,P0.y,0)); o={}
        for n,h in S.items():
            sx=1 if n=='L' else -1; f=lambda v:V((sx*v[0],-v[1],v[2])); g=lambda x:x if not callable(x) and not isinstance(x,list) else ev(x,t); at=ev(h['at'],t)
            o['Left' if n=='L' else 'Right']=dict(at=V(at) if h.get('world') else W@(c+f(at)),dir=M@f(ev(h['dir'],t)),palm=M@f(ev(h['palm'],t)),pole=M@f(h['pole']),grip=g(h['grip']),w=g(h['w']),point=h.get('point'))
        return o
    return go
def P(at,yaw,**k): d=dict(te=[],clip='77_02',t0=2.0+at[0]%2,time=.5,at=at,yaw=yaw,lean=lambda t:(1.5+1.*sin(t*2.1+at[1]),0),face={}); d.update(k); return d
mix=lambda a,b,u:[x+(y-x)*u for x,y in zip(a,b)]
at_=lambda *p,w=.9:lambda t:(V(p),w)
def looks(*k,w=.9):
    """[(time, point)...]: quick head turns between places"""
    def go(t):
        p=V(k[0][1])
        for s,q in k[1:]: p=p.lerp(V(q),smooth((t-s)/.28))
        return p,w
    return go
# ---- places
CP,DP=(-1.95,-1.05),(-1.12,-1.05); JUDGE=(0,4.35,2.0); BENCH=(0,4.35)
# ---- eating Cheetos: right hand from the bag to the mouth, arriving at each time in te
def to_mouth(t,te): return max([0]+[smooth((t-e+.45)/.36)-smooth((t-e-.16)/.4) for e in te])
def snack(te,bag=(.10,.30,-.08)): return hands(L=H(list(bag),(-.25,1,.15),(-1,.1,.1),38),R=H(lambda t:mix([.06,.31,.09],[.115,.268,.165],to_mouth(t,te)),lambda t:mix((-.3,.5,-1),(-.60,-.30,1),to_mouth(t,te)),lambda t:mix((0,-1,-.4),(-.35,-1,-.4),to_mouth(t,te)),40,pole=(.8,.0,-1)))
def munchy(t0,t1): return [[t0+.16*i,(0,1)[i%2]*.9] for i in range(max(2,int((t1-t0)/.16)))]+[[t1,0]]
def CL(te=(),at=CP,yaw=180,**k): return P(at,yaw,**{**dict(hands=snack(te),te=list(te),look=at_(*JUDGE)),**k})
# ---- the judge and the gavel
def gav(bangs=(),wig=None):
    def lift(t): return max([0]+[smooth((t-b+.42)/.26)*(1-smooth((t-b+.07)/.07)) for b in bangs])
    def go(t,a):
        u=lift(t); o=hands(R=H([-.40+.03*u,4.00+.04*u,1.525+.20*u],(.12,1,.05+.9*u),(-1,0,-.15),70,world=1,pole=(1,.0,-.4)),L=H([.34,3.98,1.475],(-.4,1,-.05),(0,0,-1),10,world=1,pole=(1,0,-.4)))(t,a)
        if wig: v=smooth((t-wig)/.35); w=hands(L=H([.15,.15,.43],(-.6,-.45,.35),(-.3,-.3,-1),14,pole=(1,.2,.1)))(t,a)['Left']; o['Left']={k:(o['Left'][k].lerp(w[k],v) if isinstance(w[k],V) else o['Left'][k]*(1-v)+w[k]*v) for k in w}
        return o
    go.lift=lift; return go
def JU(bangs=(),wig=None,**k): return P(BENCH,0,**{**dict(z=.42,hands=gav(bangs,wig),lean=lambda t:(9+1.*sin(t*1.7),0),look=at_(CP[0],CP[1],1.55)),**k})
NO=Quaternion()
def slide(f): return lambda t:(V(f(t)),NO)
PRES=dict(R=H([.52,.12,.02],(1,.35,.15),(0,.5,1),8,pole=(.5,-.6,-.7)))     # her left or right hand shows the exhibit
def show(t0,side='L',up=.02): return hands(**{side:H([.50,.16,up],(1,.45,.15),(0,.5,1),8,pole=(.3,-.6,-.8),w=lambda t:smooth((t-t0)/.3))})
def fly(t,bonk=(.42,1.66,2.86)):
    """round and round the lamp, head first into it on every word"""
    a=-.95+t*1.55; b=max(smooth((t-x+.30)/.28)*(1-smooth((t-x-.02)/.35)) for x in bonk); r=.98-.56*b; return a,r,b
def orbit(t):
    from court import LAMP
    a,r,b=fly(t); p=LAMP+V((cos(a)*r,sin(a)*r,-1.62+.06*sin(t*9)+.02*b)); q=Quaternion((0,0,1),a-pi/2)@Quaternion((1,0,0),math.radians(26-10*b)); return p,q
def fall(t0,d=.62):
    """the carpet goes, and so do the feet"""
    def go(t): u=max(0,(t-t0)/d); a=min(1.55,1.75*u*u+.25*u); return V((0,-.55*min(1,u)**1.3,.10*sin(min(1,u)*pi)-.95*min(1.25,u)**2.2)),Quaternion((1,0,0),-a)
    return go
FL=lambda x,y,z,to,s,w:((x,y,z),to,s,w,(1.,.90,.76))
JF=[FL(-1.0,2.3,2.6,(0,4.35,1.95),.8,26)]; TF=[FL(-.4,.9,2.4,(-1.5,-1.05,1.5),1.0,34)]; RF=[FL(.7,-.4,2.6,(1.2,2.1,1.4),1.,38)]
BITE8=[(1.35,.0,-.36,.11),(2.05,.06,-.28,.12),(2.75,.12,-.44,.13),(3.5,.21,-.32,.13),(4.3,.29,-.46,.14),(5.1,.37,-.33,.14),(5.7,.44,-.44,.14)]
def exhibit(i,letter,k,vo,b0,b1,face_):
    T=(.80,1.02,1.24); return dict(id=f'S{i}',s=1.92,board=[(.62,1.10,1.6)[i-10]],name=f'Exhibit {letter}',size='Same angle, fast',vo=[(vo,.05)],
        what={10:'"Exhibit B!" Gone.',11:'"Exhibit C!" Gone.',12:'"Exhibit D!" Gone. Dennis is getting rounder.'}[i],rack=dict(k=k,letter=letter,bites=[(.42,-.45,.52,T[0]),(.38,-1.2,.62,T[0]+.05),(-.05,-.55,.55,T[1]),(-.1,-1.25,.60,T[1]+.05),(-.5,-.5,.62,T[2]),(-.5,-1.2,.66,T[2]+.05),(0,-1.55,.9,T[2]+.05)]),
        p=P((.42,1.85),12,look=looks((0,(1.2,-1.,1.5)),(1.15,(1.7,1.25,1.5))),hands=show(-.3),face={'smile':seq([0,.5],[.9,.4],[1.1,0]),'shock':seq([1.05,0],[1.3,face_]),'gape':seq([1.2,0],[1.45,.7*face_])}),
        d=P((2.75,1.72),-55,fling=slide(lambda t:(-1.15*smooth((t-.55)/.75),.0,0)),lean=lambda t:(5+16*max([0]+[1-abs(t-x)/.13 for x in T]),0),look=lambda t:(V((1.45,2.2,1.4)).lerp(V((1.4,-1.,1.5)),smooth((t-1.45)/.2)),.8),belly=(b0,b1,1.0),face={'gape':[[.6,0],[.72,1.],[.82,.1],[.94,1.],[1.04,.1],[1.16,1.],[1.26,0]],'perk':[[0,.6]],'smile':seq([1.4,0],[1.6,.4])},chew=[(1.32,3)],wing=lambda t:(.80-.25*sin(pi*min(1,t/1.4)),8*sin(t*30)*(t<1.4))),
        fill=RF,cam=dict(at=(1.45,-.85,1.50),look=(1.38,2.1,1.28),lens=30,fstop=8,focus=(1.45,2.0,1.4)))
SHOTS=[
 dict(id='S01',s=4.6,board=[2.6],name='All rise',size='Wide, low, down the carpet',vo=[('b1',.5)],what='A grand courtroom where the witnesses, the evidence and the jury are all rugs. "All rise! Rug Court is now in session!"',
  c=CL([1.4,3.0]),p=P((1.45,-1.05),180,look=at_(*JUDGE)),j=JU(look=at_(0,-3,1.3),lean=lambda t:(4,0)),
  cam=dict(at=[[0,(0,-4.9,.80)],[4.6,(0,-3.75,.95)]],look=[[0,(0,3.5,1.85)],[4.6,(0,3.5,2.05)]],lens=23,fstop=11,focus=(0,2,1.5))),
 dict(id='S02',s=5.9,board=[2.2],name='Nine hundred counts',size='Judge, low',vo=[('j1',.2)],what='Judge Berber, in a wig made of pure wool. "Cheeto Clown. You are charged with nine hundred counts of rug pulling. How do you plead?"',
  j=JU(face={'frown':seq([0,.3],[1.3,.5],[4.5,.7]),'shock':seq([4.5,0],[5.,.3])},blinks=[1.25,4.4]),fill=JF,cam=dict(at=[[0,(-.42,1.75,1.52)],[5.9,(-.34,2.02,1.56)]],look=(-.03,4.3,1.93),lens=42,fstop=4,focus='j')),
 dict(id='S03',s=2.8,board=[.85],name='How do you plead?',size='Close-up',vo=[('c1',1.15)],what='The clown thinks about it, with a Cheeto. "Crunchy!"',
  c=CL([.72],look=lambda t:(V(JUDGE).lerp(V((-.6,2.,2.6)),smooth((t-.3)/.2)-smooth((t-.95)/.15)),.8),face={'mm':seq([.74,0],[.8,.8],[.9,.1],[1.0,.7],[1.12,0]),'smile':seq([.9,0],[1.3,1.]),'shock':seq([.9,0],[1.2,.4])},blinks=[.45,2.45]),fill=TF,
  cam=dict(at=[[0,(-1.62,.62,1.50)],[2.8,(-1.66,.50,1.50)]],look=(-1.93,-1.05,1.47),lens=43,fstop=4,focus='c')),
 dict(id='S04',s=4.6,board=[1.25],name='Meet Dennis',size='Two shot',vo=[('d1',.3)],what='His lawyer pops up from under the table. "Dennis, Your Honor! For the defense. I\'m a moth."',
  c=CL([3.9],look=looks((0,JUDGE),(.35,(-1.1,-.9,1.55)),(2.2,JUDGE)),face={'smile':seq([.6,0],[1.,.7]),'shock':seq([.1,0],[.3,.5],[1.,0])},blinks=[.55,2.9]),
  d=P(DP,180,fling=slide(lambda t:(0,0,-1.0*(1-smooth((t-.02)/.28))+.07*max(0,sin((t-.22)*9))*math.exp(-3*max(0,t-.22))*(t>.22))),look=looks((0,JUDGE),(1.75,(-1.9,.1,1.5)),(3.0,(-.6,2.5,1.75))),face={'perk':seq([0,-.2],[.4,1.],[1.2,.3],[3.2,.3],[3.5,1.]),'smile':seq([.3,.2],[1.3,.5],[3.7,.6],[4.,1.])},blinks=[1.45,2.75,4.1],belly=0,hands=hands(L=H([.16,.36,.10],(-.1,.5,1),(0,1,0),6,w=lambda t:smooth((t-.45)/.25)-smooth((t-2.4)/.4)),R=H([.04,.17,.00],(-.8,.3,.4),(0,-1,0),14,w=lambda t:smooth((t-3.0)/.3)))),
  fill=TF,cam=dict(at=[[0,(-1.42,1.12,1.50)],[4.6,(-1.44,.98,1.50)]],look=(-1.50,-1.05,1.40),lens=32,fstop=5.6,focus='d')),
 dict(id='S05',s=2.3,board=[1.0],name='I can see that',size='Judge, flat',vo=[('j2',.5)],what='"I can see that."',
  j=JU(look=at_(DP[0],DP[1],1.55),blinks=[.25,2.0],face={'frown':[[0,.25]],'sad':[[0,.2]]}),fill=JF,cam=dict(at=(-.38,1.85,1.54),look=(-.03,4.3,1.93),lens=44,fstop=4,focus='j')),
 dict(id='S06',s=4.9,board=[2.6],name='Exhibit A',size='Medium wide',vo=[('p1',.2)],what='The prosecutor means business. "Exhibit A! The very rug this clown pulled!"',
  p=P((.42,1.72),14,look=looks((0,(2.6,-1.,1.4)),(1.5,(1.5,1.35,1.4)),(2.7,(-1.9,-1.05,1.5))),hands=hands(L=H([.50,.16,.06],(1,.45,.15),(0,.5,1),8,pole=(.3,-.6,-.8),w=lambda t:smooth((t-.1)/.3)),R=H([.14,.50,.12],(.15,1,.05),(-1,0,-.3),[[0,8]],w=lambda t:smooth((t-2.6)/.25))),face={'frown':seq([0,.3],[2.6,.7]),'smile':seq([0,.3],[1.5,.4],[2.5,0])},blinks=[1.45,4.3]),
  fill=RF,cam=dict(at=[[0,(1.05,-1.15,1.52)],[4.9,(1.05,-.90,1.52)]],look=(1.08,2.1,1.28),lens=31,fstop=8,focus='p')),
 dict(id='S07',s=3.9,board=[2.6],name='May I inspect the evidence?',size='Close, side on',vo=[('d2',.3)],what='Dennis gets very close to the rug. His antennae stand up. "May I... inspect the evidence?"',
  d=P((.40,1.93),97,lean=lambda t:(8+7*smooth((t-1.2)/1.2),0),look=at_(1.02,1.98,1.55),face={'perk':seq([0,-.2],[.8,1.],[1.2,.7],[2.4,1.3]),'shock':seq([.6,0],[1.2,.8],[2.3,.4],[2.9,1.]),'smile':seq([2.8,0],[3.4,.9])},blinks=[.35,1.45]),fill=RF,
  cam=dict(at=[[0,(1.35,.05,1.60)],[3.9,(1.28,.32,1.60)]],look=(.86,1.95,1.60),lens=40,fstop=5.6,focus='d')),
 dict(id='S08',s=6.2,board=[4.6],name='This rug cannot be silenced',size='Her in front, him behind',vo=[('p2',.2)],what='"This rug has seen everything. This rug... cannot be silenced!" Behind her, Dennis is silencing it.',
  rack=dict(k='a',letter='A',bites=[(x-.62,z,r+.05,t) for t,x,z,r in BITE8]),
  p=P((2.12,.62),-8,look=at_(1.75,-.9,1.5),hands=hands(R=H(lambda t:[.16+.03*sin(t*3),.34,.02+.04*sin(t*5)],(0,.6,1),(-.5,.5,.4),12,w=lambda t:smooth((t-.2)/.4)),L=H(lambda t:[.10,.30,.02],(-.3,.4,1),(0,-1,0),30,w=lambda t:smooth((t-3.0)/.4))),face={'frown':seq([0,.4],[3.0,.4],[3.5,.8]),'sad':seq([0,.5],[2.8,.3],[3.2,0])},blinks=[1.75,2.95,4.7]),
  d=P((.36,1.80),116,fling=slide(lambda t:(.44*smooth((t-1.2)/4.4) if 0 else .40*max(0,min(1,(t-1.3)/4.3)),0,0)),lean=lambda t:(14+7*max([0]+[1-abs(t-b[0])/.16 for b in BITE8]),0),look=lambda t:(V((1.0+.44*max(0,min(1,(t-1.3)/4.3)),2.1,1.52)).lerp(V((1.9,.5,1.45)),(smooth((t-3.0)/.1)-smooth((t-3.35)/.1))),.9),belly=(.0,.15,3.),chew=[(1.5,9)],face={'gape':[k for b in BITE8 for k in([b[0]-.16,0],[b[0]-.04,.9],[b[0]+.05,0])],'perk':[[0,1.]],'shock':[[0,.4]]}),
  fill=RF,cam=dict(at=[[0,(1.62,-.92,1.50)],[6.2,(1.60,-.84,1.50)]],look=(1.52,1.2,1.44),lens=33,fstop=11,focus='p')),
 dict(id='S09',s=4.0,board=[2.3],name='What rug?',size='Medium',vo=[('d3',2.0)],what='She turns round. There is a hole in Exhibit A. It is exactly the shape of Dennis. "What rug?"',
  rack=dict(k='a',letter='A',shape=.52),p=P((.34,1.74),38,look=looks((0,(1.5,-1.,1.5)),(.35,(1.45,1.45,1.55)),(2.9,(1.4,1.4,1.25))),lean=lambda t:(1-6*smooth((t-.6)/.2),0),face={'shock':seq([.45,0],[.7,1.]),'gape':seq([.6,0],[.9,.8],[3.,1.])},blinks=[1.6]),
  d=P((1.45,2.56),0,look=looks((0,(.3,1.6,1.5)),(1.75,(1.3,-1.,1.5)),(3.2,(.38,1.6,1.5))),belly=.18,chew=[(0,1.75),(3.1,9)],face={'smile':seq([2.8,.0],[3.2,.8]),'perk':[[0,.5]]},blinks=[1.2,3.05],wing=lambda t:(.12,0)),
  fill=RF,cam=dict(at=[[0,(1.12,-.78,1.52)],[4,(1.18,-.60,1.52)]],look=(1.12,2.1,1.36),lens=31,fstop=9,focus='d')),
 exhibit(10,'B','b','p3a',.18,.40,.8),exhibit(11,'C','c','p3b',.40,.65,1.),exhibit(12,'D','d','p3c',.65,.90,1.2),
 dict(id='S13',s=5.6,board=[1.3],name='The star witness',size='Medium',vo=[('p4',.1)],what='"I call my star witness. The doormat. Tell the court what you saw."',
  p=P((-1.28,2.42),-30,look=looks((0,(-.8,-1.,1.5)),(1.35,(-2.5,3.3,1.25)),(2.3,(-.8,-1.,1.5)),(3.5,(-2.5,3.3,1.25))),lean=lambda t:(2+8*smooth((t-3.6)/.4),0),hands=hands(R=H([.46,.20,-.02],(1,.45,.1),(0,.5,1),8,pole=(.3,-.6,-.8),w=lambda t:smooth((t-1.1)/.3))),face={'smile':seq([0,.6],[2.4,.6],[3.6,.2]),'sad':seq([3.4,0],[3.9,.5])},blinks=[1.4,3.45]),
  fill=[FL(-1.4,.7,2.5,(-2.2,3.1,1.2),1.,36)],cam=dict(at=[[0,(-1.72,.05,1.50)],[5.6,(-1.80,.42,1.46)]],look=(-1.98,3.1,1.24),lens=32,fstop=8,focus='p')),
 dict(id='S14',s=4.2,board=[1.2,2.7],name='The testimony',size='Close-up',vo=[('d4',2.0)],what='The doormat says nothing. For a while. Then Dennis slides in: "Objection." Chomp.',bite=dict(at=(-2.20,3.38,1.20),r=.33,t=3.30),
  d=P((-1.80,2.80),-125,fling=slide(lambda t:(1.1*(1-smooth((t-1.35)/.45)),0,0)),lean=lambda t:(5+27*smooth((t-3.12)/.16)-22*smooth((t-3.5)/.4),0),look=lambda t:(V((-2.4,1.6,1.5)).lerp(V((-2.3,3.4,1.2)),smooth((t-2.9)/.15)-smooth((t-3.5)/.2)),.9),belly=.95,face={'gape':seq([3.02,0],[3.18,1.2],[3.32,0]),'perk':[[0,.8]]},chew=[(3.5,9)],blinks=[1.9,2.85]),
  fill=[FL(-1.6,1.3,2.5,(-2.4,3.3,1.2),1.,30)],cam=dict(at=[[0,(-2.36,1.42,1.42)],[2.0,(-2.36,1.60,1.40)]],look=[[0,(-2.50,3.35,1.10)],[1.3,(-2.50,3.35,1.10)],[1.8,(-2.18,3.2,1.24)]],lens=36,fstop=8,focus=(-2.3,3.3,1.2),shake=[[3.24,0],[3.32,.025],[3.7,0]])),
 dict(id='S15',s=2.3,board=[1.1],name='That was a witness',size='Close-up',vo=[('p5',.2)],what='"That was a WITNESS!"',bite=dict(at=(-2.20,3.38,1.20),r=.33,t=-1),
  p=P((-1.28,2.42),-8,look=at_(-1.05,-.5,1.5),lean=lambda t:(2+7*smooth((t-.7)/.12),0),face={'frown':[[0,1.]],'shock':seq([0,.8],[.8,1.]),'gape':seq([.8,0],[.95,.5],[1.6,.5],[1.8,.1])},hands=hands(L=H([.22,.40,.20],(.0,.2,1),(-.6,.6,0),34),R=H([.22,.40,.20],(.0,.2,1),(-.6,.6,0),34))),
  fill=[FL(-1.6,.9,2.4,(-1.3,2.4,1.4),.9,22)],cam=dict(at=[[0,(-1.02,.98,1.42)],[2.3,(-1.06,1.16,1.42)]],look=(-1.36,2.42,1.43),lens=34,fstop=5.6,focus='p',shake=[[.75,0],[.95,.012],[1.8,0]])),
 dict(id='S16',s=7.0,board=[2.6,6.3],name='The closing argument',size='Low, slow push',vo=[('d5',.2)],what='"My client is innocent! And I can prove it, because..." He notices something above him. "...lamp."',
  d=P((-.55,.95),92,look=lambda t:(V((2.6,.9,1.35)).lerp(V((1.2,1.0,2.75)),smooth((t-4.35)/.7)),.95),belly=1.,lean=lambda t:(3-6*smooth((t-4.4)/.8),0),hands=hands(R=H(lambda t:[.18,.44,.10+.05*sin(t*6)],(0,.5,1),(-1,0,0),lambda t:34,w=lambda t:smooth((t-.2)/.3)-smooth((t-4.6)/.8)),L=H([.05,.17,.02],(-.8,.3,.3),(0,-1,0),14,w=lambda t:smooth((t-.4)/.3)-smooth((t-4.6)/.8))),face={'perk':seq([0,.2],[4.3,.2],[5.0,1.5]),'shock':seq([4.3,0],[5.,1.2]),'smile':seq([5.6,.0],[6.2,.7])},blinks=[1.0,2.15,3.9],wing=lambda t:(1-.75*smooth((t-5.3)/1.2),5*sin(t*38)*smooth((t-5.6)/.6))),
  fill=[FL(2.2,-.4,2.4,(-.5,.95,1.4),1.,34)],cam=dict(at=[[0,(2.05,.50,1.25)],[7,(1.75,.55,1.20)]],look=[[0,(-.5,.95,1.52)],[4.5,(-.5,.95,1.52)],[5.8,(-.45,1.0,2.08)]],lens=27,fstop=8,focus='d')),
 dict(id='S17',s=4.4,board=[1.15],name='Lamp',size='Looking up',vo=[('d6',.3)],what='"Lamp! Lamp! Lamp!" Bonk. Bonk. Bonk.',swing=(.42,1.66,2.86),
  d=dict(clip='77_02',t0=2.,time=.8,at=(0,0),yaw=0,fling=orbit,floor=False,belly=1.,look=lambda t:(V((-.25,1.35,2.95)),.6),hands=hands(R=H([.26,.34,.16],(-.3,1,.5),(-1,0,0),8),L=H([.26,.34,.16],(-.3,1,.5),(-1,0,0),8)),face={'perk':[[0,1.4]],'shock':[[0,1.2]],'smile':[[0,.9]]},blinks=[.46,1.70,2.90],wing=lambda t:(0,-6+34*sin(t*44))),
  cam=dict(at=(-.9,-1.75,1.35),look=(-.25,1.35,2.62),lens=25,fstop=8,focus=(-.25,1.35,2.9))),
 dict(id='S18',s=3.2,board=[1.6],name="That's my lawyer",size='Close-up',vo=[('c2',1.2)],what='The clown watches him go round. "That\'s my lawyer."',
  c=CL([.55,2.75],look=lambda t:(V((-.25+.9*cos(t*2),1.35+.9*sin(t*2),2.9)).lerp(V((-1.6,.8,1.5)),smooth((t-1.05)/.2)-smooth((t-2.3)/.2)),.85),face={'smile':seq([0,.4],[1.,1.]),'mm':seq([.6,0],[.7,.8],[.82,.1],[.94,.7],[1.1,0])},blinks=[1.1,2.3]),fill=TF,
  cam=dict(at=[[0,(-1.60,.72,1.40)],[3.2,(-1.65,.55,1.42)]],look=(-1.93,-1.05,1.50),lens=40,fstop=4,focus='c')),
 dict(id='S19',s=3.6,board=[1.8],name='The verdict',size='Judge',vo=[('j3',.1)],what='Judge Berber gives up. "Has the jury reached a verdict?"',
  j=JU(look=looks((0,(-.25,1.35,2.9)),(.75,(3.6,1.0,1.2))),face={'frown':[[0,.4]],'sad':seq([0,.6],[1.,.1])},blinks=[.7,3.0]),fill=JF,cam=dict(at=(.42,1.85,1.56),look=(.05,4.3,1.93),lens=42,fstop=4,focus='j')),
 dict(id='S20',s=5.2,board=[.35,3.9],name='Hung jury',size='Pan along the jury box',vo=[('d7',1.3)],what='The jury box is empty. Almost. "Hung jury, Your Honor." Burp. "Delicious."',jurors=False,
  d=P((3.66,.07),-90,z=-.36,look=looks((0,(0,4.,1.9)),(2.55,(1.6,.6,1.4)),w=.8),belly=1.35,chew=[(0,1.25)],face={'puff':seq([3.25,0],[3.5,.8],[3.6,0]),'gape':seq([3.55,0],[3.62,.5],[3.85,0]),'smile':seq([3.9,.1],[4.4,1.]),'perk':[[0,.4]]},blinks=[1.9,3.55,3.8],hands=hands(R=H([.06,.27,-.13],(-.7,.4,0),(0,-1,0),14),L=H([.06,.27,-.10],(-.7,.4,0),(0,-1,0),14))),
  fill=[FL(1.6,-.3,2.6,(3.7,.6,1.1),1.,38)],cam=dict(at=[[0,(2.05,1.55,1.85)],[1.5,(1.85,.42,1.52)],[5.2,(2.02,.36,1.50)]],look=[[0,(4.1,2.0,.75)],[1.5,(3.7,.18,1.10)]],lens=30,fstop=8,focus='d')),
 dict(id='S21',s=7.6,board=[4.3,6.2],name='Case dismissed',size='Judge',vo=[('j4',.2)],what='"No evidence. No witness. No jury. Case dismissed!" Two antennae rise towards the wool wig. "Don\'t even think about it."',jurors=False,
  j=JU([4.45],5.75,look=looks((0,(1.45,2.1,1.5)),(1.4,(-2.5,3.,1.2)),(2.55,(3.6,1.,1.2)),(3.55,(0,-1.5,1.5)),(5.2,(.27,2.9,1.55))),face={'frown':seq([0,.4],[3.7,.8],[4.8,.3],[5.4,.9]),'gape':seq([4.2,0],[4.45,.25],[4.8,0])},blinks=[1.45,2.6,5.0]),
  d=P((.0,2.80),178,fling=slide(lambda t:(0,0,-.72+.46*smooth((t-4.85)/.9))),look=at_(0,4.35,2.12),belly=1.35,face={'perk':seq([0,.2],[5.4,1.2])}),
  fill=JF,cam=dict(at=[[0,(-.30,1.45,1.62)],[7.6,(-.26,1.62,1.62)]],look=[[0,(.02,4.3,1.86)],[4.7,(.02,4.3,1.86)],[5.6,(.10,4.3,1.83)]],lens=42,fstop=7,focus='j',shake=[[4.40,0],[4.46,.012],[4.75,0]])),
 dict(id='S22',s=5.8,board=[2.5,4.85],name='An outrage',size='Medium',vo=[('p6',.1)],what='"This is an outrage! That clown is a menace to every rug in—" The carpet leaves. So does she.',jurors=False,yank=4.62,
  p=P((0,.92),4,fling=fall(4.68),look=looks((0,(.1,-1.6,1.45)),(1.85,(-1.9,-1.0,1.5)),(2.9,(.1,-1.6,1.45))),hands=hands(L=H(lambda t:[.18+.35*smooth((t-4.66)/.15),.42-.1*smooth((t-4.66)/.15),.10+.30*smooth((t-4.66)/.15)+.03*sin(t*9)],(0,1,.4),(-.6,.2,-.6),14,w=lambda t:smooth((t-.2)/.3)),R=H(lambda t:[.18+.35*smooth((t-4.66)/.15),.44-.1*smooth((t-4.66)/.15),.08+.32*smooth((t-4.66)/.15)],lambda t:(.35,1,.1+.6*smooth((t-4.66)/.15)),(-.3,0,-1),20,w=lambda t:smooth((t-4.60)/.12))),face={'frown':seq([0,1.],[4.5,1.],[4.7,0]),'shock':seq([4.55,0],[4.72,1.3]),'gape':seq([4.58,0],[4.72,1.]),'disgust':[[0,.3]]},blinks=[1.75,3.5]),
  fill=[FL(-.8,-.9,2.5,(0,.9,1.3),1.,32)],cam=dict(at=[[0,(.12,-1.55,1.36)],[4.5,(.08,-1.22,1.36)]],look=(0,.92,1.12),lens=30,fstop=7,focus=(0,.85,1.4))),
 dict(id='S23',s=2.6,board=[1.3],name='What?',size='Medium',vo=[('c3',1.0)],what='The clown, holding the other end. "What?"',jurors=False,nocarpet=1,held=1,
  c=P((0,-2.0),180,look=looks((0,(0,1.,.6)),(.7,(.05,.7,1.4))),hands=hands(L=H([.36,.34,-.12],(-.3,1,-.1),(0,0,-1),62),R=H([.36,.34,-.12],(-.3,1,-.1),(0,0,-1),62)),face={'shock':seq([.6,0],[.9,.9]),'mm':seq([0,.7],[.12,.1],[.24,.8],[.36,.1],[.48,.7],[.6,0]),'smile':seq([1.5,0],[2.0,.8])},blinks=[.65,1.8]),
  fill=[FL(-.7,.2,2.5,(0,-2,1.3),1.,34)],cam=dict(at=(.10,.55,1.62),look=(0,-2.0,1.02),lens=30,fstop=7,focus='c')),
 dict(id='S24',s=6.2,board=[1.3,4.9],name='How much do I owe ya?',size='Two shot',vo=[('c4',.1),('d8',4.0)],what='"We won! So... how much do I owe ya?" Dennis looks at the clown\'s hair. "Is that... wool?"',jurors=False,nocarpet=1,
  c=CL([],look=looks((0,(-1.12,-.95,1.55)),(5.2,(-1.5,.9,1.5)),w=.95),yaw=160,face={'smile':seq([0,1.],[3.6,.9],[5.1,.7],[5.5,0]),'shock':seq([5.1,0],[5.5,1.])},blinks=[1.5,3.2,5.1]),
  d=P(DP,196,look=looks((0,(-1.9,-.35,1.55)),(3.75,(-1.95,-1.05,1.78)),w=.95),belly=1.35,lean=lambda t:(3+4*smooth((t-4.2)/1.),0),face={'perk':seq([0,.0],[3.5,.0],[4.0,1.3]),'smile':seq([0,.6],[3.5,.4],[5.6,1.]),'shock':seq([3.6,0],[4.0,.9])},blinks=[.9,2.6,3.65],chew=[(.2,2.2)]),
  fill=TF,cam=dict(at=[[0,(-1.50,.92,1.52)],[6.2,(-1.52,.68,1.54)]],look=(-1.53,-1.05,1.46),lens=33,fstop=7,focus='c')),
 dict(id='S25',s=5.4,board=[1.4,3.0],name='Worth it',size='Two shot',vo=[('c5',2.5)],what='Dennis has been paid. "Worth it."',jurors=False,nocarpet=1,paid=1,
  c=CL([4.3],look=looks((0,(-1.12,-.95,1.55)),(1.5,(-1.52,1.,1.5)),(3.4,(-1.12,-.95,1.55)),w=.9),yaw=170,face={'shock':seq([0,.3],[1.5,.2]),'smile':seq([2.3,0],[3.1,1.])},blinks=[.5,1.6,2.2,3.8]),
  d=P(DP,186,look=looks((0,(-1.5,1.,1.5)),(3.3,(-1.95,-1.,1.6)),w=.9),belly=1.45,chew=[(0,9)],face={'smile':[[0,.5]],'perk':[[0,.6]]},blinks=[.9,2.8]),
  fill=TF,cam=dict(at=[[0,(-1.52,.68,1.54)],[5.4,(-1.53,.50,1.54)]],look=(-1.53,-1.05,1.48),lens=33,fstop=7,focus='c')),
]
for s in SHOTS:
    n=int(s['id'][1:]); s.setdefault('rack',dict(k='a',letter='A') if n<8 else dict(k=None,letter='D'))
    if n in(16,17,18,19,20,21,22,23,24,25) or n>15: s['witness']=False
START={}; _t=0
for _s in SHOTS: START[_s['id']]=_t; _t+=round(_s['s']*24)/24
TOTAL=_t
