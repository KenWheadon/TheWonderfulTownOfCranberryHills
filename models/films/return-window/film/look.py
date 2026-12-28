import bpy,sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import addon_utils; from mathutils import Vector as V
def go(out,cams,res=(700,900),spp=16):
    import gear as G
    s=bpy.context.scene; w=s.world or bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.55,.6,1); w.node_tree.nodes['Background'].inputs[1].default_value=.4
    G.area((-1.5,-2,2.5),(0,0,.8),1.2,90); G.area((2,-1,1.5),(0,0,.8),1.,30); r=s.render; r.engine='CYCLES'; s.cycles.samples=spp; s.cycles.use_denoising=True; r.resolution_x,r.resolution_y=res; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    for i,(at,to,l) in enumerate(cams):
        c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); c.lens=l; c.clip_start=.01; o.location=at; o.rotation_euler=(V(to)-V(at)).to_track_quat('-Z','Y').to_euler(); s.camera=o; r.filepath=f'{out}_{i}.png'; bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles'); import nana as N
    h=N.nana() if sys.argv[1]=='nana' else N.todd()
    if 'slime' in sys.argv: N.slime(h)
    g=h.ground; top=h.sk['top']; print('height',top-g,'eye',h.eye.z-g,'mouth',h.sk_mouth.z-g); z=(top+g)/2
    H=top-g; go(f"{os.path.expanduser('~/w/t/')}look_{'_'.join(sys.argv[1:])}",[((-.5*H,-2.4*H,z),(0,0,z),50),((.12*H,-.6*H,h.eye.z),(0,0,h.eye.z-.03),50)])
