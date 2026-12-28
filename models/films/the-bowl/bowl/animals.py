"""Animals as single meshes with painted colours, facing -Y, standing on the floor. animal(name) -> object"""
import bpy, os, json, glob, math, numpy as np
from mathutils import Matrix, Vector
A='~/w/ext/animaJS/'; PL='~/w/ext/polyanimal/models/'; DB='~/w/ext/3-dreams-of-black/tests/morph_colors_extractor2/results/'; C=os.path.dirname(os.path.abspath(__file__))+'/animals_data/'
# name: pack, model, length in metres (as shown in the film), turn
LIST=dict(pig=('farmyard','pig',1.25,-90),llama=('flock','llama',1.5,-90),goat=('flock','goat',1.15,-90),rooster=('poultry','rooster',.75,-90),duck=('poultry','domestic-duck',.62,-90),goose=('poultry','domestic-goose',.8,-90),raccoon=('predators','raccoon',.85,-90),hedgehog=('woodlandEdge','hedgehog',.45,-90),bear=('sculpt','brown-bear',1.9,-90),dachshund=('companions','dachshund',.85,-90),
  frog=('poly','american-bullfrog',.55,-90),tortoise=('poly','aldabra-giant-tortoise',1.05,-90))
def build(n):
    pack,nm,L,turn=LIST[n]; before=set(bpy.data.objects); p={'sculpt':A+f'extras/sculpts/{nm}.glb','poly':(glob.glob(PL+f'*/{nm}.lod0.glb')+[''])[0]}.get(pack,A+f'assets/animals-{pack}.glb'); bpy.ops.import_scene.gltf(filepath=p); bpy.context.view_layer.update()
    parts=['body','head','neck','tail','mantle','armL','armR','handL','handR','feet','shank','tibia']; V=[];F=[];K=[];k=0
    new=[o for o in bpy.data.objects if o not in before]; dg=bpy.context.evaluated_depsgraph_get()
    for o in new:
        if o.type!='MESH' or 'Ico' in o.name: continue
        if pack not in('poly','sculpt') and not any(o.name==f'{nm}-{q}' for q in parts): continue
        if pack=='sculpt' and '.001' in o.name: continue
        me=o.data; v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); mw=np.array(o.matrix_world); v=v.reshape(-1,3)@mw[:3,:3].T+mw[:3,3]
        if '-arm' in o.name or '-hand' in o.name: o['skip']=1
        c=me.color_attributes['Color']; q=np.empty(len(c.data)*4); c.data.foreach_get('color',q); q=q.reshape(-1,4)
        if c.domain=='CORNER': li=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',li); z=np.zeros((len(v),4)); z[li]=q; q=z
        q=q.copy(); im=next((n.image for mt in me.materials if mt and mt.use_nodes for n in mt.node_tree.nodes if n.type=='TEX_IMAGE' and n.image and any(l.to_socket.name in('Base Color','A','B','Color') for l in n.outputs[0].links) and n.image.colorspace_settings.name=='sRGB'),None)
        if im and me.uv_layers:
            W,H=im.size; px=np.empty(W*H*4,np.float32); im.pixels.foreach_get(px); px=px.reshape(H,W,4)[:,:,:3]; uv=np.empty(len(me.loops)*2); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,2)%1; li=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',li); col=np.zeros((len(v),3)); cnt=np.zeros(len(v)); smp=px[(uv[:,1]*(H-1)).astype(int),(uv[:,0]*(W-1)).astype(int)]; smp=np.where(smp<=.04045,smp/12.92,((smp+.055)/1.055)**2.4); np.add.at(col,li,smp); np.add.at(cnt,li,1); q[:,:3]*=col/np.maximum(cnt,1)[:,None]; print('   texture',im.name,im.size[:])
        f=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',f); f=f.reshape(-1,3); print('  ',o.name,(v.max(0)-v.min(0)).round(2),v.min(0).round(2)); 
        for off in((-1,1) if o.name[len(nm)+1:] in('feet','shank','tibia') else (0,)): V.append(v+[0,off*(.035 if nm!='domestic-goose' else .06),0]);F.append(f+k);K.append(q);k+=len(v)
    for o in new: bpy.data.objects.remove(o)
    V,F,K=np.concatenate(V),np.concatenate(F),np.concatenate(K); a=math.radians(turn); R=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]); V=V@R.T; s=L/(V[:,1].max()-V[:,1].min()); V=(V-[(V[:,0].min()+V[:,0].max())/2,(V[:,1].min()+V[:,1].max())/2,V[:,2].min()])*s
    os.makedirs(C,exist_ok=True); np.savez(C+n+'.npz',V=V.astype(np.float32),F=F,K=K.astype(np.float32))
