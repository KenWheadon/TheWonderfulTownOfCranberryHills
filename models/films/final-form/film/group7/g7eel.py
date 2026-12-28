# ---- crispy batter
BAT=noise_mat('batter',(.20,.062,.010),(.56,.25,.045),17,.5,1.0,.34,.62,coat=.22,sss=.05)
def crunchy():
    nt=BAT.node_tree;b=nt.nodes['Principled BSDF'];u=[n for n in nt.nodes if n.type=='BUMP'][0];u.inputs['Distance'].default_value=.012
    for n in nt.nodes:
        if n.type=='TEX_NOISE' and n.outputs[0].links[0].to_node==u:n.inputs['Scale'].default_value=75;n.inputs['Detail'].default_value=6
crunchy();tx=bpy.data.textures.new('crunch','CLOUDS');tx.noise_scale=.028;tx.noise_depth=2;FRIED=[]
for o in list(EE.objs.values())+EE.xt:
    e=[x for q in EE.fh.eyes for x in q['obs']]
    if o in e or o in EE.fh.teethob or o is EE.fh.thr or o in EE.fh.nos:continue
    for i,m in enumerate(o.data.materials):
        if i==0:FRIED.append((o,i,m))
    if o not in(EE.fh.fl,EE.fh.dors):d=o.modifiers.new('crunch','DISPLACE');d.texture=tx;d.strength=.030;d.mid_level=.42;d.texture_coords='LOCAL';d.show_render=d.show_viewport=False
def fried(on):
    for o,i,m in FRIED:
        o.data.materials[i]=BAT if on else m
        if 'crunch' in o.modifiers:o.modifiers['crunch'].show_render=o.modifiers['crunch'].show_viewport=on
