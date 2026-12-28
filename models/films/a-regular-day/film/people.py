"""People: clothes mixed from MakeHuman pieces, face, hands and body motion."""
import json, bmesh
from base import *
from character import Human, read_pack, to_blender
from motion import Walker, curve
EXP=dict(blink={'eye-left-closure':1,'eye-right-closure':1},squint={'eye-left-slit':.7,'eye-right-slit':.7},smile={'mouth-corner-puller':.9,'eye-left-slit':.35,'eye-right-slit':.35,'mouth-part-later':.2},
 soften={'eyebrows-left-inner-up':.6,'eyebrows-right-inner-up':.6,'eyebrows-left-up':.35,'eyebrows-right-up':.35},shock={'eyebrows-left-up':1,'eyebrows-right-up':1,'eyebrows-left-inner-up':.7,'eyebrows-right-inner-up':.7,'eye-left-opened-up':1,'eye-right-opened-up':1},
 stern={'eyebrows-left-down':.6,'eyebrows-right-down':.6,'mouth-compression':.4},open={'mouth-open':1.0},wide={'mouth-open':1.3,'mouth-parling':.0} ,ah={'mouth-open':.55},oo={'mouth-open':.25,'mouth-compression':.0},ee={'mouth-corner-puller':.35,'mouth-open':.14})
MEN={'old':{'macrodetails/asian-male-young':.35,'macrodetails/asian-male-old':.65,'macrodetails/universal-male-young-averagemuscle-averageweight':.35,'macrodetails/universal-male-old-averagemuscle-averageweight':.65},
 'young':{'macrodetails/asian-male-young':1.,'macrodetails/universal-male-young-averagemuscle-averageweight':1.},
 'stout':{'macrodetails/asian-male-young':.3,'macrodetails/asian-male-old':.7,'macrodetails/universal-male-old-averagemuscle-maxweight':.8,'macrodetails/universal-male-old-averagemuscle-averageweight':.2},
 'thin':{'macrodetails/asian-male-old':1.,'macrodetails/universal-male-old-averagemuscle-minweight':.75,'macrodetails/universal-male-old-averagemuscle-averageweight':.25}}
