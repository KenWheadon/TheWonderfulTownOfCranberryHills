from eel import Eel,RED
EE=Eel()
bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=1);io=bpy.context.object;bpy.ops.object.shade_smooth();BM_=io.data;BM_.materials.append(mat('obub',color=(.80,.46,.12),rough=.05,coat=1));bpy.data.objects.remove(io);BB=[(inst(BM_,'bb'),rr.random(),rr.uniform(-1,1),rr.uniform(-1,1),rr.uniform(.006,.022),rr.uniform(1.6,3.4)) for _ in range(210)]
def bubbles(t,k,c=(0,0),z=.86,sx=.58,sy=.38,near=.0):
    for i,(o,ph,a,b,r,v) in enumerate(BB):
        o.hide_render=i>=k*len(BB);n=int(t*v+ph);u=(t*v+ph)%1;h=lambda s:(math.sin((i+1)*12.9898+n*78.233+s)*43758.5453)%1*2-1
        x,y=h(0),h(3.1)
        if near and i%3:an=h(5)*math.pi;q=.17+.10*abs(h(7));x,y=(c[0]+q*math.cos(an))/sx,(c[1]+q*.9*math.sin(an))/sy
        g=r*min(1,u*3)*(1 if u<.9 else (1-u)*10);o.location=(max(-1,min(1,x))*sx,max(-1,min(1,y))*sy,z+g*.25);o.scale=(g,g,g*.8)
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
