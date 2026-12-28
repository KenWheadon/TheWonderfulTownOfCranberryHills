# ---- burning look: ember light in the grooves between the scales, darker skin, glowing eyes
def burnable():
    m=FN.fh.skin;nt=m.node_tree;b=nt.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket
    k=nt.nodes.new('ShaderNodeValue');k.outputs[0].default_value=0
    x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[7].default_value=(.42,.27,.24,1);nt.links.new(k.outputs[0],x.inputs[0]);nt.links.new(src,x.inputs[6]);nt.links.new(x.outputs[2],b.inputs['Base Color'])
    t=[n for n in nt.nodes if n.type=='TEX_IMAGE' and 'fishb' in n.image.name][0];r=nt.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.50;r.inputs[2].default_value=.22;r.inputs[3].default_value=0;r.inputs[4].default_value=3.2;nt.links.new(t.outputs[0],r.inputs[0])
    q=nt.nodes.new('ShaderNodeMath');q.operation='MULTIPLY';nt.links.new(r.outputs[0],q.inputs[0]);nt.links.new(k.outputs[0],q.inputs[1]);nt.links.new(q.outputs[0],b.inputs['Emission Strength']);b.inputs['Emission Color'].default_value=(1,.22,.02,1)
    f=bpy.data.materials['fin'].node_tree.nodes['Principled BSDF'];e=bpy.data.materials['fisheye'].node_tree.nodes['Principled BSDF'];rl_=e.inputs['Base Color'].links[0];bpy.data.materials['fisheye'].node_tree.links.new(rl_.from_socket,e.inputs['Emission Color']);f.inputs['Emission Color'].default_value=(1,.18,.02,1)
    def go(v):k.outputs[0].default_value=v;f.inputs['Emission Strength'].default_value=.35*v;e.inputs['Emission Strength'].default_value=.55*v
    return go
BURN=burnable()
# ---- cigarettes
pap=mat('cigp',color=(.80,.78,.73),rough=.8);filt=noise_mat('cigf',(.62,.36,.13),(.50,.27,.09),300,.8,.1);ashm=noise_mat('ash',(.10,.095,.09),(.26,.25,.24),260,.95,.6);emb=emis(mat('ember',color=(.1,.02,.01),rough=.9),(1,.27,.018),.9);CR=.0053
class Cig:
    def __init__(s):
        s.f=cyl('cf',CR*1.02,0,.026,0,0,filt,14);s.p=cyl('cp',CR,0,1,0,0,pap,14);s.e=cyl('ce',CR*1.0,0,.0045,0,0,emb,14,CR*.93);s.a=cyl('ca',CR*.94,0,.011,0,0,ashm,12,CR*.55);s.ob=[s.f,s.p,s.e,s.a];s.off()
    def off(s):
        for o in s.ob:o.hide_render=True
    def at(s,base,axis,L=.086,ash=1,lit=True,el=1.3):
        q=Matrix.Translation(Vector(base))@Vector(axis).normalized().to_track_quat('Z','Y').to_matrix().to_4x4();T=lambda z:q@Matrix.Translation((0,0,z))
        L=max(L,.030);s.f.matrix_world=q;s.p.matrix_world=T(.026)@Matrix.Diagonal((1,1,L-.026,1));s.e.matrix_world=T(L)@Matrix.Diagonal((1.04,1.04,el,1));s.a.matrix_world=T(L+.0045*el)@Matrix.Diagonal((1,1,max(.05,ash),1))
        s.f.hide_render=s.p.hide_render=False;s.e.hide_render=not lit;s.a.hide_render=not lit or ash<=0;s.tip=q@Vector((0,0,L+.012*ash))
CG=[Cig() for _ in range(19)]
