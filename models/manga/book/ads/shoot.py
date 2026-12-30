"""shoot.py NAME [prev] : renders the passes of one ad picture from a finished short's own scene (jobs.py says which shot).
Runs the film's own film.py in its workspace and steps in where it would render."""
import sys,os,json,re,types,runpy,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from jobs import JOBS
name=sys.argv[1]; PREV='prev' in sys.argv; LIST='list' in sys.argv; Z=float(os.environ.get('AD_Z','1')); j=JOBS[name]; WS=os.environ.get('AD_WS','/tmp/w'); OUT=os.environ.get('AD_OUT',HERE+'/out')+'/'
os.makedirs(OUT,exist_ok=True); d=f"{WS}/{j['film']}/{j.get('dir','film')}"; os.chdir(d); sys.path.insert(0,d)
import bpy
from mathutils import Vector as V
import shots
s=[x for x in shots.SHOTS if x['id']==j['shot']][0]; s['board']=[j['t']]
for k in j.get('drop',()): s.pop(k,None)
if 'mk' in j: j['mk'](s,shots)
real=bpy.ops
def root(o): return o if o.parent is None else root(o.parent)
def render(**kw):
    sc=bpy.context.scene; r=sc.render; cam=sc.camera; cd=cam.data; cy=sc.cycles
    c=j.get('cam')
    if c:
        cam.animation_data_clear(); cd.animation_data_clear(); cam.constraints.clear(); cam.parent=None; cam.rotation_mode='QUATERNION'
        cam.location=V(c['at']); cam.rotation_quaternion=(V(c['look'])-V(c['at'])).to_track_quat('-Z','Y'); cd.lens=c['lens']
    if 'zoom' in j: cd.animation_data_clear(); cd.lens*=j['zoom']; cd.shift_y=j.get('shift',0)
    cd.dof.use_dof=False; cd.sensor_fit='HORIZONTAL'; r.use_motion_blur=False; r.use_border=False
    if LIST:
        for o in sorted({root(o).name for o in bpy.data.objects}): print('OBJ',o,tuple(round(x,2) for x in bpy.data.objects[o].location))
        for t in bpy.data.objects:
            if t.type in('MESH','FONT','CURVE'): print('MESH',t.name,[m.name for m in t.data.materials if m][:3],tuple(round(x,2) for x in (t.matrix_world@V(t.bound_box[0]))))
    H=j.get('hide',()); gone=lambda n:any(n==h[1:] if h[0]=='=' else n.startswith(h) for h in H)
    for o in list(bpy.data.objects):
        if gone(o.name) or gone(root(o).name): o.animation_data_clear(); o.hide_render=True
    if 'fn' in j: j['fn'](bpy,V)
    w,h=[int(x*Z) for x in j['res']]; r.resolution_percentage=100; r.threads_mode='FIXED'; r.threads=2
    if PREV:
        k=640/w; r.resolution_x,r.resolution_y=640,int(h*k); cy.samples=10; r.filepath=OUT+name+'_prev.png'; real.render.render(write_still=True); sys.stdout.flush(); os._exit(0)
    for i,m in enumerate(bpy.data.materials): m.pass_index=i+1
    for i,o in enumerate(bpy.data.objects): o.pass_index=i+1
    json.dump(dict(mat={i+1:m.name for i,m in enumerate(bpy.data.materials)},ob={i+1:o.name for i,o in enumerate(bpy.data.objects)}),open(OUT+name+'.json','w'))
    # the picture itself, denoised: tones and colours
    r.resolution_x,r.resolution_y=w*2,h*2; cy.samples=14; r.image_settings.file_format='PNG'; r.filepath=OUT+name+'_c.png'; real.render.render(write_still=True)
    # glass is left out of the lines, or it comes out as noise
    for m in bpy.data.materials:
        if not m.node_tree: continue
        N=m.node_tree.nodes; b=[x for x in N if x.type=='BSDF_PRINCIPLED']; gl=re.search('glass|pane$|pane\\.|^jar',m.name,re.I) or any(x.type in('BSDF_GLASS','BSDF_TRANSPARENT','BSDF_REFRACTION') for x in N) or any(x.inputs['Transmission Weight'].default_value>.3 for x in b)
        if gl and not m.name.startswith(('Eye','Trail')):
            print('GLASS',m.name); q=N.new('ShaderNodeBsdfTransparent')
            for o in N:
                if o.type=='OUTPUT_MATERIAL': m.node_tree.links.new(q.outputs[0],o.inputs[0])
    # crisp geometry at twice the size: lines
    vl=sc.view_layers[0]; vl.use_pass_z=vl.use_pass_normal=vl.use_pass_object_index=vl.use_pass_material_index=vl.use_pass_diffuse_color=vl.use_pass_emit=True
    im=r.image_settings; im.media_type='MULTI_LAYER_IMAGE'; im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='32'; r.use_persistent_data=False
    cy.samples=1; cy.use_adaptive_sampling=False; cy.use_denoising=False; cy.pixel_filter_type='BOX'; cy.filter_width=.01; cy.max_bounces=1; cy.transparent_max_bounces=32; r.resolution_x,r.resolution_y=w*2,h*2
    r.filepath=OUT+name+'_g.exr'; real.render.render(write_still=True)
    import OpenEXR; g={}
    for p in OpenEXR.File(r.filepath).parts:
        for n,ch in p.channels.items(): g[n.replace('ViewLayer.','').replace('View Layer.','').replace('RenderLayer.','')]=ch.pixels
    np.savez(OUT+name+'.npz',mi=g['Material Index.X'].astype(np.uint16),oi=g['Object Index.X'].astype(np.uint16),n=np.stack([g['Normal.'+k] for k in'XYZ'],2).astype(np.float16),z=np.minimum(g['Depth.Z'],1e4).astype(np.float32),alb=g['Diffuse Color'].astype(np.float16))
    os.remove(r.filepath); print('DONE',name); sys.stdout.flush(); os._exit(0)
class P:
    render=types.SimpleNamespace(render=render)
    def __getattr__(self,k): return getattr(real,k)
bpy.ops=P(); sys.modules['bpy.ops']=bpy.ops
main='film3.py' if j['film']=='rug-pull' else 'film.py'; sys.argv=[main,'board','--shot',j['shot']]; runpy.run_path(main,run_name='__main__')
