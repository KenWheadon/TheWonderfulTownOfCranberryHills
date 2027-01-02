"""Everything they try on.  cyc(look), wit(look) -> a dressed person; hem() the shopkeeper; dummy() a shop-window mannequin.
looks: tunic (his own, with a stain), white, floral, work, zebra, neck (turtleneck), rain, clean (his own again)"""
import bpy, math, numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
import people as Q, folk as FO, crowd as CR, cyclops as CY, ew as EW, deli as D, character as C
from people import cloth, mat, link, prim, fabric
from character import to_blender
V=Vector; pi=math.pi
O=lambda n,m=None,k=None:('outfit_'+n,m,k)
SH=lambda col:('shoes_shoes01',cloth(col,rough=.35),None)
CREAM=(.88,.74,.47); YEL=(.95,.60,.02)
def shiny(col,rough=.16):
    """a wet-look plastic coat"""
    def make(s,name,meta):
        m=cloth(col,rough=rough,normal=.6,sheen=0.)(s,name,meta); p=m.node_tree.nodes['Principled BSDF']; p.inputs['Coat Weight'].default_value=1.; p.inputs['Coat Roughness'].default_value=.08; p.inputs['Specular IOR Level'].default_value=.6; return m
    return make
def rib(name,col,n=70,k=1.):
    """rib knit: runs up and down round a tube (attribute 'rest')"""
    m=mat(name,col,.95,Sheen_Weight=.35); t=m.node_tree; N,L=t.nodes,t.links
    if N.get('ribs'): return m
    p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='rest'; a.name='ribs'; x=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],x.inputs[0])
    def M(op,u,v=0.):
        q=N.new('ShaderNodeMath'); q.operation=op
        for i,s in enumerate((u,v)):
            if hasattr(s,'links'): L.new(s,q.inputs[i])
            else: q.inputs[i].default_value=s
        return q.outputs[0]
    an=M('ARCTAN2',x.outputs[0],x.outputs[1]); s=M('SINE',M('MULTIPLY',an,n)); z=M('SINE',M('ADD',M('MULTIPLY',x.outputs[2],900.),M('MULTIPLY',M('ABSOLUTE',s),2.2))); h=M('ADD',s,M('MULTIPLY',z,.35)); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.9; b.inputs['Distance'].default_value=.004*k; L.new(h,b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal'])
    r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=-1.3; r.inputs[2].default_value=1.2; r.inputs[3].default_value=.42; r.inputs[4].default_value=1.1; L.new(h,r.inputs[0]); q=N.new('ShaderNodeMix'); q.data_type='RGBA'; q.blend_type='MULTIPLY'; q.inputs[0].default_value=1; q.inputs[6].default_value=(*col,1); L.new(r.outputs[0],q.inputs[7]); L.new(q.outputs[2],p.inputs['Base Color']); return m
def tube(rows,m,name,n=64,cy=0.,shapes=None):
    """rows: [(z, rx, ry, y offset)] -> a sock of a mesh round the head; shapes {name: rows}"""
    def P(R): return np.array([(rx*math.sin(2*pi*j/n),cy+oy-ry*math.cos(2*pi*j/n),z) for z,rx,ry,oy in R for j in range(n)])
    p=P(rows); F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(rows)-1) for j in range(n)]; me=bpy.data.meshes.new(name); me.from_pydata(p.tolist(),[],F); me.shade_smooth(); me.materials.append(m); a=me.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',(p-[0,cy,0]).astype(np.float32).ravel()); return me,{k:P(r) for k,r in (shapes or {}).items()}
def keys(o,sh):
    if sh:
        o.shape_key_add(name='Basis')
        for k,q in sh.items(): b=o.shape_key_add(name=k); b.value=0; b.slider_max=3; b.data.foreach_set('co',q.astype(np.float32).ravel())
def folds(rows,k=.006,every=.045):
    """a pushed-down knit: soft rolls"""
    o=[]
    for (z0,a0,b0,y0),(z1,a1,b1,y1) in zip(rows,rows[1:]):
        m=max(2,int(abs(z1-z0)/.007))
        for i in range(m): u=i/m; z=z0+(z1-z0)*u; w=k*math.sin(z/every*2*pi); o.append((z,a0+(a1-a0)*u+w,b0+(b1-b0)*u+w,y0+(y1-y0)*u))
    return o+[rows[-1]]
