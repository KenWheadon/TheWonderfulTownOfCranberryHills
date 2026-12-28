import OpenEXR
def load(f):
    F=OpenEXR.File(f); o={}
    for p in F.parts:
        for n,c in p.channels.items(): o[n.replace('ViewLayer.','')]=c.pixels
    return o
