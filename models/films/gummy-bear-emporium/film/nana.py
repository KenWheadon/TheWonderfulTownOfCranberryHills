"""Nana Suplex, a very small grandma who wrestles, and Todd from returns."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix
import people as PE, folk as FO, crowd as CR, character as C
from people import cloth, fabric, mat, link, prim, skull
from character import to_blender
from folk import Folk, fem, grey_hair, sst, b2mh
V=Vector; TINY=.70; HEAD=1.22
EX=dict(CR.EX); EX['fierce']={'eyebrows-left-down':1.1,'eyebrows-right-down':1.1,'eye-left-slit':.45,'eye-right-slit':.45,'nose-compression':.5,'mouth-retraction':.35,'mouth-compression':.3}
EX['bored']={'eye-left-slit':.85,'eye-right-slit':.85,'eye-left-closure':.22,'eye-right-closure':.22,'mouth-depression':.35}
class Small(Folk):
    """the same person, shrunk, with a head that did not shrink as much"""
    def _rig(s):
        A=to_blender(s.P*TINY).astype(float); j=A[:13380,2].max()-.165*1; cc=np.array([0,.0,j]); g=1+(HEAD-1)*sst(j-.035,j+.03,A[:,2]); g[np.abs(A[:,0])>.20]=1; A=cc+(A-cc)*g[:,None]; s.expr={k:v*TINY*HEAD for k,v in s.expr.items()}; s.P=b2mh(A); s.ground=s.P[:13380,1].min()*C.SCALE; s.sculpt=None; super()._rig()
def loop(h,z,m,hgt,pad,name,bone,cx=0.,cy=None,rx=.14,parts=None,win=.02):
    """a band round whatever is at this height"""
    B=to_blender(h.P[:13380]); q=B[(np.abs(B[:,2]-z)<win)&(np.abs(B[:,0]-cx)<rx)]; cy=(q[:,1].min()+q[:,1].max())/2 if cy is None else cy; a=np.arctan2(q[:,1]-cy,q[:,0]-cx); r=np.hypot(q[:,0]-cx,q[:,1]-cy)
    def R(t): d=np.abs((a-t+math.pi)%(2*math.pi)-math.pi); k=d<.25; return (float(r[k].max()) if k.any() else float(r.max()))+pad
    T=np.linspace(-math.pi,math.pi,61)[:-1]; W=np.array([R(t) for t in T]); W=np.convolve(np.concatenate([W[-4:],W,W[:4]]),np.ones(9)/9,'valid'); f=lambda t:float(np.interp((t+math.pi)%(2*math.pi)-math.pi,T,W,period=2*math.pi)); return PE.ring(V((cx,cy,z)),f,hgt,m,name=name),f,V((cx,cy,z))
def belt(h,z,pad=.016):
    gold=mat('BeltGold',(.95,.62,.16),.20,1.); red=mat('BeltRed',(.65,.02,.05),.25,.2); lea=fabric('BeltL',(.020,.016,.018),.5,300,.3); o,R,c=loop(h,z,lea,.060,pad,'belt','Hips'); L=[o]; y=c.y-R(-math.pi/2)
    def plate(ang,w,hh):
        r=R(ang)+.006; p=c+V((math.cos(ang)*r,math.sin(ang)*r,0)); rz=ang+math.pi/2; L.append(prim('cyl',p,(w,hh,.012),gold,(math.pi/2,0,rz),.003,40)); q=c+V((math.cos(ang)*(r+.007),math.sin(ang)*(r+.007),0)); L.append(prim('cyl',q,(w*.62,hh*.62,.010),red,(math.pi/2,0,rz),.002,32)); q=c+V((math.cos(ang)*(r+.013),math.sin(ang)*(r+.013),0)); return q,rz
    q,rz=plate(-math.pi/2,.135,.112)
    from setpieces import text
    t=text('#1',(0,0,0),.048,gold,(90,0,0),.0012); t.matrix_world=Matrix.Translation(q+V((0,-.002,0)))@Matrix.Rotation(math.pi/2,4,'X'); bpy.context.view_layer.update(); L.append(t)
    for a in(-math.pi/2-.78,-math.pi/2+.78): plate(a,.062,.052)
    h.rigid('Hips',L,'belt')
def onepiece(h):
    """the skin between top and tights becomes the same shiny cloth"""
    ob=h.parts['body']; me=ob.data; v=np.empty(len(me.vertices)*3,np.float32); (me.shape_keys.key_blocks[0].data if me.shape_keys else me.vertices).foreach_get('co',v); v=v.reshape(-1,3); hz=h.rig.data.bones['Hips'].head_local.z; sz=h.rig.data.bones['Spine2'].head_local.z; me.materials.append(mat('Suit',(.62,.03,.34),.35)); an=h.rig.data.bones['LeftFoot'].head_local.z
    for p in me.polygons:
        c=v[list(p.vertices)].mean(0)
        if (abs(c[0])<.15 and hz-.05<c[2]<sz+.05) or c[2]<an+.12: p.material_index=len(me.materials)-1
def nana():
    f=fem('caucasian',1.); f.pop('macrodetails/universal-female-old-averagemuscle-averageweight',None); f['macrodetails/universal-female-old-maxmuscle-averageweight']=.8; f['macrodetails/universal-female-old-averagemuscle-averageweight']=.2
    h=Small(dict(expressions=EX,shape={**f,'head/head-round':.6,'nose/nose-scale-depth-incr':.5,'chin/chin-prominent-incr':.4,'neck/neck-scale-vert-decr':.6,'cheek/l-cheek-volume-incr':.5,'cheek/r-cheek-volume-incr':.5},skin='skin_old_caucasian_female.jpg',eye_colour='eyes_ice.png',eyes='eyes_high-poly',eyebrows='eyebrows_eyebrow002',eyelashes='eyelashes_eyelashes01',teeth='teeth_teeth_base',tongue='tongue_tongue01',hair='hair_rehmanpolanski_hair_bun_brown',base={'mouth-corner-puller':.1},puff={'outfit_female_sportsuit01':lambda B:np.full(len(B),.0035)},
      dress=[('outfit_female_sportsuit01',cloth((.62,.03,.34),rough=.35,sheen=.0),None),('shoes_shoes02',cloth((.85,.60,.10),rough=.4),None)]))
    grey_hair(h,(.22,.22,.24),(.92,.91,.90),.45); CR.finish(h); CR.specs(h,mat('SpecsN',(.75,.50,.14),.22,1.),.0195,.0015); h.TALL=TINY; sk=h.sk
    z=sk['top']-.060; pink=fabric('Sweat',(.95,.72,.08),.9,600,.4); R=PE.band_radius(sk,z,.012,.0045); b=PE.ring(V((0,sk['y'],z)),R,.024,pink,tilt=math.radians(-7)); h.rigid('Head',[b],'band'); onepiece(h)
    B=h.rig.data.bones; belt(h,B['Hips'].head_local.z+.055)
    return h
def todd():
    h=Folk(dict(CR.base,expressions=EX,shape={'macrodetails/caucasian-male-young':1.,'macrodetails/universal-male-young-minmuscle-averageweight':.5,'macrodetails/universal-male-young-averagemuscle-averageweight':.5,'head/head-rectangular':.5,'nose/nose-scale-vert-incr':.6,'nose/nose-scale-depth-incr':.3,'chin/chin-jaw-drop-incr':.4,'neck/neck-scale-vert-incr':.3},skin='skin_young_caucasian_male.jpg',eye_colour='eyes_grey.png',eyebrows='eyebrows_eyebrow006',hair='hair_short03',base={'eye-left-slit':.35,'eye-right-slit':.35,'mouth-depression':.25},dress=[('outfit_male_casualsuit03',cloth((.62,.022,.030),normal=1.2),None),('shoes_shoes05',None,None)])); CR.finish(h)
    # name tag
    from setpieces import text
    s2=h.rig.data.bones['Spine2'].head_local; G=h.garments['outfit_male_casualsuit03'][0]; z=s2.z+.085; q=G[(np.abs(G[:,2]-z)<.02)&(np.abs(G[:,0]-.085)<.02)]; y=float(q[:,1].min())-.012; w=mat('Tag',(.92,.92,.90),.35); k=mat('TagInk',(.02,.02,.03),.5); r=mat('TagRed',(.75,.02,.03),.4)
    L=[prim('box',V((.085,y,z)),(.078,.005,.036),w,(0,0,.22),.002),prim('box',V((.085,y-.0004,z+.012)),(.078,.0055,.012),r,(0,0,.22),.001)]; t=text('TODD',(0,0,0),.019,k,(90,0,0),.0004); t.matrix_world=Matrix.Translation((.085,y-.0036,z-.006))@Matrix.Rotation(.22,4,'Z')@Matrix.Rotation(math.pi/2,4,'X'); bpy.context.view_layer.update(); L.append(t); h.rigid('Spine2',L,'tag'); h.TALL=1.; return h
def slime(h,cut=.515,face=.08):
    """green smoothie all over somebody"""
    for n,ob in h.parts.items():
        if n in('eyes','teeth','tongue'): continue
        me=ob.data
        if 'rest' not in me.attributes: v=np.empty(len(me.vertices)*3,np.float32); (me.shape_keys.key_blocks[0].data if me.shape_keys else me.vertices).foreach_get('co',v); a=me.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',v)
        for m in me.materials:
            if not m or m.name.startswith('Slimed'): continue
            t=m.node_tree; N,L=t.nodes,t.links; p=N.get('Principled BSDF')
            if not p: continue
            m.name='Slimed_'+m.name; a=PE.attr(t); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,.42); L.new(a.outputs['Vector'],mp.inputs[0]); q=N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=17; q.inputs['Detail'].default_value=3; q.inputs['Distortion'].default_value=.5; L.new(mp.outputs[0],q.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=cut; r.inputs[2].default_value=cut+.02; L.new(q.outputs[0],r.inputs[0])
            for s,c in(('Base Color',(.10,.36,.022,1)),('Roughness',.12)):
                i=p.inputs[s]; x=N.new('ShaderNodeMix'); x.data_type='RGBA' if s=='Base Color' else 'FLOAT'; A,Bk,O=(6,7,2) if s=='Base Color' else (2,3,0); L.new(r.outputs[0],x.inputs[0]); 
                if i.links: L.new(i.links[0].from_socket,x.inputs[A])
                else: x.inputs[A].default_value=i.default_value
                x.inputs[Bk].default_value=c; L.new(x.outputs[O],i)
            b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.9; b.inputs['Distance'].default_value=.004; L.new(r.outputs[0],b.inputs['Height']); i=p.inputs['Normal']
            if i.links: L.new(i.links[0].from_socket,b.inputs['Normal'])
            L.new(b.outputs[0],i)
def purse():
    """a black patent handbag with a gold clasp; the origin is the top of the handle"""
    import props as K; from setpieces import curves, rnd
    k=mat('Patent',(.012,.010,.014),.12,Coat_Weight=1.); g=mat('BeltGold',(.95,.62,.16),.20,1.); L=[prim('box',V((0,0,-.185)),(.20,.075,.13),k,bevel=.018),prim('box',V((0,0,-.118)),(.19,.040,.016),g,bevel=.005),prim('sph',V((-.010,0,-.104)),(.020,.020,.020),g,bevel=0),prim('sph',V((.010,0,-.104)),(.020,.020,.020),g,bevel=0)]
    L.append(link(bpy.data.objects.new('hd',curves([(rnd([(-.075,0,-.118),(-.065,0,0),(.065,0,0),(.075,0,-.118)],.05,8),False)],.006,k,'hd',3)))); return K.join(L,'purse')
