"""Eye Witness: a nervous man in a suit and a bow tie whose whole head is one eye.
h=witness() -> a Folk (faces -Y, feet at h.ground). Shape keys on the lids: blinkA (half shut) then blink (shut), one after the other so the lid stays round; shock, frown, worry, aa ee oo mm (the lids do the talking).
h.gaze(frames,T,fn): fn(t) -> (right, up) in degrees, where the pupil points; h.pupil(frames,T,fn): fn(t) -> size, 1 is normal."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix
import people as PE, folk as FO, moth
from people import cloth, mat, link, skull
from character import to_blender
from cyclops import keyed
from shrimp import tubes, spline
V=Vector; pi=math.pi; R=.148
def eye_mat():
    m=mat('GiantEye',(.9,.88,.84),.10,Coat_Weight=1.,Coat_Roughness=.03,Subsurface_Weight=.12,Subsurface_Scale=.01); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']
    def n(k,**a):
        x=N.new(k)
        for q,v in a.items(): setattr(x,q,v)
        return x
    def mth(op,a,b=None,c=None):
        x=n('ShaderNodeMath',operation=op)
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: L.new(v,x.inputs[i])
        return x.outputs[0]
    a=n('ShaderNodeAttribute',attribute_name='ball'); d=a.outputs['Vector']; g=n('ShaderNodeCombineXYZ'); g.name='Gaze'; g.inputs[1].default_value=-1; ps=n('ShaderNodeValue'); ps.name='Pupil'; ps.outputs[0].default_value=1.
    gn=n('ShaderNodeVectorMath',operation='NORMALIZE'); L.new(g.outputs[0],gn.inputs[0]); dt=n('ShaderNodeVectorMath',operation='DOT_PRODUCT'); L.new(d,dt.inputs[0]); L.new(gn.outputs[0],dt.inputs[1]); ang=mth('ARCCOSINE',mth('MINIMUM',dt.outputs['Value'],.99999))
    sc=n('ShaderNodeVectorMath',operation='SCALE'); L.new(gn.outputs[0],sc.inputs[0]); L.new(dt.outputs['Value'],sc.inputs['Scale']); pr=n('ShaderNodeVectorMath',operation='SUBTRACT'); L.new(d,pr.inputs[0]); L.new(sc.outputs[0],pr.inputs[1]); rd=n('ShaderNodeVectorMath',operation='NORMALIZE'); L.new(pr.outputs[0],rd.inputs[0])
    fib=n('ShaderNodeTexNoise'); fib.inputs['Scale'].default_value=9; fib.inputs['Detail'].default_value=6; L.new(rd.outputs[0],fib.inputs[0])
    def ramp(f,stops):
        r=n('ShaderNodeValToRGB'); L.new(f,r.inputs[0]); e=r.color_ramp.elements; e[0].position,e[0].color=stops[0][0],(*stops[0][1],1); e[1].position,e[1].color=stops[-1][0],(*stops[-1][1],1)
        for x,c in stops[1:-1]: q=e.new(x); q.color=(*c,1)
        return r.outputs[0]
    def mix(f,A,B):
        x=n('ShaderNodeMix',data_type='RGBA'); (L.new(f,x.inputs[0]) if not isinstance(f,float) else setattr(x.inputs[0],'default_value',f))
        for i,v in((6,A),(7,B)): L.new(v,x.inputs[i]) if not isinstance(v,tuple) else setattr(x.inputs[i],'default_value',(*v,1))
        return x.outputs[2]
    def step(v,lo,hi): r=n('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; L.new(v,r.inputs[0]); r.inputs[1].default_value=lo; r.inputs[2].default_value=hi; return r.outputs[0]
    iris=ramp(mth('ADD',mth('MULTIPLY',fib.outputs[0],.9),mth('MULTIPLY',ang,.35)),[(.30,(.004,.05,.035)),(.50,(.02,.21,.12)),(.62,(.10,.42,.22)),(.80,(.45,.50,.16))]); iris=mix(step(ang,.36,.46),iris,(.004,.02,.02)); pup=mth('DIVIDE',ang,ps.outputs[0]); iris=mix(step(pup,.165,.185),(.001,.001,.001),iris)
    v1=n('ShaderNodeTexNoise'); v1.inputs['Scale'].default_value=3.6; v1.inputs['Detail'].default_value=7; v1.inputs['Distortion'].default_value=.8; L.new(d,v1.inputs[0]); ln=mth('ABSOLUTE',mth('SUBTRACT',v1.outputs[0],.5)); vein=mth('MULTIPLY',mth('SUBTRACT',1.,step(ln,.002,.016)),step(ang,.50,1.05)); white=mix(mth('MULTIPLY',vein,.85),(.86,.82,.76),(.62,.05,.035)); white=mix(mth('MULTIPLY',step(ang,.7,1.5),.4),white,(.80,.42,.34))
    L.new(mix(step(ang,.44,.475),iris,white),p.inputs['Base Color']); return m
def witness(dress=None,puff=None):
    def hide(s):
        w=s.W[:,[s.bones.index('Head')]].sum(1); nk=s.rig.data.bones['Neck']; B=to_blender(s.P); return (w>.02)|(B[:,2]>nk.head_local.z+.02)&(np.abs(B[:,0])<.2)
    h=FO.Folk(dict(shape={'macrodetails/caucasian-male-young':1.,'macrodetails/universal-male-young-averagemuscle-averageweight':.5,'macrodetails/universal-male-young-minmuscle-minweight':.5},expressions={},skin='skin_middleage_caucasian_male.jpg',hide=hide,puff=puff or {},dress=dress if dress is not None else [(moth.SUIT[0],cloth((.055,.075,.13),rough=.75),None),('shoes_shoes01',cloth((.05,.03,.02),rough=.35),None)]))
    b=h.rig.data.bones; nk=b['Neck'].head_local; c=np.array([0,nk.y-.012,nk.z+.045+R]); h.c=V(c)
    def ball(r,n,k,half): e=pi*(.5 if half else 1); P=np.array([(math.sin(e*i/k)*math.cos(2*pi*j/n),math.sin(e*i/k)*math.sin(2*pi*j/n),math.cos(e*i/k)) for i in range(k+1) for j in range(n)])*r; return P,[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k) for j in range(n)]
    P,F=ball(R,72,44,0); h.em=eye_mat(); keyed(h,'ball',P+c,F,{},h.em,ball=P/R)
    # the stalk it stands on
    red=mat('Stalk',(.62,.16,.12),.35,Coat_Weight=.6,Subsurface_Weight=.3,Subsurface_Scale=.01); T=[];Q=[]
    for i in range(9): a=2*pi*i/9; T.append(spline([(.030*math.cos(a),nk.y+.030*math.sin(a),nk.z-.05),(.024*math.cos(a+.9),nk.y+.024*math.sin(a+.9),nk.z+.02),(.034*math.cos(a+1.8),nk.y+.034*math.sin(a+1.8),nk.z+.075)],14)); Q.append(np.full(14,.017))
    p,f=tubes(T,Q,8); h.weld('stalk',(lambda me:(me.from_pydata(p.tolist(),[],f.tolist()),me.shade_smooth(),me.materials.append(red),me)[-1])(bpy.data.meshes.new('stalk')),'Neck')
    # lids, with lashes on the upper one
    sk=mat('LidSkin',(.72,.40,.29),.45,Subsurface_Weight=.25,Subsurface_Scale=.01,Sheen_Weight=.2); lash=mat('Lash',(.02,.012,.01),.5); d=V((0,-1,0)); side=V((0,0,1)).cross(d).normalized(); up=d.cross(side)
    LA=[]
    for j in range(17): a=-1.05+2.10*j/16; r=R*1.05; q=V((math.sin(a)*r,-math.cos(a)*r,0)); o=V((math.sin(a)*1.2,-math.cos(a),0)).normalized(); LA.append(spline([q,q+o*.018+V((0,0,-.006)),q+o*.036+V((0,0,.010)),q+o*.044+V((0,0,.028))],8))
    lp,lf=tubes(LA,[np.linspace(.0034,.0006,8)]*17,6)
    for nm,A in(('lidU',dict(rest=-40,blinkA=-12,blink=16,frown=-22,shock=-60,worry=-36,aa=-46,ee=-34,oo=-28,mm=-30)),('lidL',dict(rest=-142,blinkA=-154,blink=-166,frown=-152,shock=-128,worry=-146,aa=-134,ee=-150,oo=-150,mm=-148))):
        P,F=ball(R*1.045,64,20,1)
        def turned(P_,deg,tilt=0): X=(Matrix.Rotation(math.radians(tilt),3,d)@(Matrix.Rotation(math.radians(deg),3,side)@up)); M=np.array(X.to_track_quat('Z','Y').to_matrix()); return P_,X
        def rot(P_,deg):
            z=(Matrix.Rotation(math.radians(deg),3,side)@up).normalized(); x=side; y=z.cross(x); B=np.array([x,y,z]).T; return P_@B.T+c
        s=1 if (side.x>0) else -1; k0={k:rot(P,x) for k,x in A.items()}; r0=k0.pop('rest'); o=keyed(h,nm,r0,F,k0,sk); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.007; t.offset=1; o.modifiers.move(len(o.modifiers)-1,0)
        if nm=='lidU':
            # lash roots sit on the rim of the hemisphere (local z=0); its front is local -y or +y, whichever faces out
            z=(Matrix.Rotation(math.radians(A['rest']),3,side)@up).normalized(); y=z.cross(side); f_=1 if y.dot(d)>0 else -1; Lp=np.stack([lp[:,0]*s,-lp[:,1]*f_,lp[:,2]],1); k1={k:rot(Lp,x) for k,x in A.items()}; r1=k1.pop('rest'); keyed(h,'lashes',r1,lf.tolist(),k1,lash)
    h.sk_mouth=V((0,c[1]-R,c[2])); h.eye=h.sk_mouth; h.TALL=1.
    def gaze(fr,T,fn):
        n=h.em.node_tree.nodes['Gaze']
        for f in fr:
            a,e=[math.radians(x) for x in fn(T(f))]; v=(math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e))
            for i in range(3): n.inputs[i].default_value=v[i]; n.inputs[i].keyframe_insert('default_value',frame=f)
    def pupil(fr,T,fn):
        o=h.em.node_tree.nodes['Pupil'].outputs[0]
        for f in fr: o.default_value=fn(T(f)); o.keyframe_insert('default_value',frame=f)
    h.gaze,h.pupil=gaze,pupil; return h