def hat_souwester(h,c,rx,ry,top,name='rainhat'):
    """a yellow rain hat with a long back brim; c = middle of its rim"""
    m=mat('RainHat',YEL,.18,Coat_Weight=1.,Coat_Roughness=.08); n=56; P=[]; prof=[(1.0,0.),(1.03,.012),(1.0,.35),(.86,.72),(.52,.95),(.02,1.0)]
    brim=lambda a:(.055+.075*max(0,math.sin(a))+.012*max(0,-math.sin(a)))      # +y is the back
    for r,dz in((1,-1),(0,0)):
        for j in range(n): a=2*pi*j/n; k=brim(a) if r else 0; P.append((c.x+math.cos(a)*(rx+k),c.y+math.sin(a)*(ry+k),c.z-(.45*k+.012 if r else 0)))
    for r,z in prof[1:]:
        for j in range(n): a=2*pi*j/n; P.append((c.x+math.cos(a)*rx*r,c.y+math.sin(a)*ry*r,c.z+top*z))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(prof)) for j in range(n)]; me=bpy.data.meshes.new(name); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(m); o=h.weld(name,me,'Head'); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.005; t.offset=1; s=o.modifiers.new('s','SUBSURF'); s.levels=0; s.render_levels=1; return o
def garment_front(h,g): V_,F,_=h.garments[g]; return BVHTree.FromPolygons(V_.tolist(),[list(f) for f in F])
def stain(h,g,L,seed=1,k=1.15):
    """slices of pastrami and a brown smear stuck on the chest of garment g: L=[(x,z,turn)] from the middle of the chest"""
    bv=garment_front(h,g); b=h.rig.data.bones['Spine2'].head_local; out=[]
    for i,(x,z,an) in enumerate(L):
        Qd,F=D.grid(seed*7+i); c,s=math.cos(an),math.sin(an); P=[]
        for q in Qd: u=(q[0]*c-q[1]*s)*k+x; w=(q[0]*s+q[1]*c)*k+b.z+z; p,_,_,_=bv.ray_cast(V((u,-.9,w)),V((0,1,0))); P.append([u,(p.y if p else np.nan),w])
        P=np.array(P); P[:,1]=np.where(np.isnan(P[:,1]),np.nanmedian(P[:,1]),P[:,1]); P[:,1]=np.minimum(P[:,1],np.nanmin(P[:,1])+.05)-.007-.004*Qd[:,2]*np.sin(Qd[:,0]*70+i); o=D.thicken(h.weld(f'st{seed}_{i}',D.mesh('st',P,F,Qd),'Spine2')); o.modifiers.move(1,0); out.append(o)
    return out
def smear(h,part,spots,col=(.30,.10,.05),r=.09):
    """old gravy-brown patches in the cloth itself; spots in rest space (x,z) from the chest"""
    b=h.rig.data.bones['Spine2'].head_local; m=h.parts[part].data.materials[0]; t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; src=p.inputs['Base Color'].links[0].from_socket; a=N.new('ShaderNodeAttribute'); a.attribute_name='rest'; ns=N.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=24; ns.inputs['Detail'].default_value=5; L.new(a.outputs['Vector'],ns.inputs[0]); v=N.new('ShaderNodeValue'); v.name='Stain'; v.outputs[0].default_value=1
    for x,z,k in spots:
        d=N.new('ShaderNodeVectorMath'); d.operation='SUBTRACT'; L.new(a.outputs['Vector'],d.inputs[0]); d.inputs[1].default_value=(x,-.2,b.z+z); q=N.new('ShaderNodeVectorMath'); q.operation='MULTIPLY'; L.new(d.outputs[0],q.inputs[0]); q.inputs[1].default_value=(1,.45,.8); l=N.new('ShaderNodeVectorMath'); l.operation='LENGTH'; L.new(q.outputs[0],l.inputs[0]); s=N.new('ShaderNodeMath'); s.operation='MULTIPLY_ADD'; L.new(ns.outputs[0],s.inputs[0]); s.inputs[1].default_value=.11; L.new(l.outputs['Value'],s.inputs[2]); g=N.new('ShaderNodeMapRange'); g.inputs[1].default_value=r*k+.055; g.inputs[2].default_value=r*k+.035; L.new(s.outputs[0],g.inputs[0]); f=N.new('ShaderNodeMath'); f.operation='MULTIPLY'; L.new(g.outputs[0],f.inputs[0]); L.new(v.outputs[0],f.inputs[1]); f2=N.new('ShaderNodeMath'); f2.operation='MULTIPLY'; L.new(f.outputs[0],f2.inputs[0]); f2.inputs[1].default_value=.86; x_=N.new('ShaderNodeMix'); x_.data_type='RGBA'; L.new(f2.outputs[0],x_.inputs[0]); L.new(src,x_.inputs[6]); x_.inputs[7].default_value=(*col,1); src=x_.outputs[2]
    L.new(src,p.inputs['Base Color']); return v
