"""lineup_panels.py : the people of the line-up (pages lineup1, lineup2), one picture each, all on one scale: PXM pixels to the metre at full size, the floor at the same height.
Every one is drawn in the code of their own chapter, so that they look as they do there. panels.py of ~/w/film13, 14, 15, 16, 17 and 18 executes this file just before PANELS= (see ../TODO.md, "The line-up").
13: crab, eel.  14: rock, dart.  15: fin, inspector.  16: coat, kid.  17: cart.  18: window (him and the witness).  lineup.py puts them in front of the wall."""
import os as _os
from mathutils import Vector as _V,Matrix as _M
_BK=_os.path.basename(_os.path.dirname(_os.path.abspath(__import__('trim').__file__)))[4:]
PXM=505; DIST=11.8; EYE=1.1      # the earlier line-ups' camera: far away, level, at 1.1 m
def _one(id,scene,w=1100,h=1500,fn=None,**k):
    """the floor is at row h/2+EYE*PXM of the picture, and x=0 is in the middle"""
    st=dict(scene=scene,cam=dict(at=(0,-DIST,EYE),look=(0,0,EYE),lens=PXM*36*DIST/w,tilt=0,loc=0),sun=(-.35,-.9,.55),amb=.7); st.update(k.pop('set',{}))
    P['lu_'+id]=dict(s='X',t=0.,set=st,box=(0,0),res=(w,h),roll=0,sky=0.,fig=14,solid=1,**({'fn':fn} if fn else {}),**k)
_LK=(0,-DIST,1.5)
def _H(at,dir,palm,grip=20,pole=(.7,-.3,-.8)): return dict(at=at,dir=dir,palm=palm,grip=grip,pole=pole)
_REST=_H((.25,.09,-.44),(.05,.3,-1),(-1,.1,0),26)
if _BK=='13':
    import town as _T
    def _crab(who,yaw,**k): return lambda S:S.A.update(d=_T.crab(who,(0,0),yaw,z=0,mouth=k.pop('mouth',0),lid=.3,look=(0,-9,1.1),**k))
    _one('crab',_crab('kid',0),w=1600)
    def _eel(pose,yaw,up=0):
        def g(S):
            a=_T.guest('eel',pose,_T.Tr((0,0,0))@_T.Rz(yaw)); S.A['e']=a; h=_T.w_(a,'gripr')
            if up: _T.bottle(_T.Tr(h+_V((0,-.012,.215)))@_T.Rz(0)@_T.Rx(180)@_T.Rz(180),1.5,1)
        return g
    _one('eel',_eel('draw',-35,1))
if _BK=='15':
    import loot as _L
    def _fin(pose,yaw,k,z=0.):
        def g(S):
            import town as _T; S.fires=[]; fin(pose,(0,0),yaw,z,size=.36,k=k)(S); a=S.A['f']; _T.cig(a.M@_V(a.meta['lip']),a.M.to_3x3()@_V(a.meta['lipd']),k=2.)
        return g
    _one('fin',_fin('glance',0,1.08),w=1900,fn=fire)
    _one('inspector',lambda S:S.stand('i','inspector',(0,0),0,look=_LK,face=E('stern'),R=REST,L=REST),face={'Skin':.0})
if _BK=='14':
    import loot as _L
    def _rock(S):
        S.stand('k','big',(0,0),0,look=_LK,face={},R=_REST,L=_H((.46,.20,-.10),(.1,.3,1),(-1,.3,0),40)); h=S.A['k'].grip('Left',0).translation; o=_L.bigfork(_M.Translation((h.x,h.y-.01,.98)),2.3); o.name='forkbig'
    _one('rock',_rock,w=1700)
    _one('dart',lambda S:S.stand('k','small',(0,0),-34,look=(-1.2,-DIST,1.5),face={},R=_REST,L=_REST))
if _BK=='16':
    import house as _HO
    _one('coat',lambda S:_HO.stand((0,0),0,S))
    def _kid(pose,yaw): return lambda S:(S.A.update(k=_HO.kid(pose,(0,0),yaw)),_HO.toyball((.25,-.16,.13),.13))
    _one('kid',_kid('stand',40))
if _BK=='17':
    import lot as _LO
    def _cart(x,y,turn,hx):
        def g(S): _LO.cart((x,y),turn); S.stand('d','daniel',(-.34,.12),0,look=_LK,face=E['smile'],R=_REST,L=dict(_H((hx,y-.02,1.08),(.3,1,-.2),(0,0,-1),40),world=1))
        return g
    _one('cart',_cart(.16,.05,-170,.0),w=2000,face={'Skin_daniel':.34})
if _BK=='18':
    import lot as _LO
    def _window(S):
        u=_LO.unicorn((1.25,.55),-62,neck=2,head=8,bill=0); S.A['u']=u
        S.stand('s','shrimp',(-.70,0),42,look=(.9,-.9,1.62),face=E('calm'),tail=False,R=H((.16,.34,.06),(0,.6,.6),(-1,0,0),25),L=HIP)
    P['lu_window']=dict(s='X',t=0.,set=dict(scene=_window,cam=dict(at=(.12,-7.,1.50),look=(.12,0,1.50),lens=62,tilt=0,loc=0),sun=(-.35,-.9,.55),amb=.8),box=(0,0),res=(2000,1100),roll=0,sky=0.,fig=14,solid=1)
