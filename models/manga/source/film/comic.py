"""comic.py PANEL [PANEL..] : renders the art passes of one comic panel to ~/w/art/PANEL_{b,g}.exr (b: light and colour, g: crisp geometry for the ink lines)"""
import bpy,sys,os,copy,time
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
if os.path.basename(H)[4:] in('3','4','5','6','7','8','9','12'): os.environ['FILM_VO']=os.path.expanduser(f'~/w/c{os.path.basename(H)[4:]}/vo/')      # its recordings share names with chapter 2's
import film as F
from shots import SHOTS
from panels import PANELS
import panels; D2=getattr(panels,'DRAFT2',False)      # chapters redrawn with melt.py and spag.py
SC=float(os.environ.get('SC','1')); BOOK=os.path.basename(os.path.dirname(os.path.abspath(__file__)))[4:]; D=os.path.expanduser(f'~/w/art{BOOK}/' if SC==1 else f'~/w/rough{BOOK}/'); os.makedirs(D,exist_ok=True); BY={s['id']:s for s in SHOTS}; BOOK='15' if BOOK=='fl' else BOOK      # Floppy Business is drawn like chapter 15
def merge(a,b):
    for k,v in b.items():
        if isinstance(v,dict) and isinstance(a.get(k),dict): merge(a[k],v)
        else: a[k]=v
