"""teaser_panels.py : the pictures of the Volume 4 teaser (pages teaser1, teaser2). panels.py of ~/w/film18 executes this file just before PANELS= (see ../TODO.md, "The teaser").
tz_room: the two of them in a house with nothing left in it.  tz_wallet: he looks into his wallet, and a moth leaves.  tz_burger: what the money is in, from the First National Bank.  tz_s: he holds a spatula as he holds his gun."""
import food as _FD,park as _PK
def _wallet(M,k=1.):
    """open, held with the fold down; nothing in it"""
    g=_PK.root('wallet',M@Matrix.Scale(k,4))
    for s_ in(-1,1):
        q=_PK.root('walletf',Matrix.Identity(4)); q.parent=g; q.matrix_local=Rx(s_*24)
        cube((0,0,.060),(.215,.012,.120),'PkK','walletb',q,bevel=.004); cube((0,-s_*.0085,.060),(.200,.006,.106),'PkPaper','walletm',q,bevel=.002); cube((0,-s_*.0125,.036),(.196,.005,.058),'PkS','walletp',q,bevel=.002)
    return g
def _moth(M,k=1.):
    g=_PK.root('moth',M@Matrix.Scale(k,4)); import base as B
    for s_ in(-1,1):
        for n,Q in(('a',[(.004,.010),(.030,.052),(.074,.066),(.082,.050),(.066,.020),(.030,.000),(.004,-.002)]),('b',[(.004,-.002),(.034,-.004),(.056,-.018),(.050,-.046),(.028,-.050),(.010,-.026)])):
            P_=[(s_*x,-.002-.35*x,z) for x,z in Q]; B.mesh('mothw'+n,P_,[tuple(range(len(P_)))],_PK.m('PkPaper'),False,g)
        x,z=.052,.036; B.mesh('mothd',[(s_*(x+.009*math.cos(a)),-.006-.35*x,z+.009*math.sin(a)) for a in np.linspace(0,2*pi,20,False)],[tuple(range(20))],_PK.m('PkK'),False,g)
    b=ball((0,-.006,-.002),(.0075,.0075,.034),'PkK','mothb'); b.parent=g
    for s_ in(-1,1): r=rods([((0,-.008,.028),(s_*.022,-.016,.062),.0016)],'PkK','mothf',6); r.parent=g
def _spatula(M,k=1.):
    """M: the fist round its handle, thumb up (Z). The blade is at the top, its flat side to the front (-Y)"""
    g=_PK.root('spatula',M@Matrix.Scale(k,4)); L=[rods([((0,0,-.10),(0,0,.09),.017)],'PkR','spath',20),rods([((0,0,.08),(0,.0,.27),.0075)],'PkS','spatn',10)]
    for o in L: o.parent=g
    for x,w in((-.066,.020),(-.033,.020),(0,.020),(.033,.020),(.066,.020)): cube((x,-.004,.365),(w,.006,.150),'PkS','spatb',g,bevel=.001)
    for z,h in((.285,.030),(.452,.034)): cube((0,-.004,z),(.152,.006,h),'PkS','spatb',g,bevel=.001)
def _room(s): HM.room(s,4,jar=0,hat=0,table=0); w_(s,(-.50,-1.05),16,(.2,-5,1.4),'tired',R=REST,L=REST); h_(s,(.32,-1.05),-10,(-.1,-5,1.35),'sad',kind='shrimp',tail=True,R=REST,L=REST)
def _look(s):
    HM.room(s,4,jar=0,hat=0,table=0); h_(s,(0,0),-6,(-.02,-.62,1.16),'sad',kind='shrimp',tail=False,lean=(8,0),R=H((.10,.40,.02),(-.3,1,.2),(-.5,0,1),30),L=H((.10,.40,.02),(-.3,1,.2),(-.5,0,1),30))
    a,b=[s.A['s'].grip(q,0).translation for q in('Right','Left')]; c=(a+b)/2; _wallet(Tr(c+V((0,-.02,-.02)))@Rz(-6),1.0); _moth(Tr(c+V((-.31,-.06,.17)))@Rz(20)@Ry(-26),1.5); s.PT['wal']=tuple(c)
def _burgers(s):
    HM.room(s,4,jar=0,hat=0,table=0)
    for x,y,z,r in((-.135,0,0,12),(0,.02,0,-6),(.135,0,0,-14),(-.068,.01,.098,4),(.068,.01,.098,-9),(0,.01,.196,5)):
        o=_FD.burger(True); o.location=(x*2.1,y*2.1-.6,z*2.1); o.scale=(2.1,)*3; o.rotation_euler=(0,0,math.radians(90+r))
def _aim(s): h_(s,(0,0),10,(-.3,-7,1.5),'stern',kind='shrimp',tail=False,lean=(4,0),R=H((.34,.32,.16),(.1,.35,1),(-1,-.5,0),66,(.9,-.1,-.6)),L=HIP); _spatula(Tr(s.A['s'].grip('Right',0).translation)@Rz(8)@Ry(8),1.15)
def _t(id,scene,at,look,lens,w,h,**k): p(id,scene,at,look,lens,**k); P[id].update(box=(0,0),res=(w,h))
_t('tz_room',_room,(-.05,-4.1,1.50),(-.1,1,1.28),24,1800,900)
_t('tz_wallet',_look,(.22,-1.66,1.64),(-.13,-.10,1.42),42,880,900)
_t('tz_burger',_burgers,(.0,-2.3,.55),(0,-.6,.28),66,880,900,flat=dict(Strap=0.,StrapInk=1.))
_t('tz_s',_aim,(-.1,-7,1.45),(-.1,0,1.30),150,1700,2000,solid=1,flat=dict(PkS=0.,Trench=0.,TrenchBelt=0.,outfit_toigo_male=.0),set=dict(sun=(-.45,-.85,.6),amb=.75))