def animal(n):
    if n=='seal': return seal()
    if not os.path.exists(C+n+'.npz'): build(n)
    d=np.load(C+n+'.npz'); me=bpy.data.meshes.new(n); me.from_pydata(d['V'].tolist(),[],d['F'].tolist()); me.shade_smooth(); c=me.color_attributes.new('Color','FLOAT_COLOR','POINT'); c.data.foreach_set('color',d['K'].ravel()); o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); me.materials.append(coat(n)); return o
def coat(n):
    m=bpy.data.materials.new('Coat_'+n); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='Color'; L.new(a.outputs['Color'],p.inputs['Base Color']); wet=n in('frog','seal'); p.inputs['Roughness'].default_value=.22 if wet else .68; p.inputs['Sheen Weight'].default_value=0 if wet or n=='tortoise' else .3
    if n in('goat','llama','raccoon','bear','pig','hedgehog','dachshund'):
        c=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,.18,1); L.new(c.outputs['Object'],mp.inputs[0]); w=N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=260 if n!='llama' else 90; w.inputs['Detail'].default_value=3; L.new(mp.outputs[0],w.inputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.5 if n!='pig' else .15; b.inputs['Distance'].default_value=.004; L.new(w.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal'])
    return m
def seal(L=1.55):
    x=open(DB+'seal.js').read(); import re; j={k:json.loads(re.search(r'"?'+k+r'"?\s*:\s*(\[[^\]]*\])',x).group(1)) for k in('vertices','faces')}; mu=re.search(r'"?uvs"?\s*:\s*\[\[(.?)',x); j['uvs']=[[1]] if mu and mu.group(1) not in ']' else []; V=np.array(j['vertices'],float).reshape(-1,3); f=j['faces']; F=[];i=0
    nn=len(j.get('normals',[])); 
    while i<len(f):
        t=f[i]; i+=1; q=4 if t&1 else 3; F.append(f[i:i+q]); i+=q
        if t&2: i+=1
        uv=len([u for u in j.get('uvs',[]) if u])
        if t&4: i+=uv
        if t&8: i+=q*uv
        if t&16: i+=1
        if t&32: i+=q
        if t&64: i+=1
        if t&128: i+=q
    V=np.stack([V[:,0],-V[:,2],V[:,1]],1); s=L/(V[:,1].max()-V[:,1].min()); print('seal',len(V),len(F),(V.max(0)-V.min(0)).round(1)); V=(V-[(V[:,0].min()+V[:,0].max())/2,(V[:,1].min()+V[:,1].max())/2,V[:,2].min()])*s
    me=bpy.data.meshes.new('seal'); me.from_pydata(V.tolist(),[],F); me.shade_smooth(); o=bpy.data.objects.new('seal',me); bpy.context.scene.collection.objects.link(o); w=o.modifiers.new('w','WELD'); w.merge_threshold=.002; u=o.modifiers.new('u','SUBSURF'); u.levels=2; u.render_levels=3
    m=bpy.data.materials.new('SealCoat'); m.use_nodes=True; t=m.node_tree; N,K=t.nodes,t.links; p=N['Principled BSDF']; c=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=16; n.inputs['Detail'].default_value=3; K.new(c.outputs['Object'],n.inputs[0]); r=N.new('ShaderNodeValToRGB'); K.new(n.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.40; e[0].color=(.035,.036,.040,1); e[1].position=.60; e[1].color=(.17,.17,.175,1); K.new(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.28; p.inputs['Coat Weight'].default_value=.5; me.materials.append(m); return o
# helmet: head-top position as fractions of the bounding box (x centre, y from the nose, z from the floor), size, pitch; neck: how far back the head turns from
HAT=dict(pig=(.10,.93,1.0,-.1,.30),llama=(.10,.985,.95,.1,.28),goat=(.16,.80,.72,.1,.30),rooster=(.13,.97,.5,0,.35),duck=(.17,.98,.52,0,.35),bear=(.12,.93,1.6,.1,.35),frog=(.22,1.0,.95,-.1,.4),tortoise=(.075,.93,.66,0,.28),seal=(.20,.98,1.05,-.05,.35),raccoon=(.12,.98,.6,0,.3),goose=(.12,.99,.55,0,.4),dachshund=(.12,.98,.55,0,.3))
SQUAD=['pig','llama','rooster','goat','duck','tortoise','frog','seal']
def soldier(n,hat=True):
    """an animal still wearing its helmet, with shape keys: turn (head to its left), nod (head up)"""
    import people,props
    o=animal(n)
    if o.modifiers: dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); mats=list(o.data.materials); bpy.data.objects.remove(o); o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o)
    if n=='seal':   # big dark eyes and a nose
        me=o.data; V=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); L=np.ptp(V[:,1]); hz_=.35*V[:,2].max(); q_=V[(V[:,2]>hz_)&(V[:,1]<V[V[:,2]>hz_][:,1].min()+.13)]; hx=float((q_[:,0].min()+q_[:,0].max())/2); y0=float(q_[:,1].min()); print('seal head x',hx); eb=people.mat('SealEye',(.006,.005,.005),.04); E=[]
        for sx in(-1,1):
            k=(np.abs(V[:,1]-(y0+.115))<.02)&(np.abs(V[:,0]-hx-sx*.062)<.014); z=V[k][:,2].max() if k.any() else .2; E.append(people.prim('sph',Vector((hx+sx*.060,y0+.112,z-.006)),(.044,.044,.044),eb,bevel=0))
        k=(np.abs(V[:,0]-hx)<.03)&(V[:,2]>hz_); t=V[k][V[k][:,1].argmin()]; E.append(people.prim('sph',Vector((hx,t[1]+.006,t[2]+.012)),(.036,.024,.024),eb,bevel=0)); o=props.join([o]+E,n); o['hx']=hx
    me=o.data; V=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); lo,hi=V.min(0),V.max(0); hy,hz,sc,pit,neck=HAT[n]; L=hi[1]-lo[1]
    if hat:
        y=lo[1]+hy*L; k=np.abs(V[:,1]-y)<.03*L; hx=o.get('hx',0.); k&=np.abs(V[:,0]-hx)<.05*L; top=V[k][:,2].max() if k.any() else hi[2]*hz
        if n=='goat': top=np.percentile(V[k][:,2],85)
        h=people.helmet_prop(SQUAD.index(n) if n in SQUAD else 0); h.data.transform(Matrix.Translation((hx,y,top+.012*sc))@Matrix.Rotation(pit,4,'X')@Matrix.Scale(sc,4)@Matrix.Translation((0,0,.025))); col=np.empty(len(me.vertices)*4)
        if 'Color' in me.color_attributes: me.color_attributes['Color'].data.foreach_get('color',col)
        nv=len(V); o=props.join([o,h],n); me=o.data
        if col.any(): c=me.color_attributes.new('Color','FLOAT_COLOR','POINT'); c.data.foreach_set('color',np.concatenate([col,np.ones((len(me.vertices)-nv)*4)]))
    V=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); a=lo[1]+neck*L; b=lo[1]+max(.02,neck-.16)*L; u=np.clip((a-V[:,1])/(a-b),0,1); u=u*u*(3-2*u)
    if hat: u[nv:]=1
    if n in('llama','goose','rooster'): zz=lo[2]+.55*(hi[2]-lo[2]); q=np.clip((V[:,2]-zz)/(.2*(hi[2]-lo[2])),0,1); u=np.maximum(u,q*(V[:,1]<a+.1*L)); u=u*(V[:,2]>zz-.1)
    piv=np.array([0,a,np.median(V[u>.9][:,2])*.6+.4*lo[2] if n in('llama','goose') else np.median(V[u>.9][:,2])]); o.shape_key_add(name='Basis')
    for nm,ax in(('turn',2),('nod',0)):
        an=math.radians(30)*(1 if ax==2 else -1); Q=V-piv; c,s=np.cos(an*u),np.sin(an*u); X=Q.copy()
        if ax==2: X[:,0]=c*Q[:,0]-s*Q[:,1]; X[:,1]=s*Q[:,0]+c*Q[:,1]
        else: X[:,1]=c*Q[:,1]-s*Q[:,2]; X[:,2]=s*Q[:,1]+c*Q[:,2]
        k=o.shape_key_add(name=nm); k.value=0; k.slider_min=-1.5; k.slider_max=1.5; k.data.foreach_set('co',(X+piv).astype(np.float32).ravel())
    return o
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; L=['seal','pig','llama','goat','rooster','duck','bear','raccoon','frog','tortoise','goose','dachshund']
    for i,n in enumerate(L): o=soldier(n); o.location=((i%6)*1.9,-(i//6)*3.2,0); o.rotation_euler=(0,0,.75)
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.4,.4,.42,1); l=bpy.data.lights.new('l','SUN'); l.energy=3; q=bpy.data.objects.new('l',l); q.rotation_euler=(.7,.3,0); sc.collection.objects.link(q)
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=11.5; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); o.location=(4.75,-12,6.5); o.rotation_euler=(math.radians(65),0,0); sc.camera=o; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.use_denoising=True; r.resolution_x=1700; r.resolution_y=760; r.filepath='/tmp/an.png'; bpy.ops.render.render(write_still=True)
