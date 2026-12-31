"""Who is on board. s Sushi Man, a the flight attendant, b the businessman from the diner, c the captain, t the trucker who sleeps,
g the gym guy, f the foodie, m Nana. n is Granny, at home on her balcony."""
import bpy, os, math, numpy as np
from mathutils import Vector, Matrix
import people as PE, crowd as CR, uniform as U, folk as FO, cust as CU, birds as B, air as A
from people import mat, prim, link, fabric, cloth
V=Vector; HERE=os.path.dirname(os.path.abspath(__file__))
def chef():
    d=os.path.join(HERE,'mpfb/targets/expression/units/asian'); EX={k:{a:b for a,b in v.items() if os.path.exists(f'{d}/{a}.target.gz')} for k,v in {**CR.EX,'talk':{'mouth-open':.45,'mouth-part-later':.2}}.items()}; f=PE.Person.__init__
    def init(s,cfg): cfg['expressions']=EX; f(s,cfg)
    PE.Person.__init__=init
    try: h=PE.chef()
    finally: PE.Person.__init__=f
    h.TALL=1.; return h
def soot(h,k=.8):
    """he has been too close to an airliner"""
    for n,ob in h.parts.items():
        for m in ob.data.materials:
            if not m or not m.use_nodes or m.get('soot') or 'Principled BSDF' not in m.node_tree.nodes or n in('eyes','teeth'): continue
            w=m.name.startswith('Linen'); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; i=p.inputs['Base Color']; src=i.links[0].from_socket if i.links else None; q=N.new('ShaderNodeTexNoise'); c=N.new('ShaderNodeTexCoord'); L.new(c.outputs['Generated'],q.inputs[0]); q.inputs['Scale'].default_value=5; q.inputs['Detail'].default_value=5; r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.44 if w else .49; r.inputs[2].default_value=.62 if w else .57; r.inputs[3].default_value=k*.06; r.inputs[4].default_value=k*.8 if w else k; L.new(q.outputs[0],r.inputs[0]); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(r.outputs[0],x.inputs[0]); x.inputs[7].default_value=(.030,.030,.032,1)
            if src: L.new(src,x.inputs[6])
            else: x.inputs[6].default_value=i.default_value
            L.new(x.outputs[2],i); m['soot']=1
def business():
    h=CU.MAKE['b'](); o=h.parts['bib']; g=B.gingham(.021,'rest'); o.data.materials.clear(); o.data.materials.append(g); return h
def trucker():
    h=CU.MAKE['t']()
    if 'cap' in h.parts: bpy.data.objects.remove(h.parts.pop('cap'))
    sk=h.sk; e=h.eye; h.rigid('Head',[B.sleepmask(V((0,sk['y'],e.z)),sk['w']+.006,sk['y']-sk['f']+.004,.075)],'mask'); nz=h.rig.data.bones['Neck'].head_local; h.rigid('Neck',[B.neckpillow(V((0,nz.y-.005,nz.z+.055)),.075,.050)],'pillow'); return h
def captain():
    h=U.man('caucasian',.6,'average','skin_middleage_caucasian_male.jpg','hair_short02','outfit_male_elegantsuit01',(.020,.032,.085),'eyes_blue.png','eyebrows_eyebrow008',{'chin/chin-prominent-incr':.5,'head/head-square':.4},{'mouth-corner-puller':.15}); FO.grey_hair(h,(.10,.10,.10),(.62,.61,.59),.5); U.cap(h,(.020,.032,.085),band=(.012,.012,.016)); CU.tache(h,(.42,.41,.39))
    G=h.garments['outfit_male_elegantsuit01'][0]; g=B.GOLD(); L=[]; z=h.rig.data.bones['Spine2'].head_local.z+.10
    y=float(G[(np.abs(G[:,2]-z)<.03)&(np.abs(G[:,0]-.09)<.03)][:,1].min()); L+=[prim('box',V((.09+sx*.028,y-.008,z)),(.05,.006,.014),g,(0,sx*-.25,0),.002) for sx in(-1,1)]+[prim('sph',V((.09,y-.012,z)),(.026,.012,.026),g,bevel=0)]; h.rigid('Spine2',L,'wings'); return h
def attendant():
    h=U.man('caucasian',.2,'average','skin_young_caucasian_female.jpg','hair_rehmanpolanski_hair_bun_brown','outfit_female_elegantsuit01',(.030,.045,.16),'eyes_green.png','eyebrows_eyebrow004',{'head/head-oval':.4},{'mouth-corner-puller':.35},fem=True); sk=h.sk
    h.rigid('Head',[B.pillbox(V((0,sk['y']+.012,sk['top']-.012)),.068,.050,B.RED(),B.GOLD(),(-.14,.14))],'hat'); n=h.rig.data.bones['Neck'].head_local; h.rigid('Neck',[B.scarf(V((0,n.y-.012,n.z+.030)),.066,.070,.019,B.RED()),prim('box',V((.045,n.y-.10,n.z-.005)),(.045,.012,.085),B.RED(),(.25,.5,0),.004)],'scarf'); return h
MAKE=dict(s=chef,b=business,t=trucker,c=captain,a=attendant,g=U.gym,f=U.shopper,m=lambda:CU.MAKE['n'](),n=FO.granny)
