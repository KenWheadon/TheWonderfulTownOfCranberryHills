"""The man from "Business Is Good": gold suit, disco-ball glasses, pointed teeth, and a body that comes apart.
h=man(lost={'armL','armR','legR','legL','body'}) builds him without those parts; h.region['armL'] are the meshes of one part.
freeze(h,'armL',joint) turns a part, in the pose of the current frame, into one loose object."""
import bpy, bmesh, math, random, numpy as np
from mathutils import Vector, Matrix
import base, folk as FO, crowd as CR, people as Q, troupe as TR, cast as K, character as C
from people import cloth, fabric, mat, link, prim
from cyclops import keyed
V=Vector; pi=math.pi; CS='outfit_male_elegantsuit01'
EX={**CR.EX,'grin':{'mouth-corner-puller':1.05,'mouth-open':.20,'mouth-retraction':.55,'mouth-upward-retraction':.55,'mouth-part-later':.5}}
PARTS=('armL','armR','legL','legR','body')
def ham():
    """what he is made of: a slice of ham"""
    m=bpy.data.materials.get('Ham')
    if m: return m
    m=mat('Ham',(.8,.35,.33),.32,Coat_Weight=.5,Subsurface_Weight=.15,Subsurface_Scale=.01); t=m.node_tree; N,L=t.nodes,t.links; a=N.new('ShaderNodeAttribute'); a.attribute_name='rad'; n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=60; n.inputs['Detail'].default_value=4; g=N.new('ShaderNodeAttribute'); g.attribute_name='rest'; L.new(g.outputs['Vector'],n.inputs[0]); j=N.new('ShaderNodeMath'); j.operation='MULTIPLY_ADD'; L.new(n.outputs[0],j.inputs[0]); j.inputs[1].default_value=.16; L.new(a.outputs['Fac'],j.inputs[2]); r=N.new('ShaderNodeValToRGB'); L.new(j.outputs[0],r.inputs[0]); e=r.color_ramp.elements
    e[0].position=.0; e[0].color=(.55,.10,.09,1); e[1].position=1.; e[1].color=(.95,.80,.70,1)
    for p,c in((.20,(.55,.12,.10,1)),(.225,(.95,.91,.80,1)),(.32,(.95,.91,.80,1)),(.345,(.72,.20,.19,1)),(.70,(.86,.36,.34,1)),(.92,(.80,.27,.26,1)),(.955,(.97,.86,.78,1))): q=e.new(p); q.color=c
    L.new(r.outputs[0],N['Principled BSDF'].inputs['Base Color']); return m
def sparkle(m):
    """every tile catches a different coloured disco light as he moves"""
    t=m.node_tree; N,L=t.nodes,t.links; c=N.new('ShaderNodeTexCoord'); v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=5.5; L.new(c.outputs['Reflection'],v.inputs[0]); s=N.new('ShaderNodeSeparateColor'); L.new(v.outputs['Color'],s.inputs[0]); h=N.new('ShaderNodeHueSaturation'); k=N.new('ShaderNodeCombineColor'); k.mode='HSV'; L.new(s.outputs[0],k.inputs[0]); k.inputs[1].default_value=.92; k.inputs[2].default_value=1.; g=N.new('ShaderNodeMath'); g.operation='GREATER_THAN'; L.new(s.outputs[1],g.inputs[0]); g.inputs[1].default_value=.52; q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; L.new(g.outputs[0],q.inputs[0]); q.inputs[1].default_value=1.15; p=N['Principled BSDF']; L.new(k.outputs[0],p.inputs['Emission Color']); L.new(q.outputs[0],p.inputs['Emission Strength'])
