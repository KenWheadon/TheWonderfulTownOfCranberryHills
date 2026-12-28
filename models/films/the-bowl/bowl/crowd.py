"""The stands. `python crowd.py` bakes the fans to crowd.blend; people(fr) puts them round the bowl and makes them jump."""
import bpy, math, os, sys, random, numpy as np
from mathutils import Vector, Matrix
HERE=os.path.dirname(os.path.abspath(__file__)); BL=HERE+'/crowd.blend'
sys.path.insert(0,HERE)
def bake(part,of):
    import base, crew as CR, folk as FK, people as PE, rider as RD, props as PR, animals as AN, pcast
    base.fresh(); L=[f'fan{i}' for i in range(14)]+['granny','bro','kicker','seal0','seal1','seal2']+['an_'+a for a in AN.SQUAD]
    for n in L[part::of]:
        if n.startswith('an_'): o=AN.soldier(n[3:]); [setattr(k,'value',0) for k in o.data.shape_keys.key_blocks]; o=PR.join([o],n); o['kind']='animal'
        else:
            h=CR.fan(int(n[3:])) if n.startswith('fan') else FK.granny() if n=='granny' else FK.gymbro() if n=='bro' else pcast.kicker() if n=='kicker' else PE.seal(int(n[4:]),False)
            rg=random.Random(n); hp=h.rig.data.bones['Hips'].head_local; b=h.rig.data.bones['LeftToeBase'].head_local; up=(1,1) if rg.random()<.55 else ((1,0) if rg.random()<.5 else (0,1)); H={}
            for S,sx,u in(('Left',1,up[0]),('Right',-1,up[1])):
                H[S]=dict(at=(sx*rg.uniform(.28,.42),hp.y-.10,hp.z-h.ground+rg.uniform(.90,1.02)),dir=(sx*.15,-.1,1),palm=(0,-1,0),grip=rg.choice((5,68)),pole=(sx,.2,-.3)) if u else dict(at=(sx*.12,hp.y-.27,hp.z-h.ground+.36),dir=(-sx*.8,-.4,.3),palm=(0,.3,-1),grip=40,pole=(sx*.8,.3,-.6))
            d=dict(M=Matrix(),hips=(0,hp.y,hp.z-h.ground-.02),spine=6,feet={S:((sx*.11,b.y,0),0,9) for S,sx in(('Left',1),('Right',-1))},head=(rg.uniform(-18,18),12,rg.uniform(-6,6)),hands=H); RD.Rider(h,lambda t:d).bake([1]); bpy.context.scene.frame_set(1)
            for p in h.parts.values():
                if p.data.shape_keys:
                    p.data.shape_keys.animation_data_clear()
                    for kb in p.data.shape_keys.key_blocks[1:]: kb.value={'smile':.9,'aa':.5,'gape':.5}.get(kb.name,0)
                for m in p.modifiers:
                    if m.type=='SUBSURF': m.levels=m.render_levels=0
            bpy.context.view_layer.update(); keep=[p for q,p in h.parts.items() if q not in('teeth','tongue','eyelashes')]; o=PR.join_uv(keep,n); o['kind']='person'
        nv=len(o.data.vertices)
        if nv>9000: m=o.modifiers.new('d','DECIMATE'); m.ratio=9000/nv; me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data=me
        o.data.name='CROWD_'+n; o.data.use_fake_user=True; print(n,nv,len(o.data.vertices),flush=True)
    bpy.data.libraries.write(BL.replace('.blend',f'{part}.blend'),{m for m in bpy.data.meshes if m.name.startswith('CROWD_')},path_remap='ABSOLUTE',fake_user=True)
def people(fr,fps=24,skip=None,still=False):
    """skip(angle) -> True leaves a gap"""
    import base, bowl as B, glob
    M={}
    for f in sorted(glob.glob(BL.replace('.blend','[0-9].blend'))):
        with bpy.data.libraries.load(f,link=False) as (a,b): b.meshes=[m for m in a.meshes if m.startswith('CROWD_')]
        for m in b.meshes: M[m.name.split('.')[0][6:]]=m
    rg=random.Random(8); hum=[n for n in M if n.startswith('fan')]; an=[n for n in M if n.startswith('an_')]; spec=['granny','bro','kicker','seal0','seal1','seal2']; crate=base.mat('Crate',(.30,.18,.09),.7); bag=[]
    N1,N2=46,42; row1=[None]*N1; row2=[None]*N2
    for i,n in enumerate(an): row1[(i*6+2)%N1]=n
    for i,n in enumerate(spec): row1[(i*7+5)%N1]=n if row1[(i*7+5)%N1] is None else row1[(i*7+5)%N1]
    for row,r,z,off in((row1,9.15,B.ZR+.38,0),(row2,10.65,B.ZR+1.0,.5)):
        for i in range(len(row)):
            if row[i] is None:
                if not bag: bag=hum[:]; rg.shuffle(bag)
                row[i]=bag.pop()
            n=row[i]; th=2*math.pi*(i+off)/len(row)+rg.uniform(-.02,.02)
            if skip and skip(th): continue
            me=M[n]; o=base.link(bpy.data.objects.new(n,me)); zz=z; k=1.
            if n.startswith('an_'):
                top=max(v[2] for v in o.bound_box); k={'an_duck':1.3,'an_rooster':1.2,'an_frog':1.3}.get(n,1.); lift=max(0,1.35-top*k); zz+=lift; ln=min(.36,max(v[1] for v in o.bound_box)*k)
                if lift>.05: c=base.box((-.35,-ln*.9,-lift),(.35,ln*.9,-.0),crate,'crate',.01); c.matrix_world=Matrix.Translation((r*math.cos(th),r*math.sin(th),zz))@Matrix.Rotation(th-math.pi/2+math.pi*0,4,'Z')
                rr=r+.15
            else: rr=r+rg.uniform(-.1,.15)
            o.rotation_euler=(0,0,th-math.pi/2+rg.uniform(-.25,.25)); o.scale=(k,)*3; a,f0,p=rg.uniform(.02,.16)*(0 if n=='granny' else 1),rg.uniform(1.6,2.6),rg.uniform(0,6.3)
            for f in(fr if not still else fr[:1]): t=(f-1)/fps; o.location=(rr*math.cos(th),rr*math.sin(th),zz+a*abs(math.sin(math.pi*f0*t+p))); o.keyframe_insert('location',frame=f)
if __name__=='__main__': bake(int(sys.argv[1]),int(sys.argv[2]))
