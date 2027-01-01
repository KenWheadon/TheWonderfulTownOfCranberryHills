"""bake_bps.py OUT : Shrimp Detective in the poses of the Bass, Pike & Roe commercial, the spaghetti and the book, as plain meshes for the avatar kit. All stand at the origin and face -Y."""
import sys,os; sys.argv,OUT=[sys.argv[0]],sys.argv[1]
import bpy, film as FI, shots_sho as SS, bakelib as BL
from shotkit import *
AIM=(0,-1.3,1.50)
hold=hands(**{q:H([.235,.33,.185],(-.25,.35,.9),(-1,.1,.1),46,pole=(.8,.1,-.8)) for q in 'LR'})
HE=lambda **k:P((0,0),0,**{**dict(blinks=[],lean=lambda t:(0,0),look=at_(0,-3.,1.55)),**k})
CAMK=dict(at=(0,-3,1.4),look=(0,0,1.2),lens=35,fstop=9,focus=(0,0,1.2))
S=Film('shop')
POSES=dict(
 read=HE(hands=hold,look=at_(0,-.5,1.25,w=1.)),
 peer=HE(hands=hold,look=at_(0,-2.,1.62,w=1.)),
 aim=HE(look=at_(*AIM,w=1.),gun=dict(to=AIM,hold=1,shots=[]),left=hands(L=hip)),
 line=HE(look=at_(0,-3.,1.55,w=1.),gun=dict(to=(0,-1.,.60),hold=1,shots=[]),left=hands(L=hip),face=dict(aa=con(.45))))
def go(shot,fr,pick):
    import people
    got={}
    R=FI.build(shot,'board',[fr]); R.go(fr); bpy.context.view_layer.update(); return pick(R)
names=sys.argv
for n,d in POSES.items():
    S.L.clear(); S(n,2.,'','',hero=d,cam=CAMK)
    import v3 as V3, shrimp as SH
    F={}
    def mk(d_,o=V3.hero): h=o(d_); F['h']=h; return h
    V3.MAKE['s']=mk
    def rv(*a,o=SH.__dict__.get('_rv') or SH.revolver,**k): g=o(*a,**k); F['g']=g; return g[0] if 0 else g
    SH._rv=SH.__dict__.get('_rv') or SH.revolver; SH.revolver=rv
    R=go(S.L[0],12,lambda R:R); h=F['h']; objs=set(h.parts.values())|{o for o in h.rig.children_recursive}
    if 'g' in F: objs|={F['g']}|set(F['g'].children_recursive)
    BL.KEPT.clear(); BL.keep(n,list(objs)); BL.save(OUT,n,{})
S.L.clear(); S('pile',2.,'','',cam=CAMK,piles=[dict(at=(0,0),k=dict(R=.44,H=.40,n=760,meat=10))],world=dict(book=((1.5,0,0),0.,0.,1.)))
R=go(S.L[0],12,lambda R:R)
BL.KEPT.clear(); L=[o for o in bpy.data.objects if 'spag' in o.name or 'meat' in o.name.lower() or 'basil' in o.name.lower()]; print('PILE',[o.name for o in bpy.data.objects if o.name.startswith('runner') or 'spag' in o.name]); BL.keep('pile',L); BL.save(OUT,'pile',{})
BL.KEPT.clear(); BL.keep('book',[bpy.data.objects[n] for n in('book','cover','bookback')]); BL.save(OUT,'book',{})