def glasses(h):
    """two mirror balls in gold rims"""
    gold=mat('DiscoGold',(.98,.66,.20),.18,1.); mir=mat('DiscoMir',(.93,.93,.97),.045,1.); sparkle(mir); gap=mat('DiscoGap',(.03,.03,.035),.4); e=h.eye; sk=h.sk; L=[]; R=.0415; rnd=random.Random(4)
    cx=max(abs(e.x)*1.12,R+.006); y0=h.eyef-.012; zc=e.z-.004; D=.021; h.lens=[]
    for sx in(-1,1):
        c=V((sx*cx,y0+.008*0,zc)); nrm=V((sx*.20,-1,.02)).normalized(); ex=V((0,0,1)).cross(nrm).normalized(); ez=nrm.cross(ex).normalized(); 
        if ez.z<0: ez=-ez
        h.lens.append((c,nrm)); P=[];F=[]; q=.0084; g=.0007; n=int(R/q)+1; S=(R*R+D*D)/(2*D)      # dome of radius S
        top=lambda x,z:math.sqrt(max(0,S*S-x*x-z*z))-(S-D)
        for i in range(-n,n+1):
            for j in range(-n,n+1):
                x,z=i*q,j*q
                if math.hypot(x,z)>R-.002: continue
                nn=V((x,z,S-D+top(x,z))).normalized(); nn=(nn+V((rnd.gauss(0,.045),rnd.gauss(0,.045),0))).normalized(); k=len(P)
                for a,b in((-1,-1),(1,-1),(1,1),(-1,1)):
                    dx,dz=a*(q/2-g),b*(q/2-g); hh=top(x,z)-(nn.x*dx+nn.y*dz)/max(.3,nn.z); P.append(tuple(c+ex*(x+dx)+ez*(z+dz)+nrm*(hh+.0006)))
                F.append((k,k+1,k+2,k+3) if ex.cross(ez).dot(nrm)>0 else (k+3,k+2,k+1,k))
        o=base.mesh('tiles',P,F,mir,False); L.append(o); m=48; P=[tuple(c+nrm*D)];F=[]
        for i in range(1,7):
            for j in range(m): a=2*pi*j/m; r=R*i/6; P.append(tuple(c+ex*r*math.cos(a)+ez*r*math.sin(a)+nrm*(top(r,0)-.0008)))
        F=[(0,1+j,1+(j+1)%m) for j in range(m)]+[(1+i*m+j,1+(i+1)*m+j,1+(i+1)*m+(j+1)%m,1+i*m+(j+1)%m) for i in range(5) for j in range(m)]; L.append(base.mesh('dome',P,F,gap))
        rg=[tuple(c+ex*(R+.001)*math.cos(2*pi*j/48)+ez*(R+.001)*math.sin(2*pi*j/48)) for j in range(49)]; L.append(base.tube(rg+rg[1:2],.0036,gold,10))
        a=c+V((sx*(R+.001),0,.006)); b=V((sx*(sk['w']+.006),e.y+.095,e.z+.012)); L.append(base.tube([tuple(a),tuple(a+V((sx*.006,.012,.002))),tuple(V((sx*(sk['w']+.010),e.y+.02,e.z+.010))),tuple(b)],.0030,gold,8))
    L.append(base.tube([(-cx+R*.90,y0-.002,zc+.018),(-.004,y0-.010,zc+.021),(.004,y0-.010,zc+.021),(cx-R*.90,y0-.002,zc+.018)],.0032,gold,8)); bpy.context.view_layer.update(); return h.rigid('Head',L,'glasses')
def fangs(h):
    """every tooth is a point"""
    o=h.parts['teeth']; me=o.data; n=len(me.vertices); B=np.empty(n*3,np.float32); me.shape_keys.key_blocks[0].data.foreach_get('co',B); B=B.reshape(-1,3); KB={k.name:k for k in me.shape_keys.key_blocks[1:]}; q=np.empty(n*3,np.float32); KB['aa'].data.foreach_get('co',q); dd=np.abs(q.reshape(-1,3)-B).sum(1); low=dd>dd.max()*.5
    ena=mat('Fang',(.93,.90,.80),.10,Coat_Weight=1.,Subsurface_Weight=.1,Subsurface_Scale=.003); P=[];F=[];lo=[]; rn=random.Random(2); K_=10
    for up in(1,0):
        A=B[low!=bool(up)]; hw=np.abs(A[:,0]).max()*.96; zz=np.percentile(A[:,2],50); xs=[]; m=8 if up else 7
        for i in range(-m,m+1):
            u=(i+(0 if up else .5))/m; 
            if abs(u)>1: continue
            a=u*1.42; x=hw*math.sin(a); k=np.argsort(np.abs(A[:,0]-x))[:30]; y=float(A[k,1].min()); size=(1.30 if up and abs(i)==2 else 1.+.12*rn.random())*(1-.30*abs(u)); r=.0056*(1-.25*abs(u)); Lh=.0165*size if up else .0140*size; z0=zz+(.0045 if up else -.0045); nr=V((math.sin(a),-math.cos(a),0)); k0=len(P)
            tip=V((x,y,z0))+nr*.0012+V((rn.gauss(0,.0006),0,(-1 if up else 1)*Lh)); tn=V((math.cos(a),math.sin(a),0))
            for s in range(6):
                w=s/5; rr=r*(1-w**1.35)+.0002
                c=V((x,y,z0))+nr*.0010; c=c.lerp(tip,w)+nr*.0016*math.sin(pi*w)
                for j in range(K_): b=2*pi*j/K_; P.append(tuple(c+tn*rr*math.cos(b)+nr*rr*.62*math.sin(b))); lo.append(not up)
            F+=[(k0+s*K_+j,k0+s*K_+(j+1)%K_,k0+(s+1)*K_+(j+1)%K_,k0+(s+1)*K_+j) for s in range(5) for j in range(K_)]
    P=np.array(P); lo=np.array(lo); sh={}
    for nme,k in KB.items(): k.data.foreach_get('co',q); d=(q.reshape(-1,3)-B)[low].mean(0); x=P.copy(); x[lo]+=d; sh[nme]=x
    keyed(h,'fangs',P,F,sh,ena)
