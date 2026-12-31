"""beanlady.py : Bean Can Woman (Not Beans, Bean Can Woman) for ink. She stands in her own can and has never seen a bean. The body is Not Beans' cast3.beanlady(), the can is new: one tone and big letters."""
import math
import base,park as PK
from park import Tr,m,words,root,ball
pi=math.pi; RC,HC=.315,.86
def beanlady():
    import noise as NO, folk as FO
    h=NO.man('caucasian',.45,'average','skin_middleage_caucasian_female.jpg','hair_toigo_blunt_bob_with_bangs','outfit_mindfront_kimono',(.86,.84,.80),'eyes_green.png','eyebrows_eyebrow001',{'nose/nose-scale-depth-decr':.2},{'mouth-corner-puller':.1},fem=True); FO.grey_hair(h,(.30,.075,.022),(.42,.12,.04),.5)
    zc=h.rig.data.bones['Hips'].head_local.z
    for n,o in h.parts.items():
        ix=[v.index for v in o.data.vertices if v.co.z<zc-.03]
        if not ix: continue
        if len(ix)==len(o.data.vertices): o.hide_render=True; continue
        g=o.vertex_groups.new(name='low'); g.add(ix,1,'REPLACE'); k=o.modifiers.new('low','MASK'); k.vertex_group='low'; k.invert_vertex_group=True; o.modifiers.move(len(o.modifiers)-1,0)
    return h
def bigcan(at,yaw=0,seed=1,lid=None,k=1.):
    """lid: None is no lid, 0 is shut, more is how far it has flown up"""
    import random
    g=root('can_r',Tr((*at,0))@PK.Rz(yaw)@PK.Matrix.Scale(k,4)); r=RC; base.lathe([(0,.01),(r,.0),(r+.012,.015),(r,.035),(r,HC-.03),(r+.012,HC-.012),(r,HC),(r-.02,HC),(r-.02,HC-.05),(0,HC-.05)],m('PkS'),60,'can_big',g,False); base.lathe([(r+.002,.10),(r+.004,.105),(r+.004,HC-.105),(r+.002,HC-.10)],m('ShR'),60,'can_lab',g,False); words('BEANS',(0,-r-.012,HC*.66),.17,'LtW',parent=g)
    if lid is not None: o=base.lathe([(0,0),(r-.01,0),(r+.014,.012),(r+.014,.030),(r-.02,.034),(r-.05,.022),(0,.022)],m('PkS'),60,'can_lid',g,False); o.matrix_basis=Tr((.22*bool(lid),.05*bool(lid),HC+lid))@PK.Rx(-24*bool(lid))@PK.Ry(38*bool(lid))
    if lid==0: return g
    q=random.Random(seed)
    for i in range(70): a=q.uniform(0,6.283); d=q.uniform(.15,r-.04); ball((d*math.cos(a),d*math.sin(a),HC-.035+q.uniform(0,.03)),(.050,.034,.034),'ShR','can_bean',g,10)
    return g