class Person(Human):
    """wear=[(piece, lowest z, highest z, tint or None, bulge)] ; z is height above the soles"""
    def __init__(s,cfg):
        s.wear=cfg['wear']; c=dict(expression_set='asian',skin='skin_middleage_asian_male.jpg',eye_colour='eyes_darkbrown.png',eyes='eyes_high-poly',eyebrows='eyebrows_eyebrow001',eyelashes='eyelashes_eyelashes01',teeth='teeth_teeth_base',shape=MEN['old'],expressions={k:{a:b for a,b in v.items() if b} for k,v in EXP.items()})
        for k,v in list(c['expressions'].items()): c['expressions'][k]={a:b for a,b in v.items() if os.path.exists(f'{HERE}/mpfb/targets/expression/units/asian/{a}.target.gz')}
        c.update(cfg); super().__init__(c,HERE+'/human',HERE+'/mpfb'); s.hair_tint(cfg.get('hair_col'))
        for o in s.parts.values():
            for m in o.modifiers:
                if m.type=='SUBSURF': m.render_levels=1
        s.eyes_turn()
    def _body(s,hidden):
        hidden=set(hidden); Z=s.P[:,1]*.1-s.ground
        for i,(n,lo,hi,tint,off) in enumerate(s.wear):
            a=s._proxy('outfit',n); ob=s.parts.pop('outfit'); ob.name=f'wear{i}'; s.parts[f'wear{i}']=ob; s.trim(ob,lo,hi); d=a['deleteVerts']; hidden|=set(d[(Z[d]>lo+.02)&(Z[d]<hi-.03)].tolist())
            if tint is not None: s.dye(ob,tint)
            if off:
                n_=len(ob.data.vertices); m=ob.modifiers.new('off','DISPLACE'); m.strength=off; m.mid_level=0; ob.modifiers.move(len(ob.modifiers)-1,0)
        super()._body(hidden)
    def trim(s,ob,lo,hi):
        bm=bmesh.new(); bm.from_mesh(ob.data); z=lambda v:v.co.z-s.ground
        for h,out in((lo,-1),(hi,1)):
            if lo<=0 and out<0 or hi>=9 and out>0: continue
            bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,h+s.ground),plane_no=(0,0,out),clear_outer=True)
        bm.to_mesh(ob.data); bm.free(); ob.data.shade_smooth()
    def dye(s,ob,col):
        t=ob.data.materials[0].node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; src=p.inputs['Base Color'].links[0].from_socket; bw=N.new('ShaderNodeRGBToBW'); L.new(src,bw.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.0; r.inputs[2].default_value=.55; r.inputs[3].default_value=.25; r.inputs[4].default_value=1.1; L.new(bw.outputs[0],r.inputs[0])
        c=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=14; n.inputs['Detail'].default_value=8; L.new(c.outputs['Object'],n.inputs[0]); r2=N.new('ShaderNodeMapRange'); r2.inputs[1].default_value=.3; r2.inputs[2].default_value=.7; r2.inputs[3].default_value=.8; r2.inputs[4].default_value=1.15; L.new(n.outputs[0],r2.inputs[0]); q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; L.new(r.outputs[0],q.inputs[0]); L.new(r2.outputs[0],q.inputs[1])
        mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[6].default_value=(*col,1); L.new(q.outputs[0],mx.inputs[7]); L.new(mx.outputs[2],p.inputs['Base Color'])
        # woven thread
        w=N.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=260; w.bands_direction='DIAGONAL'; L.new(c.outputs['Object'],w.inputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.12; b.inputs['Distance'].default_value=.0008; L.new(w.outputs[1],b.inputs['Height'])
        if p.inputs['Normal'].is_linked: L.new(p.inputs['Normal'].links[0].from_socket,b.inputs['Normal'])
        L.new(b.outputs[0],p.inputs['Normal'])
    def hair_tint(s,col):
        if not col or 'hair' not in s.parts: return
        t=s.parts['hair'].data.materials[0].node_tree; p=t.nodes['Principled BSDF']; src=p.inputs['Base Color'].links[0].from_socket; mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; bw=t.nodes.new('ShaderNodeRGBToBW'); t.links.new(src,bw.inputs[0]); mx.inputs[7].default_value=(*col,1); t.links.new(bw.outputs[0],mx.inputs[6]); t.links.new(mx.outputs[2],p.inputs['Base Color'])
    def eyes_turn(s):
        ob=s.parts['eyes']; me=ob.data; v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); ob.shape_key_add(name='Basis')
        for n,(ax,g) in {'eyes_left':('z',1),'eyes_right':('z',-1),'eyes_down':('x',1),'eyes_up':('x',-1)}.items():
            a=math.radians(24)*g; c,q=math.cos(a),math.sin(a); R=np.array([[c,-q,0],[q,c,0],[0,0,1]]) if ax=='z' else np.array([[1,0,0],[0,c,-q],[0,q,c]]); x=v.copy()
            for sd in(v[:,0]>0,v[:,0]<=0): m=(v[sd].max(0)+v[sd].min(0))/2; x[sd]=(v[sd]-m)@R.T+m
            k=ob.shape_key_add(name=n); k.data.foreach_set('co',x.ravel()); k.value=0
    def on(s,bone,ob):
        """fasten an object (built in rest-pose body space) to a bone"""
        ob.parent=s.rig; ob.parent_type='BONE'; ob.parent_bone=bone; b=s.rig.data.bones[bone]; ob.matrix_parent_inverse=(b.matrix_local@Matrix.Translation((0,b.length,0))).inverted(); return ob
class Actor:
    def __init__(s,person,a,FPS,fr):
        s.p=person; s.a=a; s.fps=FPS; a.setdefault('from',(0,0)); a.setdefault('heading',0); s.w=w=Walker(person.rig,a,person.ground)
        if 'hands' in a: w.hands=a['hands']
        for f in fr:
            t=(f-1)/FPS; g=w.pose(t); x,y,z,h=s.root(t); w.rig.location=(x,y,z-w.ground); w.rig.rotation_euler=(0,0,math.radians(h)); w.rig.keyframe_insert('location',frame=f); w.rig.keyframe_insert('rotation_euler',frame=f)
            for pb in w.rig.pose.bones: pb.keyframe_insert('rotation_quaternion',frame=f)
            w.rig.pose.bones['Hips'].keyframe_insert('location',frame=f)
        s.face(fr)
    def root(s,t):
        a=s.a
        if 'root' in a: return a['root'](t)
        h=math.radians(a['heading']); d=s.w.s(t); return a['from'][0]+math.sin(h)*d,a['from'][1]-math.cos(h)*d,a.get('z',0),a['heading']
    def face(s,fr):
        a=s.a
        for ob in s.p.parts.values():
            if not ob.data.shape_keys: continue
            for kb in ob.data.shape_keys.key_blocks[1:]:
                for f in fr:
                    t=(f-1)/s.fps
                    if kb.name=='blink' and 'blink' not in a.get('face',{}): v=max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])]); v=min(1,max(0,v)*1.4)
                    else: v=a.get('face',{}).get(kb.name,0); v=curve(v,t) if isinstance(v,(list,tuple)) else v(t) if callable(v) else v
                    kb.value=v; kb.keyframe_insert('value',frame=f)
KIM,TROU='outfit_mindfront_kimono','outfit_male_casualsuit04'
INDIGO=(.045,.07,.17)
CAST={
 'chef':dict(wear=[(TROU,0,.99,(.05,.055,.075),.006),(KIM,.72,9,INDIGO,.004)],shoes='shoes_shoes05',hair='hair_rehmanpolanski_hair_bun_brown',hair_col=(.35,.35,.37),shape=MEN['old']),
 'mailman':dict(wear=[('outfit_male_casualsuit01',0,.97,(.03,.045,.11),0),('outfit_male_casualsuit01',.95,9,(.16,.30,.55),0)],shoes='shoes_shoes02',hair='hair_short04',shape=MEN['young'],skin='skin_young_asian_male.jpg'),
 'fish':dict(wear=[(KIM,0,9,(.10,.22,.24),0)],shoes='shoes_shoes05',hair='hair_short02',shape=MEN['stout']),
 'veg':dict(wear=[(KIM,0,9,(.35,.16,.05),0)],shoes='shoes_shoes05',hair='hair_ponytail01',hair_col=(.7,.7,.7),shape=MEN['thin'],skin='skin_old_asian_male.jpg'),
 'pots':dict(wear=[(KIM,0,9,(.20,.05,.06),0)],shoes='shoes_shoes05',hair='hair_short01',shape=MEN['old'])}

# ------------------------------------------------ the sushi master, shared with the fight short
def shared_chef():
    """the same chef as in the fight short (chefkit.py is that film's people.py), with this film's expressions"""
    import chefkit; chefkit.EX=dict({k:{a:b for a,b in v.items() if os.path.exists(f'{HERE}/mpfb/targets/expression/units/asian/{a}.target.gz')} for k,v in EXP.items()},talk={'mouth-open':.45,'mouth-part-later':.2})
    p=chefkit.chef(); p.on=Person.on.__get__(p); Person.eyes_turn(p); return p
