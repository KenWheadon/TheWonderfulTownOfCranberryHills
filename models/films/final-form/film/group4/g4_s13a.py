SCENE='s13a'
exec(open('~/w/g4base.py').read());exec(open('~/w/g4house.py').read())
from bear import BearCrab
BC=BearCrab();SC.world=WKI;WKI.node_tree.nodes['Background'].inputs[1].default_value=.20
KL[0].data.energy=60;KL[1].data.energy=70;KL[2].data.energy=22;KL[3].data.energy=16;SUN.data.energy=13
RIM=lamp((-1.9,2.2,1.9),(-.5,.7,1.2),95,.7,(1,.66,.34))
FD.rotation_euler=(0,0,0);FL.data.energy=0;SODA.hide_render=True;STL.hide_render=True
for o in KS:
    if o.name.startswith('shk'):o.hide_render=True
BX,BY=-.42,.98;EAR0=Vector((.10,.02,TZ+.012));YB=6
def H_(t):return 0
# where the ear sits on his head, in the world
def earw(up=0):
    c,s_=math.cos(math.radians(YB)),math.sin(math.radians(YB));x,y,z=.255,-.02,1.62+up;return (BX+x*c-y*s_,BY+x*s_+y*c,z)
SNAP=1.55     # in shot 'snap'
def bearp(t,arm='side',ear='on',look=(.4,-.3,.7),lean=4,head=(0,8,0),say=None,off=0,lid=.5,brow=0,jig=0,r='mould',bt=0):
    BC.pose(BX,BY,YB,0,t=t+bt,l=arm,r=r,head=head,lean=lean,say=say,off=off,look=look,lid=lid,brow=brow,ear=ear,jig=jig,bite=0)
def famd(t,look,mk=0,t0=0,**k):
    P_(MUM,1.42,.62,1.05,yaw=-58,look=look,lid=max(.46,bl(t+t0,.4)),brow=-.35,t=t+t0)
    P_(TEEN,.72,1.02,.86,yaw=-22,look=look,lid=max(.55,bl(t+t0,1.7)),t=t+t0+2)
    P_(KID,-1.42,.12,.56,z=.20,yaw=62,look=look,lid=max(.38,bl(t+t0,2.6,2.7)),t=t+t0+4,mouth=mk)
def s_wide(t):
    nofam();look=(1.42,.4,.95) if t<1.2 else ((.72,.9,.85) if t<2.1 else (-1.42,.1,.65));hy=16 if t<1.2 else (16-6*ss(1.2,1.5,t) if t<2.1 else 10-34*ss(2.1,2.6,t))
    famd(t,(-.4,.6,1.3));bearp(t,look=look,head=(hy,8,0),lid=max(.5,bl(t,1.0,2.9)));cam((.10+.05*t,-3.25+.05*t,1.30),(.05,.6,.92),29,focus=(-.3,.7,1.1),fs=5,t=t)
def s_snap(t):
    nofam();famd(t,(-.3,.7,1.5),t0=3.2);k=ss(.1,.95,t);e=earw();st=math.sin(max(0,min(1,(t-1.0)/.55))*math.pi*5)*.008
    if t<SNAP:
        a=BC.arm(dict(k='mould'),dict(p=(e[0]+.13+st,e[1]-.17,e[2]-.03),d=(-.75,.35,.45),pole=(1.3,-.5,-.25)),k);ear='on'
    else:
        u=ss(0,1.1,t-SNAP);a=dict(p=(e[0]+.15+.06*math.sin(u*3.1)+.06*u,e[1]-.17-.16*u,e[2]-.03-.36*u),d=(-.75+.60*u,.35-.45*u,.45+.45*u),pole=(1.3,-.5,-.25));ear='l'
    q=t-SNAP;jig=1.7*math.exp(-q*5) if q>0 else .2*ss(1.0,1.5,t)
    bearp(t,arm=a,ear=ear,look=(e[0],e[1]-.4,1.75) if t<SNAP-.2 else ((BX+.4,BY-1.2,1.35) if t>SNAP+.75 else (BX+.2,BY-3,1.4)),head=(4*k,4,6*ss(1.0,1.5,t) if q<0 else 6*math.exp(-q*7)*math.cos(q*20)),lid=.46 if q<0 else max(.44,bl(q,-.12,9)),brow=-.5*ss(1,1.5,t),jig=jig,bt=3.2)
    cam((BX+.42,BY-2.05+.03*t,1.42),(BX+.16,BY,1.38),36,focus=(BX,BY-.25,1.35),fs=3.6,t=t)
REST=None;DZ=0.
def rest():
    # the ear as the paw holds it at the moment it touches the table; it stays exactly there
    global REST,DZ
    for i in range(3):
        BC.pose(BX,BY,YB,0,t=6.2+1.15,l=dict(p=(EAR0[0]+.05,EAR0[1]+.24,EAR0[2]+.21+DZ),d=(-.05,-.45,-.85)),lean=21,head=(0,14,0),ear='l')
        REST=BC.ear.matrix_basis.copy();z=min((REST@v.co).z for v in BC.ear.data.vertices);DZ+=TZ+.001-z
    print('ear rests',z,DZ,flush=True)
def s_give(t):
    if REST is None:rest()
    nofam();pt=ss(.05,1.0,t);bk=ss(1.35,2.3,t);dn=t>=1.15;T=EAR0;look=(T[0],T[1],T[2]+.05)
    P0=(BX+.25,BY-.52,1.05);P1=(T[0]+.05,T[1]+.24,T[2]+.21+DZ)
    if not dn:a=BC.arm(dict(p=P0,d=(-.1,-.1,.9)),dict(p=P1,d=(-.05,-.45,-.85)),pt)
    else:a=BC.arm(dict(p=P1,d=(-.05,-.45,-.85)),'mould',bk)
    famd(t,look if t>.5 else (-.3,.6,1.1),t0=6.2)
    lk=look if t<2.05 else ((1.42,.4,.95) if t<3.0 else (-1.42,-.6,.65))
    from mathutils import Matrix as Mx;M=REST@Mx.Scale(1/BC.HT,4)
    bearp(t,arm=a,ear=M if dn else 'l',look=lk,lean=4+17*pt*(1-bk)+3*bk,head=((10*ss(2.0,2.4,t)-26*ss(3.0,3.3,t)),14-6*bk,0),say='s13_01' if t<2.1 else 's13_02',off=.75 if t<2.1 else 2.45,lid=max(.48,bl(t,1.9,9)),brow=-.6*ss(1.6,2.2,t),bt=6.2)
    cam((.42-.02*t,-2.15,1.18),(-.04,.42,.86),31,focus=(0,.2,.8),fs=5,t=t)
SHOTS=[('wide',3.0,s_wide),('snap',3.0,s_snap),('give',4.0,s_give)]
EVEN=('wide',)
exec(open('~/w/g4run.py').read())
