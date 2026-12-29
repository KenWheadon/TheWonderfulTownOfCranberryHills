"""Judge Berber and the prosecutor. The wig is the only judge's wig in the world made of pure wool."""
import bpy, bmesh, math, numpy as np
from mathutils import Vector, Matrix
import people as PE, folk as FO, oldcast as K, crowd as CR
from people import cloth, fabric, mat, link, prim
from folk import Folk, fem, grey_hair
V=Vector; pi=math.pi
def rolls(h,m):
    """horsehair-style court wig: a cap of tight sausage curls, two long falls at the sides"""
    sk=h.sk; c=V((0,sk['y']+.004,sk['top']-.085)); W,D=sk['w']+.022,(sk['b']-sk['f'])/2+.020; L=[]
    def roll(p,ax,l,r):
        ax=V(ax).normalized(); u=ax.orthogonal().normalized(); v=ax.cross(u); P=[];F=[]; n,k=18,16
        for i in range(n+1):
            s=i/n; e=max(.25,math.sin(pi*min(max(s,.02),.98))**.35)
            for j in range(k): a=2*pi*j/k; rr=r*e*(1+.07*math.cos(s*n*1.6+a*1.0)); P.append(tuple(p+ax*l*(s-.5)+(u*math.cos(a)+v*math.sin(a))*rr))
        F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n) for j in range(k)]+[tuple(range(k))[::-1],tuple(n*k+j for j in range(k))]; me=bpy.data.meshes.new('r'); me.from_pydata(P,[],F); me.materials.append(m); me.shade_smooth(); L.append(link(bpy.data.objects.new('r',me)))
    L.append(prim('sph',c+V((0,.006,.0)),(W*2-.012,D*2-.012,.205),m,bevel=0,seg=40))
    hl=h.eye.z+.058; cap=L[0]; bpy.context.view_layer.update(); b=bmesh.new(); b.from_mesh(cap.data); MW=cap.matrix_world   # the cap stops at the hairline
    bmesh.ops.delete(b,geom=[q for q in b.verts if (MW@q.co).z<hl and (MW@q.co).y<sk['y']+.030],context='VERTS'); b.to_mesh(cap.data); b.free()
    for row in range(5):   # rows over the crown, front to back
        a=math.radians(28+row*28); y=-math.cos(a)*D*1.0; z=math.sin(a)*.098
        for i in range(5):
            x=(i-2)*W*.44; q=math.sqrt(max(0,1-(x/W)**2)); p=c+V((x,y*(.35+.65*q),z*(.45+.55*q)+.004)); 
            if p.z<hl and p.y<sk['y']: p.z=hl
            roll(p,(1,0,-x*3.2),W*.46,.0175)
    for sx in(-1,1):
        for i in range(9): roll(V((sx*(W+.004+.012*min(1,i/3)),sk['y']-.030-.012*min(1,i/4),hl-.005-.031*i)),(.35*sx,1,0),.075,.0170)
        for i in range(8): roll(V((sx*(W-.004),sk['y']+.045,hl-.005-.033*i)),(.2*sx,1,0),.075,.0165)
    for i in range(8):
        for x in(-.05,0,.05): roll(V((x,sk['b']+.012,hl-.0-.034*i)),(1,0,0),.055,.0165)
    h.rigid('Head',L,'wig')
def robe(h):
    b=h.rig.data.bones; nk=b['Neck'].head_local; w=fabric('Lace',(.86,.84,.78),.8,300,.8)
    y=min(v.co.y for v in h.parts[ROBE].data.vertices if abs(v.co.x)<.05 and abs(v.co.z-(nk.z-.13))<.03) if ROBE in h.parts else nk.y-.12
    L=[]
    for sx in(-1,1): L.append(prim('box',V((sx*.026,y-.014,nk.z-.115)),(.046,.008,.15),w,(math.radians(-14),sx*math.radians(8),0),.003))
    L.append(prim('box',V((0,nk.y-.066,nk.z-.030)),(.10,.02,.035),w,(math.radians(-20),0,0),.006)); h.rigid('Spine2',L,'bands')
ROBE='outfit_mindfront_kimono'
def judge():
    h=Folk(dict(CR.base,shape={'macrodetails/caucasian-male-old':1.,'macrodetails/universal-male-old-averagemuscle-maxweight':.5,'macrodetails/universal-male-old-averagemuscle-averageweight':.5,'nose/nose-scale-depth-incr':.7,'nose/nose-scale-vert-incr':.4,**K.SIDES('volume-incr',.5),'chin/chin-jaw-drop-incr':.5,'neck/neck-scale-horiz-incr':.4},base={'eyebrows-left-down':.35,'eyebrows-right-down':.35,'mouth-depression':.35},skin='skin_old_caucasian_male.jpg',eye_colour='eyes_ice.png',eyebrows='eyebrows_eyebrow011',
      dress=[('outfit_male_casualsuit01',cloth((.012,.012,.014)),None),(ROBE,cloth((.012,.012,.015),normal=1.2,sheen=.1),None)],puff={ROBE:lambda B:np.full(len(B),.012)}))
    CR.finish(h); t=h.parts['eyebrows'].data.materials[0].node_tree; p=t.nodes['Principled BSDF']; [t.links.remove(l) for l in list(p.inputs['Base Color'].links)]; p.inputs['Base Color'].default_value=(.55,.54,.52,1)
    CR.specs(h,mat('GoldR',(.75,.52,.18),.25,1.),.019,.0013); wool=fabric('WigWool',(.80,.77,.68),.95,160,1.); rolls(h,wool); robe(h); return h
def prosecutor():
    h=Folk(dict(CR.base,shape={**fem('caucasian',.25),'head/head-oval':.6,'chin/chin-prominent-incr':.4,'nose/nose-scale-vert-incr':.3},base={'eyebrows-left-extern-up':.4,'eyebrows-right-extern-up':.4},skin='skin_young_caucasian_female.jpg',eye_colour='eyes_green.png',eyebrows='eyebrows_eyebrow004',hair='hair_toigo_blunt_bob',dress=[('outfit_toigo_female_double-breasted_suit',cloth((.16,.055,.24)),None),('shoes_shoes04',cloth((.01,.01,.01),rough=.3),None)])); CR.finish(h)
    t=h.parts['hair'].data.materials[0].node_tree; p=t.nodes['Principled BSDF']; s=p.inputs['Base Color'].links[0].from_socket; x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[7].default_value=(.12,.10,.12,1); t.links.new(s,x.inputs[6]); t.links.new(x.outputs[2],p.inputs['Base Color']); return h
def clown():
    h=K.clown(True); CR.finish(h); return h
MAKE=dict(j=judge,p=prosecutor,c=clown)
