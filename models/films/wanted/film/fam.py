from street import *
STREETLIGHTS=lights
def light(n,t,loc,dr,en,col,**k):
    l=bpy.data.objects.new(n,bpy.data.lights.new(n,t));l.location=loc;l.rotation_euler=Vector(dr).to_track_quat('-Z','Y').to_euler();l.data.energy=en;l.data.color=col
    for a,b in k.items():setattr(l.data,a,b)
    sc().objects.link(l);l.visible_camera=False;return l
# ================= the family
def nkz(b):
    e=[q for q in rig['bones'] if q['name']=='neck_01'][0]['head'];V_=cv(morph(b,{}));return V_[rig['cubes'][e['cube']] if 'cube' in e else e['mean']].mean(0)[2]
class FishP(Actor):
    def __init__(s,n,body,items,hs,tint,sc_=1.,cut=.030,skint=None):
        z=nkz(body);super().__init__(n,body,items=items,shapes=False,skintint=skint,skin='skin_young_caucasian_female.jpg',bodycut=lambda v:v[:,2]<z-cut);s.init();s.fh=FishHead(s);s.hs=hs;s.sc=sc_;s.xt=s.fh.all
        for m in{m.name:m for o in s.xt for m in o.data.materials}.values():
            b=m.node_tree.nodes['Principled BSDF']
            if m.name.startswith(('fishskin','fin')):
                l=b.inputs['Base Color'].links[0];h=m.node_tree.nodes.new('ShaderNodeHueSaturation');h.inputs['Hue'].default_value,h.inputs['Saturation'].default_value,h.inputs['Value'].default_value=tint;m.node_tree.links.new(l.from_socket,h.inputs['Color']);m.node_tree.links.new(h.outputs[0],b.inputs['Base Color'])
    def put(s,x,y,yaw=0,hip=.575,**k):
        super().put(x,y,yaw,z=hip-s.pz*s.sc,**k);s.arm.matrix_world=s.arm.matrix_world@Matrix.Scale(s.sc,4);s.inv=s.arm.matrix_world.inverted();s.ri=s.inv.to_3x3().normalized()
    def done(s,t=0,say=None,off=0,open=0,gaze=(0,0),flare=0):
        e=0
        if say:
            T=TR[say];i=(t-off)*FPS
            if 0<=i<len(T)-1:e=T[int(i)]['jawOpen']/.22*.95+.40*T[int(i)].get('aa_02',0)+.30*T[int(i)].get('ow_08',0)
        e=min(1.5 if s.sc<.85 or s.sc>.98 else 1.6,max(0,e-.10)**.7*1.6);s.apply();s.fh.pose(open=min(1.5 if s.sc<.85 or s.sc>.98 else 1.6,max(open,e,.05+.05*math.sin(t*2.4))),gaze=gaze,flare=flare+.10*e,t=t,puff=.3+.3*math.sin(t*2.2+1));p=s.fh.H@Vector((0,.01,-.05));K_=Matrix.Translation(p)@Matrix.Scale(s.hs,4)@Matrix.Translation(-p)
        for o in s.xt:o.matrix_world=K_@o.matrix_world
        s.eye=K_@s.fh.H@Vector((0,-.10,.18))
R0_=dict(caucasian=1,african=0,asian=0)
def family():
    mom=FishP('mom',dict(gender=.0,age=.58,muscle=.45,weight=.5,race=R0_),{'toigo_shift_dress':dict(rough=.8,tint=(.55,.95,.95),gain=3.2),'shoes02':{}},.90,(.535,.85,1.15),cut=-.02)
    k1=FishP('k1',dict(gender=.2,age=.24,muscle=.45,weight=.5,race=R0_),{'toigo_fisherman_sweater':dict(rough=.9,tint=(.35,.55,.40),gain=1.2),'toigo_harem_pants':dict(tint=(.4,.4,.5)),'shoes05':{}},.84,(.52,.95,1.1),sc_=.95)
    k2=FishP('k2',dict(gender=.6,age=.1875,muscle=.45,weight=.55,race=R0_),{'male_elegantsuit01':dict(rough=.8,sheen=.2,tint=(.56,.58,.64),gain=1.75),'shoes01':dict(rough=.3,tint=(.3,.25,.22))},.86,(.55,1.0,1.25),sc_=.80)
    return mom,k1,k2
