import bpy
def salty(m):
    """adds a crust of white salt that grows with the returned setter"""
    nt=m.node_tree;L=nt.links.new;N=nt.nodes.new;b=nt.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;g=N('ShaderNodeNewGeometry');n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=26;n.inputs['Detail'].default_value=6;n.inputs['Roughness'].default_value=.75;L(g.outputs['Position'],n.inputs['Vector'])
    v=N('ShaderNodeValue');v.outputs[0].default_value=0;a=N('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.42;a.inputs[2].default_value=-.72;L(v.outputs[0],a.inputs[0]);c=N('ShaderNodeMath');c.operation='ADD';L(a.outputs[0],c.inputs[0]);L(n.outputs[0],c.inputs[1]);r=N('ShaderNodeMapRange');r.inputs[1].default_value=0;r.inputs[2].default_value=.07;L(c.outputs[0],r.inputs[0])
    x=N('ShaderNodeMix');x.data_type='RGBA';L(r.outputs[0],x.inputs[0]);L(src,x.inputs[6]);x.inputs[7].default_value=(.84,.83,.80,1);L(x.outputs[2],b.inputs['Base Color']);ro=N('ShaderNodeMix');ro.data_type='FLOAT';L(r.outputs[0],ro.inputs[0]);ro.inputs[2].default_value=b.inputs['Roughness'].default_value;ro.inputs[3].default_value=.9;L(ro.outputs[0],b.inputs['Roughness'])
    def go(k):v.outputs[0].default_value=k
    return go