CUT=dict(armL=('LeftArm',.46),armR=('RightArm',.46),legL=('LeftUpLeg',.40),legR=('RightUpLeg',.40))
CHAIN=dict(armL=('LeftArm','LeftForeArm','LeftHand'),armR=('RightArm','RightForeArm','RightHand'),legL=('LeftUpLeg','LeftLeg','LeftFoot','LeftToeBase'),legR=('RightUpLeg','RightLeg','RightFoot','RightToeBase'))
HEADONLY=('glasses','fangs','teeth','tongue','eyes','eyebrows','eyelashes','hair')
def split(h,cuts,keep=False):
    """cuts every mesh at the joints in `cuts` and gives each part its own objects (h.region); with keep the uncut meshes stay in h.whole, for the time before the accident"""
    B=h.rig.data.bones; pl={}; h.region={k:[] for k in PARTS+('head',)}; h.whole=[]
    for k,(b,u) in CUT.items(): a,z=B[b].head_local,B[b].tail_local; pl[k]=(a.lerp(z,u),(z-a).normalized())
    m=h.sk_mouth; nk=B['Neck']; pl['head']=(V((0,nk.tail_local.y,m.z-.075)),V((0,-.22,1)).normalized()); h.joint={k:v[0].copy() for k,v in pl.items()}
    ks=[k for k in CUT if k in cuts]; hd='head' in cuts
    for name,o in list(h.parts.items()):
        if o.name.split('_')[0].split('.')[0] in HEADONLY or name in HEADONLY: h.region['head'].append(o); continue
        vg={g.index:g.name for g in o.vertex_groups}; me=o.data; tag=np.zeros((len(me.vertices),4)); cap='cap' in o
        for v in me.vertices:
            for g in v.groups:
                n=vg[g.group]
                for i,k in enumerate(ks):
                    if any(n.startswith(c) for c in CHAIN[k]): tag[v.index,i]+=g.weight
        skin=name.startswith('body') and not cap
        for part in ks+['body']+(['head'] if hd and skin else []):
            bm=bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table()
            if not cap:
                T=[bm.verts.layers.float.new('t%d'%i) for i in range(len(ks))]; bm.verts.ensure_lookup_table()
                for v in bm.verts:
                    for i in range(len(ks)): v[T[i]]=tag[v.index,i]
                for i,k in enumerate(ks):
                    P0,n=pl[k]; near=[f for f in bm.faces if all(v[T[i]]>.35 for v in f.verts)]; es={e for f in near for e in f.edges}; vs={v for f in near for v in f.verts}
                    bmesh.ops.bisect_plane(bm,geom=list(vs)+list(es)+near,plane_co=P0,plane_no=n,dist=1e-5)
                    far=lambda f:(f.calc_center_median()-P0).dot(n)>0 and sum(v[T[i]] for v in f.verts)/len(f.verts)>.35
                    kill=[f for f in bm.faces if far(f)!=(part==k)]; bmesh.ops.delete(bm,geom=kill,context='FACES')
                if hd and skin:
                    P0,n=pl['head']; kill=[f for f in bm.faces if ((f.calc_center_median()-P0).dot(n)>0 and abs(f.calc_center_median().x)<.14)!=(part=='head')]; bmesh.ops.delete(bm,geom=kill,context='FACES')
            elif part!='body': bm.clear()
            if len(bm.faces)==0: bm.free(); continue
            nm=me.copy(); bm.to_mesh(nm); bm.free(); q=o.copy(); q.data=nm; link(q); q.name=f'{name}_{part}'
            h.region[part].append(q)
        if keep: h.whole.append(o)
        else: bpy.data.objects.remove(o)
        del h.parts[name]
    if hd: h.region['headonly']=[]
    for k,(b,u) in {**CUT,'head':('Neck',0)}.items():
        if k not in cuts: continue
        P0,n=pl[k]; src=[o for o in h.region[k] if (CS in o.name if k!='head' else o.name.startswith('body'))]; pts=np.array([tuple(v.co) for o in src for v in o.data.vertices if abs((v.co-P0).dot(n))<(.012 if k=='head' else 2e-4)]); ax=n.orthogonal().normalized(); ay=n.cross(ax); c=V((pts.max(0)+pts.min(0))/2); d=pts-np.array(c); an=np.arctan2(d@np.array(ay),d@np.array(ax)); r=np.hypot(d@np.array(ay),d@np.array(ax)); M=40; ths=[2*pi*j/M-pi for j in range(M)]; Rr=[float(np.max(r[np.argsort(np.abs((an-t+pi)%(2*pi)-pi))[:3]])) for t in ths]; Rr=np.convolve(np.r_[Rr[-2:],Rr,Rr[:2]],np.ones(5)/5,'valid')
        for part,sg in((k,-1),('body',1)):
            P=[tuple(c+n*sg*.012)];F=[];rad=[0.]; H=8
            for i in range(1,H+1):
                s=i/H
                for j,t in enumerate(ths): P.append(tuple(c+(ax*math.cos(t)+ay*math.sin(t))*Rr[j]*s*.99+n*sg*(.012*(1-s**4)))); rad.append(s)
            F=[(0,1+j,1+(j+1)%M) for j in range(M)]+[(1+i*M+j,1+(i+1)*M+j,1+(i+1)*M+(j+1)%M,1+i*M+(j+1)%M) for i in range(H-1) for j in range(M)]
            W=np.zeros((len(P),len(h.bones)),np.float32); W[:,h.bones.index(b)]=1; o=h.skinned(f'ham_{k}_{part}',P,F,W,ham(),0,0); o.data.attributes.new('rad','FLOAT','POINT').data.foreach_set('value',np.array(rad,np.float32)); h.region[part].append(o); h.parts.pop(o.name,None); o['cap']=k
    h.parts={o.name:o for L in h.region.values() for o in L}; h.parts.update({'whole:'+o.name:o for o in h.whole})
