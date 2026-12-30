"""mug.py : the Snail's photograph for the WANTED poster, once, into t/mug.png"""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import bpy, base, math; from mathutils import Vector as V
sc=base.fresh(); import props as K; K._c.clear(); import snail as SN, gear as G; sc=bpy.context.scene
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.72,.62,1); w.node_tree.nodes['Background'].inputs[1].default_value=.7
n=SN.Snail(dict(at=(0,0),yaw=38,v=0,blinks=[],face={'smile':[[0,.9]],'lid':[[0,.42]]})); n.bake([1],lambda f:0,[]); G.area((1.5,-3,2.4),(0,0,.6),1.4,140,(1,.95,.88))
c=bpy.data.cameras.new('c'); o=base.link(bpy.data.objects.new('c',c)); o.location=(.55,-3.6,1.05); c.lens=52; o.rotation_euler=(V((.22,-.35,.70))-o.location).to_track_quat('-Z','Y').to_euler(); sc.camera=o
r=sc.render; r.engine='CYCLES'; sc.cycles.samples=48; sc.cycles.use_denoising=True; r.resolution_x,r.resolution_y=620,520; r.film_transparent=False; sc.view_settings.view_transform='AgX'; sc.frame_set(1); r.filepath=H+'/../t/mug.png'; bpy.ops.render.render(write_still=True)