TUN='outfit_wdg_mycenaean_tunic'; WHT='outfit_toigo_suit_with_dinner_jacket'; FLO='outfit_toigo_dress_with_tiered_skirt'; WRK='outfit_male_worksuit01'; ZEB='outfit_toigo_halter_dress_with_fluted_skirt'; KNI='outfit_male_casualsuit02'; RAI='outfit_mindfront_kimono'
def knit(col):
    """the plain sweater and jeans, with the picture on the chest gone and the wool cream"""
    def make(s,name,meta):
        m=s.surface(name,name,meta); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='rest'; x=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],x.inputs[0]); hz=s.rig.data.bones['Hips'].head_local.z-.095*(s.P[:13380,1].max()-s.P[:13380,1].min())*C.SCALE/1.75
        g=N.new('ShaderNodeMath'); g.operation='GREATER_THAN'; L.new(x.outputs[2],g.inputs[0]); s.knit_z=g.inputs[1]; g.inputs[1].default_value=hz
        w=N.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=26; w.bands_direction='X'; w.inputs['Distortion'].default_value=.6; L.new(a.outputs['Vector'],w.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=.62; r.inputs[4].default_value=1.05; L.new(w.outputs[0],r.inputs[0]); q=N.new('ShaderNodeMix'); q.data_type='RGBA'; q.blend_type='MULTIPLY'; q.inputs[0].default_value=1; q.inputs[6].default_value=(*col,1); L.new(r.outputs[0],q.inputs[7]); src=p.inputs['Base Color'].links[0].from_socket
        f=N.new('ShaderNodeMix'); f.data_type='RGBA'; L.new(g.outputs[0],f.inputs[0]); dk=N.new('ShaderNodeMix'); dk.data_type='RGBA'; dk.blend_type='MULTIPLY'; dk.inputs[0].default_value=1; dk.inputs[7].default_value=(.16,.15,.17,1); L.new(src,dk.inputs[6]); L.new(dk.outputs[2],f.inputs[6]); L.new(q.outputs[2],f.inputs[7]); L.new(f.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.95
        b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.6; b.inputs['Distance'].default_value=.006; L.new(w.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return m
    return make
def fedora(h,c,k,name='fedora',col=(.62,.44,.24)):
    m=fabric('Straw',col,.85,300,.6); band=mat('StrawBand',(.45,.03,.03),.6); n=48; P=[];F=[]; prof=[(1.62,.010),(1.60,-.004),(1.3,-.010),(1.04,.0),(1.0,.05),(.97,.10),(.86,.145),(.70,.135),(.40,.118),(.02,.112)]
    for r,z in prof:
        for j in range(n): a=2*pi*j/n; up=.030*abs(math.cos(a))**2*(r>1.2); P.append((c.x+math.cos(a)*k*r,c.y+math.sin(a)*k*r*1.10,c.z+(z+up)*k/.1))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(prof)-1) for j in range(n)]; me=bpy.data.meshes.new(name); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(m); me.materials.append(band); me.polygons.foreach_set('material_index',[1 if i//n==3 else 0 for i in range(len(F))]); o=h.weld(name,me,'Head'); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.006*k/.1
def trim(o,z):
    """what is under the hat is under the hat"""
    import bmesh; b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.delete(b,geom=[v for v in b.verts if v.co.z>z],context='VERTS'); b.to_mesh(o.data); b.free()
def cyc(look):
    dr=dict(tunic=None,clean=None,white=[O('toigo_suit_with_dinner_jacket',None),SH((.02,.02,.02))],floral=[O('toigo_dress_with_tiered_skirt')],work=[O('male_worksuit01'),('shoes_shoes02',None,None)],zebra=[O('toigo_halter_dress_with_fluted_skirt')],neck=[O('male_casualsuit02',knit(CREAM)),SH((.05,.03,.02))],rain=[('outfit_wdg_mycenaean_tunic',CY.tunic,None),O('mindfront_kimono',shiny(YEL)),('shoes_shoes02',cloth((.02,.05,.04),rough=.2),None)])[look]
    puff=dict(rain={RAI:lambda B:np.full(len(B),.038)},neck={KNI:lambda B:np.where(B[:,2]>1.05,.012,.0)}).get(look,{} if dr else None)
    h=CY.cyclops(dr,puff,shoes=look in('white','work','neck','rain')); h.look=look; sk=h.sk; T=CY.TALL
    if look=='tunic': smear(h,TUN,[(.05,-.02,1.2),(-.13,-.20,.8),(.10,-.36,.7)]); stain(h,TUN,[(.07,-.03,.5)],3)
    if look=='clean': m=h.parts[TUN].data.materials[0]; p=m.node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value=(1,.97,.9,1); p.inputs['Emission Strength'].default_value=.10
    B=h.rig.data.bones
    if look=='work': fedora(h,V((0,sk['y'],sk['top']-.03)),.158)
    if look=='neck':
        z0=B['Neck'].head_local.z-.075; zm=h.ec.z-h.er*1.75; m=rib('KnitC',CREAM,34,1.6); y=sk['y']; rx,ry=sk['w']+.030,(sk['b']-sk['f'])/2+.026; R0=[(z0-.02,rx*1.30,ry*1.10,.02),(z0+.05,rx*1.10,ry*1.08,.01),(zm-.03,rx*1.03,ry*1.05,-.002),(zm,rx*1.05,ry*1.06,-.002),(zm+.008,rx*1.02,ry*1.03,-.002),(zm-.010,rx*.97,ry*.98,-.002)]
        def big(k):
            o=[]
            for z,a,b,q in folds(R0): w=min(1,max(0,(z-z0)/(zm-.02-z0))); u=math.sin(pi*w)**.6; o.append((z-.17*k*(1-w)*min(1,w*6)-.05*k*u,a+.165*k*u,b+.17*k*u,q-.06*k*u))
            return o
        me,s=tube(folds(R0),m,'neck',cy=y,shapes=dict(bulge=big(1.))); keys(h.weld('neck',me,'Head'),s); h.cover=zm
    if look=='rain': z=h.ec.z+h.er*1.55; hat_souwester(h,V((0,sk['y']+.005,z)),sk['w']+.050,(sk['b']-sk['f'])/2+.052,.19); trim(h.parts['curls'],z-.004)
    if look=='white': pass
    return h
def clear(name,col=(1,1,1),k=.1,rough=.03):
    """see-through plastic: mostly transparent, shiny at the edges"""
    m=bpy.data.materials.get(name)
    if m: return m
    m=mat(name,col,rough,Coat_Weight=1.); t=m.node_tree; N,L=t.nodes,t.links; o=[n for n in N if n.type=='OUTPUT_MATERIAL'][0]; tr=N.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(*col,1); gl=N.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=rough; lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.25; r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=k; r.inputs[4].default_value=.75; L.new(lw.outputs['Fresnel'],r.inputs[0]); x=N.new('ShaderNodeMixShader'); L.new(r.outputs[0],x.inputs[0]); L.new(tr.outputs[0],x.inputs[1]); L.new(gl.outputs[0],x.inputs[2]); L.new(x.outputs[0],o.inputs[0]); return m
def goggle(h,up=0):
    """one very large lens on a strap; up: pushed up onto the forehead, degrees"""
    c=h.c; R=EW.R; g=mat('GogRim',(.02,.02,.022),.4); gl=clear('GogLens',(.80,.95,1.),.10)
    o=[prim('cyl',c+V((0,-R*1.10,0)),(R*1.72,R*1.72,.05),g,(pi/2,0,0),.006,48)]; import base
    ring=base.lathe([(R*.80,-.045),(R*.90,-.045),(R*.90,.055),(R*.80,.055),(R*.80,-.045)],g,56,'gogring',cap=False); ring.rotation_euler=(pi/2,0,0); ring.location=c+V((0,-R*1.02,0)); bpy.context.view_layer.update(); bpy.data.objects.remove(o[0])
    lens=base.lathe([(R*.81,0),(R*.6,.022),(R*.3,.034),(.001,.038)],gl,48,'goglens',cap=False); lens.rotation_euler=(pi/2,0,0); lens.location=c+V((0,-R*1.05,0)); strap=base.lathe([(R*1.075,-.022),(R*1.075,.022)],g,56,'gogstrap',cap=False); strap.location=c; bpy.context.view_layer.update()
    if up:
        X=Matrix.Translation(c)@Matrix.Rotation(-math.radians(up),4,'X')@Matrix.Translation(-c)
        for q in(ring,lens,strap): q.matrix_world=X@q.matrix_world
        bpy.context.view_layer.update()
    return h.rigid('Head',[ring,lens,strap],'goggle')
def wit(look):
    dr=dict(suit=None,suit2=None,zebra=[O('toigo_halter_dress_with_fluted_skirt')],work=[O('male_worksuit01'),('shoes_shoes02',None,None)],neck=[O('male_casualsuit02',knit(CREAM)),SH((.05,.03,.02))],rain=[('outfit_toigo_suit_with_jacket_and_bowtie',cloth((.055,.075,.13),rough=.75),None),O('mindfront_kimono',shiny(YEL)),('shoes_shoes02',cloth((.02,.05,.04),rough=.2),None)])[look.replace('2','')]
    h=EW.witness(dr,dict(rain={RAI:lambda B:np.full(len(B),.042)},neck={KNI:lambda B:np.where(B[:,2]>.98,.010,0.)}).get(look.replace('2',''))); h.look=look; c=h.c; R=EW.R
    if look=='work': fedora(h,V((0,c.y+.012,c.z+R*.80)),.110)
    if look=='neck':
        nz=h.rig.data.bones['Neck'].head_local.z; m=rib('KnitW',CREAM,34,1.4); r=R*1.13
        def rows(up):
            """up 1: the whole eye is inside. 0: pulled down, the eye looks out"""
            zt=c.z+R*1.22 if up else c.z-R*.62; o=[(nz-.075,.150,.118,.012),(nz-.02,.105,.092,.005)]; a0=-1.25; a1=1.30 if up else -.55
            for i in range(9): a=a0+(a1-a0)*i/8; o.append((c.z+math.sin(a)*r*(1.08 if a>0 else 1.02),math.cos(a)*r+.006,math.cos(a)*r+.006,c.y))
            if up: o+=[(c.z+R*1.26,r*.42,r*.42,c.y),(c.z+R*1.36,r*.50,r*.50,c.y),(c.z+R*1.33,r*.40,r*.40,c.y),(c.z+R*1.18,r*.30,r*.30,c.y)]
            else: z=o[-1][0]; q=o[-1][1]; o+=[(z+.02,q+.010,q+.010,c.y),(z+.035,q+.012,q+.012,c.y),(z+.030,q-.004,q-.004,c.y),(z+.012,q-.012,q-.012,c.y)]
            return o
        def even(rw,n=70):
            A=np.array(rw); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(A[:,:2],axis=0),axis=1))]; q=np.linspace(0,s[-1],n); L=np.stack([np.interp(q,s,A[:,k]) for k in range(4)],1); w=.004*np.sin(q/.030*2*pi); L[:,1]+=w; L[:,2]+=w; return [tuple(x) for x in L]
        me,s=tube(even(rows(1)),m,'neck',shapes=dict(down=even(rows(0)))); keys(h.weld('neck',me,'Head'),s)
    if look=='rain': hat_souwester(h,V((0,c.y+.02,c.z+R*.74)),R*.86,R*.86,.13); goggle(h)
    if look=='rain2': goggle(h,80)
    return h