def gone(h,yes):
    """before (False) or after (True) the accident of this shot: the whole body, or the body without the part that is now a loose object"""
    for o in h.whole: o.hide_render=yes
    for k,L in h.region.items():
        for o in L:
            if o.name.split('_')[0].split('.')[0] in HEADONLY: continue
            o.hide_render=not yes or (k!='head' if h.losing=='body' else k==h.losing)
def man(lost=(),lose=None):
    """lost: what is missing already. lose: what goes in this shot ('armL', ..., or 'body': only the head is left); see gone()"""
    h=FO.Folk(dict(CR.base,expressions=EX,shape={**Q.shape('caucasian',.25,'average','average',.5),'head/head-rectangular':.5,'chin/chin-jaw-drop-incr':.5,'chin/chin-prominent-incr':.5,'mouth/mouth-scale-horiz-incr':1.,'nose/nose-scale-vert-incr':.3,'cheek/l-cheek-bones-incr':.6,'cheek/r-cheek-bones-incr':.6},skin='skin_middleage_caucasian_male.jpg',eye_colour='eyes_brown.png',eyebrows='eyebrows_eyebrow008',hair='hair_short02',base={'mouth-corner-puller':.25},
      dress=[(CS,cloth((.90,.52,.05),rough=.42,sheen=.5,normal=1.2),None),('shoes_shoes01',cloth((.88,.87,.84),rough=.2),None)])); CR.finish(h); TR.slim(h); h.TALL=1.; Q.tan_skin(h,(1.,.80,.62)); fangs(h); glasses(h); h.whole=[]; h.losing=lose; h.region={}
    if lost:
        split(h,[('head' if k=='body' else k) for k in lost])
        for k in lost: drop(h,k)
    if lose: split(h,['head' if lose=='body' else lose],True); gone(h,False)
    return h
def drop(h,k):
    """without this part"""
    for o in h.region[k]: h.parts.pop(o.name,None); bpy.data.objects.remove(o)
    h.region[k]=[]
def freeze(h,k,at=None,name='piece'):
    """one loose object out of part k (or several), in its pose right now; its origin is at the point `at` (world)"""
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); V_=[];F=[];M=[];mats=[];R=[];RA=[]; n0=0
    for r in ([k] if isinstance(k,str) else k):
        for o in h.region[r]:
            e=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(e,preserve_all_data_layers=True,depsgraph=dg); me.transform(o.matrix_world); me.name='pc'; q=link(bpy.data.objects.new('pc',me)); R.append(q)
    q=base.joined(R,name); q.name=name; at=V(at) if at is not None else V(np.mean([tuple(v.co) for v in q.data.vertices],0)); q.data.transform(Matrix.Translation(-at)); return q
