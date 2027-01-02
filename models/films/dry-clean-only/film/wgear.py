"""Polished leather shoes, from gear.py of well-well-well (the two names wpig.py needs)"""
RED=(.42,.006,.012)
def nice(col):
    """polished leather, white socks"""
    def make(s,name,meta):
        m=s.surface(name,name,meta); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; tx=p.inputs['Base Color'].links[0].from_socket; bw=N.new('ShaderNodeRGBToBW'); L.new(tx,bw.inputs[0])
        r=N.new('ShaderNodeValToRGB'); L.new(bw.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].color=(*(c*.45 for c in col),1); e[1].position=.05; e[1].color=(*col,1); a=e.new(.16); a.color=(*col,1); b=e.new(.24); b.color=(.86,.85,.82,1)
        L.new(r.outputs[0],p.inputs['Base Color']); q=N.new('ShaderNodeMapRange'); q.inputs[1].default_value=.16; q.inputs[2].default_value=.24; q.inputs[3].default_value=.13; q.inputs[4].default_value=.9; L.new(bw.outputs[0],q.inputs[0])
        for l in list(p.inputs['Roughness'].links): L.remove(l)
        L.new(q.outputs[0],p.inputs['Roughness']); c=N.new('ShaderNodeMapRange'); c.inputs[1].default_value=.16; c.inputs[2].default_value=.24; c.inputs[3].default_value=1.; c.inputs[4].default_value=0.; L.new(bw.outputs[0],c.inputs[0]); L.new(c.outputs[0],p.inputs['Coat Weight']); p.inputs['Coat Roughness'].default_value=.05; return m
    return make
SH='shoes_shoes04'
