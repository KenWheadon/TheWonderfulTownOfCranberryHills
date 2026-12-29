"""bakelib.py : keeps posed people of the avatar films as plain meshes. keep(name, objects) after every pose, save(folder, name, meta) at the end -> NAME.blend, NAME.json"""
import bpy,json,os
KEPT=[]
def keep(name,objs):
    dg=bpy.context.evaluated_depsgraph_get(); n=0
    for o in objs:
        if o.hide_render or o.type not in('MESH','CURVE'): continue
        for m in o.modifiers:
            if m.type=='SUBSURF': m.levels=min(1,m.render_levels)
        dg.update(); e=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(e,preserve_all_data_layers=True,depsgraph=dg)
        if not len(me.polygons): continue
        me.transform(e.matrix_world); me.name=f'{name}~{o.name}'; c=bpy.data.objects.new(me.name,me); KEPT.append(c); n+=1
    print(name,n,'parts',flush=True)
def save(out,name,meta):
    os.makedirs(out,exist_ok=True); im={n.image for o in KEPT for m in o.data.materials if m and m.node_tree for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image}
    for i in im:
        if i.size[0]>1024: i.scale(1024,1024*i.size[1]//i.size[0])
        i.pack()
    bpy.data.libraries.write(f'{out}/{name}.blend',set(KEPT),compress=True,fake_user=True); json.dump(meta,open(f'{out}/{name}.json','w')); print('saved',name,round(os.path.getsize(f'{out}/{name}.blend')/1e6,1),'MB')