def render(pid):
    t0=time.time(); p=PANELS[pid]; s=BY[p['s']]; s={k:(dict(v) if isinstance(v,dict) else list(v) if isinstance(v,list) else v) for k,v in s.items()}
    for k in p.get('drop',()): s.pop(k,None)
    st_=p.get('set',{}); merge(s,st_() if callable(st_) else st_)      # callable: when it needs something from shots.py
    if 'mk' in p: p['mk'](s)      # changes that need Blender's own types
    if 'cam' in p: s['cam']={**s['cam'],**p['cam']}
    if BOOK=='3': import shots as SS; SS.BS=p.get('bs',1.25)      # size of the giant hands
    f=round(p['t']*24)+1; R=F.build(s,'final',[f]); sc=R.sc; R.go(f); r=sc.render; w,h=[int(x*SC) for x in p['res']]; r.resolution_x,r.resolution_y=w,h; r.resolution_percentage=100
    cd=sc.camera.data; cd.dof.use_dof=False; cd.sensor_fit='HORIZONTAL'
    if p.get('roll'): 
        from mathutils import Quaternion; import math
        sc.camera.animation_data_clear(); sc.camera.rotation_quaternion=sc.camera.rotation_quaternion@Quaternion((0,0,1),math.radians(p['roll']))
    for w_ in p.get('nofg',()):
        for o in list(R.A[w_].p.parts.values())+[o for o in bpy.data.objects if o.name.startswith('revolver')]: o.animation_data_clear(); o.hide_render=True
    R.pt=p['t']; R.PT={}      # places a panel's fn wants to hand to the lettering, for speed lines and the like
    if 'fn' in p: p['fn'](bpy,R)
    if D2: import melt; melt.split()
    for o in bpy.data.objects:
        for m in o.modifiers:
            if m.type=='SUBSURF': m.render_levels=min(2,m.render_levels)
    for m in bpy.data.materials:
        if m.name.endswith('_glass'):
            t=m.node_tree; n=t.nodes.new('ShaderNodeBsdfTransparent'); t.links.new(n.outputs[0],[x for x in t.nodes if x.type=='OUTPUT_MATERIAL'][0].inputs[0])
    for i,m in enumerate(bpy.data.materials): m.pass_index=i+1
    for i,o in enumerate(bpy.data.objects): o.pass_index=i+1
    from bpy_extras.object_utils import world_to_camera_view as wc; from mathutils import Vector as V; import shrimp as S; bpy.context.view_layer.update(); PT={}; r.resolution_x,r.resolution_y=w,h
    if p.get('nowall'):
        for o in bpy.data.objects:
            if o.type=='MESH':
                b=[o.matrix_world@V(c) for c in o.bound_box]; 
                if min(c.x for c in b)>2.55: o.hide_render=True
    for o in bpy.data.objects:       # a lit window that hung over the name of the bank
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name=='LitPane' and abs((o.matrix_world@V(o.bound_box[0])).x-1.32)<.3: o.hide_render=True
    for o in bpy.data.objects:
        if o.name.startswith(tuple(p.get('hide',()))or('~',)): o.animation_data_clear(); o.hide_render=True
    if BOOK in('9','10','11','12') and 'box' in p:      # no word near the cut: a sign that runs over the safe line loses its letters (Ken, December 29: nothing to read in the bleed)
        import trim; bx,by=p['box']; pw,ph=p['res']
        for o in bpy.data.objects:
            if o.type!='FONT' or o.hide_render: continue
            q=[wc(sc,sc.camera,o.matrix_world@V(c)) for c in o.bound_box]
            if min(c.z for c in q)<=0: continue
            X=[(1-c.x if p.get('flip') else c.x)*pw for c in q]; Y=[(1-c.y)*ph for c in q]; x0,x1,y0,y1=max(min(X),0),min(max(X),pw),max(min(Y),0),min(max(Y),ph)
            if x1<=x0 or y1<=y0: continue
            if x0+bx<trim.SAFE-6 or y0+by<trim.SAFE-6 or x1+bx>trim.PW-trim.SAFE+6 or y1+by>trim.PH-trim.SAFE+6: o.animation_data_clear(); o.hide_render=True; print('EDGETEXT',pid,repr(o.data.body))
    def pr(k,q): c=wc(sc,sc.camera,V(q)); PT[k]=((1-c.x if p.get('flip') else c.x)*w,(1-c.y)*h,c.z)
    for k,a in R.A.items(): pr(k,a.mouth(p['t']))
    gu=getattr(R,'gun',None)
    if gu: pr('gun',gu.muzzle(p['t']))
    if 'hit' in p: pr('hit',p['hit'])
    if 's' in R.A and R.A['s'].d.get('gun'): pr('gun',S.gun_matrix(R.A['s'],p['t'])@S.MUZZLE)
    for i,q in enumerate(getattr(R,'hits',[])): pr('hit',q)
    for k_,q in R.PT.items(): pr(k_,q)
    who=set(o.name for a in R.A.values() for o in a.p.parts.values()); fg=[o.name for o in bpy.data.objects if o.name in who or o.name.startswith(('half_','runner_','bag','revolver','gun','pearls','badge','fork')+tuple(p.get('fgx',())))]; no=set(o.name for w in p.get('nofg',()) if w in R.A for o in R.A[w].p.parts.values())|({'revolver'} if p.get('nofg') else set()); fg=[n for n in fg if n not in no]
    root=lambda o:o.name if o.parent is None else root(o.parent)
    fg+=[o.name for o in bpy.data.objects if p.get('fgr') and root(o).startswith(tuple(p['fgr']))]      # things made of parts: a bowl, a hot dog, a rocket
    for o in bpy.data.objects:
        if any(m and m.name.startswith(('PuffS','Wisp')) for m in getattr(o.data,'materials',[]) or []) or o.name.startswith('muzzle'): o.animation_data_clear(); o.hide_render=True
    import json; json.dump(dict(rim=[o.name for w in p.get('rim',()) if w in R.A for o in R.A[w].p.parts.values()],fg=fg,pt=PT,mat={i+1:m.name for i,m in enumerate(bpy.data.materials)},ob={i+1:o.name for i,o in enumerate(bpy.data.objects)}),open(D+pid+'.json','w'))
    vl=sc.view_layers[0]; vl.use_pass_z=vl.use_pass_normal=vl.use_pass_object_index=vl.use_pass_material_index=vl.use_pass_diffuse_color=vl.use_pass_diffuse_direct=vl.use_pass_diffuse_indirect=vl.use_pass_glossy_direct=vl.use_pass_emit=True
    im=r.image_settings; im.media_type='MULTI_LAYER_IMAGE'; im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='16'; r.use_persistent_data=False; cy=sc.cycles
    lp=.45 if BOOK in('7','9','10','12','14','15','16','17','18','19','20','21','22','23','24','25','26','27','28','29','30','fb') else .6; r.resolution_x,r.resolution_y=int(w*lp),int(h*lp); cy.samples=p.get('spp',8 if BOOK in('7','9','10','12','14','15','16','17','18','19','20','21','22','23','24','fb') else 10) if SC==1 else 8; cy.use_denoising=False; cy.max_bounces=3; cy.diffuse_bounces=1; cy.use_adaptive_sampling=False; cy.use_light_tree=True; r.threads_mode='FIXED'; r.threads=2
    r.use_motion_blur=False; r.filepath=D+pid+'_b.exr'; bpy.ops.render.render(write_still=True)
    vl.use_pass_diffuse_direct=vl.use_pass_diffuse_indirect=vl.use_pass_glossy_direct=vl.use_pass_emit=False; cy.samples=1; cy.use_denoising=False; cy.pixel_filter_type='BOX'; cy.filter_width=.01; cy.max_bounces=1; r.resolution_x,r.resolution_y=w*2,h*2; im.color_depth='32'
    for o in bpy.data.objects:
        pass
    r.filepath=D+pid+'_g.exr'; bpy.ops.render.render(write_still=True); from pack import pack; pack(D,pid); print('DONE',pid,round(time.time()-t0))
for a in sys.argv[1:]:
    if os.path.exists(D+a+'.npz') and not os.environ.get('FORCE') and SC==1: continue
    try: render(a)
    except Exception: import traceback; print('FAILED',a); traceback.print_exc()