def hem():
    """Madame Hem: tall, black, a tape measure, not impressed"""
    f=FO.fem('caucasian',.62); h=FO.Folk(dict(CR.base,shape={**f,'head/head-oval':.6,'head/head-scale-vert-incr':.3,'nose/nose-scale-vert-incr':.5,'nose/nose-scale-depth-incr':.5,'neck/neck-scale-vert-incr':1.,'cheek/l-cheek-volume-decr':.6,'cheek/r-cheek-volume-decr':.6,'macrodetails/universal-female-young-averagemuscle-minweight':.5},skin='skin_middleage_caucasian_female.jpg',eye_colour='eyes_grey.png',eyebrows='eyebrows_eyebrow004',hair='hair_rehmanpolanski_hair_bun_brown',base={'eye-left-slit':.35,'eye-right-slit':.35,'mouth-depression':.25,'eyebrows-left-extern-up':.4},dress=[O('toigo_female_suit',cloth((.018,.017,.022),rough=.7)),('shoes_shoes04',cloth((.02,.02,.02),rough=.3),None)])); CR.finish(h)
    FO.grey_hair(h,(.10,.10,.11),(.70,.70,.72),.6); CR.specs(h,mat('HemSpecs',(.60,.03,.05),.25,Coat_Weight=1.),.0205,.0019,.8)
    G=h.garments['outfit_toigo_female_suit'][0]; nz=h.rig.data.bones['Neck'].head_local.z; ty=mat('Tape',(.98,.78,.10),.5); ink=mat('TapeInk',(.02,.02,.02),.5); fr=lambda x,z:(lambda q:float(q[:,1].min()) if len(q) else -.12)(G[(np.abs(G[:,2]-z)<.03)&(np.abs(G[:,0]-x)<.03)]); L=[]
    for sx in(-1,1):
        P=[V((sx*(.062+.012*min(1,u*3)),fr(sx*.07,nz-.02-.46*u)-.012 if u>0 else fr(sx*.06,nz-.03)+.03,nz+.012-.50*u-(.10*u if sx<0 else 0))) for u in np.linspace(0,1,12)]
        for i,(p,q) in enumerate(zip(P,P[1:])):
            d=p-q; o=prim('box',(p+q)/2,(.021,.0022,d.length+.003),ty,bevel=0); o.matrix_world=Matrix.Translation((p+q)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4(); L.append(o); k=prim('box',(0,0,0),(.012,.0030,.0022),ink,bevel=0); k.matrix_world=o.matrix_world.copy(); L.append(k)
    bk=G[(np.abs(G[:,0])<.05)&(np.abs(G[:,2]-nz-.01)<.03)]; y=float(bk[:,1].max())+.006 if len(bk) else .06; r=[V((.070*math.cos(a),(y-.03)*.5+(y+.03)*.5*math.sin(a),nz+.016+.012*math.sin(a))) for a in np.linspace(0,pi,14)]
    for p,q in zip(r,r[1:]): d=q-p; o=prim('box',(p+q)/2,(d.length+.003,.0022,.021),ty,bevel=0); o.matrix_world=Matrix.Translation((p+q)/2)@Matrix.Rotation(math.atan2(d.y,d.x),4,'Z'); L.append(o)
    h.rigid('Spine2',L,'tape'); h.TALL=1.; return h
def dummy(dress=None,col=(.86,.84,.80)):
    """a shop-window mannequin without a face"""
    def hide(s): j=[s.bones.index(b) for b in s.bones if b in('Head','HeadTop_End')]; B=to_blender(s.P); return s.W[:,j].sum(1)>.5
    h=FO.Folk(dict(shape={'macrodetails/caucasian-male-young':1.,'macrodetails/universal-male-young-averagemuscle-averageweight':1.},expressions={},skin='skin_middleage_caucasian_male.jpg',hide=hide,dress=[O('toigo_male_double-breasted_suit'),SH((.03,.02,.02))] if dress is None else dress))
    m=mat('DummyWhite',col,.28,Coat_Weight=.6); b=h.parts['body'].data; b.materials.clear(); b.materials.append(m); n=h.rig.data.bones['Neck'].head_local; H=h.rig.data.bones['Head'].head_local; import base; g=prim('sph',H+V((0,-.012,.088)),(.150,.190,.235),m,bevel=0,seg=40); k=prim('cyl',(n+H)/2+V((0,.0,.02)),(.105,.105,.17),m,bevel=0); h.rigid('Head',[g,k],'egg'); h.sk_mouth=V((0,-.1,H.z+.05)); h.TALL=1.; return h
