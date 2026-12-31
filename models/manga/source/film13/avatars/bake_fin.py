"""bake_fin.py : poses Mr. Finley in his go-kart with the tools of the film In My Way and saves every pose as plain meshes, so that he can stand in a manga scene beside Shrimp Detective.
    python models/tools/setup_avatar_film.py in-my-way --to ~/av/in-my-way ; cd ~/av/in-my-way ; NOTEX= python THIS FOLDER"""
import sys,os,json; W0=os.path.expanduser('~/av/in-my-way'); sys.path.insert(0,W0); DEST_=os.path.abspath(sys.argv[1]); sys.argv=sys.argv[:1]; os.chdir(W0)
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from world import *
station(); KT=Kart(); FN=Fin(); fx=lambda *a,**k:None; FPS=24
T=open(W0+'/film.py').read(); exec(T[T.index('def T3('):T.index('def gill(')])
from bakelib import keep,save
#        steer  look(yaw,pitch) open gaze     lean  hands
POSE=dict(
 drive =(0,   (0,0),    .04,(0,0),   -9,'lr'),
 talk  =(0,   (0,-6),   .55,(0,0),   -9,'lr'),
 shout =(0,   (0,-10),  1.0,(0,0),   -4,'lr'),
 down  =(0,   (0,14),   .10,(0,-30), -9,'lr'),
 left  =(22,  (24,0),   .20,(12,0),  -9,'lr'),
 right =(-22, (-24,0),  .20,(-12,0), -9,'lr'),
 glance=(10,  (55,0),   .45,(15,0),  -9,'lr'),
 glancer=(-10,(-55,0),  .45,(-15,0), -9,'lr'),
 hold  =(0,   (0,0),    .10,(0,0),   -9,'l'),
 fall  =(0,   (0,-16),  1.0,(0,20),  -14,''),
 slurp =(0,   (0,-9),   .30,(0,20),  -6,'lr'),
 back  =(8,   (100,-4), .12,(20,0),  -9,'lr'),
 backt =(8,   (100,-6), .55,(20,0),  -9,'lr'),
 backr =(-8,  (-100,-6),.55,(-20,0), -9,'lr'))
# the striped tracksuit: every point of the suit gets its place round its own limb, as a direction, and the material turns that into stripes that run along the limb
def stripes():
    o=FN.objs['male_elegantsuit01']; me=o.data; co=np.array([v.co for v in me.vertices]); vg=[g.name for g in o.vertex_groups]; w=np.zeros((len(co),len(vg)))
    for v in me.vertices:
        for g in v.groups: w[v.index,g.group]=g.weight
    P=np.zeros((len(co),3)); pick=lambda *q:sum((w[:,i] for i,n in enumerate(vg) if n.startswith(q)),np.zeros(len(co)))
    arm=lambda s:pick('upperarm_'+s,'lowerarm_'+s,'hand_'+s); leg=lambda s:pick('thigh_'+s,'calf_'+s,'foot_'+s); L=np.stack([pick('pelvis','spine','clavicle','neck'),arm('l'),arm('r'),leg('l'),leg('r')],1); part=L.argmax(1); B=FN.head
    for k,(a,b) in enumerate(((None,None),('upperarm_l','hand_l'),('upperarm_r','hand_r'),('thigh_l','foot_l'),('thigh_r','foot_r'))):
        m=part==k
        if not m.any(): continue
        if a is None: c=co[m][:,:2].mean(0); P[m]=np.c_[co[m][:,0]/.19,(co[m][:,1]-c[1])/.13,np.full(m.sum(),14.)]; continue
        A,D=np.array(B[a]),np.array(B[b])-np.array(B[a]); D/=np.linalg.norm(D); r=co[m]-A; r-=(r@D)[:,None]*D; u=np.cross(D,[0,1,0]); u/=np.linalg.norm(u); v=np.cross(D,u); P[m]=np.c_[r@u/.06,r@v/.06,np.full(m.sum(),6. if k<3 else 8.)]
    at=me.attributes.new('stripe','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',P.astype(np.float32).ravel()); print('stripes',np.bincount(part),flush=True)
    mt=me.materials[0]; nt=mt.node_tree; N=nt.nodes.new; K=nt.links.new; q=N('ShaderNodeAttribute'); q.attribute_name='stripe'; s=N('ShaderNodeSeparateXYZ'); K(q.outputs['Vector'],s.inputs[0])
    def M(op,a,b=None,c=None):
        n=N('ShaderNodeMath'); n.operation=op
        for i,x in enumerate((a,b,c)):
            if x is None: continue
            if isinstance(x,(int,float)): n.inputs[i].default_value=x
            else: K(x,n.inputs[i])
        return n.outputs[0]
    f=M('FRACT',M('ADD',M('MULTIPLY',M('DIVIDE',M('ARCTAN2',s.outputs[0],s.outputs[1]),2*math.pi),M('ROUND',s.outputs[2])),50.25)); g=M('GREATER_THAN',f,.42); c=N('ShaderNodeCombineColor'); v=M('ADD',M('MULTIPLY',g,.84),.01); [K(v,c.inputs[i]) for i in range(3)]; b=nt.nodes['Principled BSDF']; [nt.links.remove(l) for l in list(b.inputs['Base Color'].links)]; K(c.outputs[0],b.inputs['Base Color'])
stripes()
META={}
for n,(st,look,op,gz,lean,hd) in POSE.items():
    f=ride(Matrix(),1.,.1,st,look,lean=lean,hands=hd,open=op,gaze=gz)
    if n=='hold': FN.hand('r',(-.16,-.62,1.02),d=(.35,-.5,1),curl=30,thumb=20,pole=(-1,.2,-.6))
    if n=='fall':
        for q,g in(('l',1),('r',-1)): FN.hand(q,(.34*g,-.02,1.42),d=(.25*g,-.1,1),curl=6,pole=(g,.3,-.3))
    f(); bpy.context.view_layer.update(); H=FN.fh.H
    META[n]=dict(H=[list(r) for r in H],lip=list(H@Vector((0,-.262,.152))),lipd=list(H.to_3x3()@Vector((0,-1,-.16))),head=list(H@Vector((0,-.02,.13))),grip=list(FN.grip('r')))
    keep(f'fin_{n}',list(FN.objs.values())+FN.fh.all); keep(f'kart_{n}',KT.ob)
save(DEST_,'fin',META)
