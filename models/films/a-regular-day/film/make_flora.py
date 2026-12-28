import bpy; from base import *
fresh(); keep=[]
for n,part,new,ratio in(('tree_small_02','tree_small_02','fl_maple',1),('island_tree_02','island','fl_island',1),('pine_sapling_medium','_b_','fl_pine',1)):
    o=asset(n,part)[0]; bpy.context.view_layer.objects.active=o; o.name=new; o.location=(0,0,0); print(new,len(o.data.polygons),[m.name for m in o.data.materials],[sum(1 for p in o.data.polygons if p.material_index==i) for i in range(len(o.data.materials))]); keep.append(o)
bpy.data.libraries.write(HERE+'/flora.blend',set(keep),compress=False)
