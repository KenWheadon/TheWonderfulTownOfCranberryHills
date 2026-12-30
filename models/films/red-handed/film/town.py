"""The street in Cranberry Hills: shop fronts on both sides of a road that can run downhill (towards +X), rugs, the lid, dust."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, noise
import base, sets, lrset as LS, street as ST, bike as BK
from base import mat, mesh, box, boxes, lathe, tube, empty, texmat, link
from setpieces import text
V=Vector; pi=math.pi; YS=4.9; YK=1.9; YN=-4.6
SH=['RUG EXCHANGE','SOLE MATES','HATS AND LIDS','SANDWICHES','CLOCKS','PIANO LESSONS','DUCK LAUNDRY','BUTTONS','SOUP','GOOD FENCES']
WALL=[(.62,.20,.13),(.80,.66,.42),(.36,.52,.50),(.78,.42,.30),(.70,.70,.62),(.30,.40,.55),(.72,.55,.62),(.52,.58,.36)]
AWN=[(.70,.04,.03),(.04,.30,.32),(.86,.56,.06),(.10,.22,.45),(.12,.36,.14)]
def town(x0,x1,k=0.,names=None,near=True,seed=2,mid=0.,props=True,ends=True,cars=(),hue=0):
    """k: how far the road falls for every metre along +X. names: shop signs from the middle outwards, first one centred on x=mid"""
    R=random.Random(seed); z=lambda x:-k*x
    asph=texmat('Asphalt','worn_asphalt',3.0,(1.08,1.05,1.0)); walk=texmat('Walk','concrete_pavement_02',2.4,(1.12,1.08,1.02)); kerb=texmat('Kerb','brushed_concrete',2,(1.7,1.6,1.45)); white=mat('Paint',(.76,.75,.70),.7)
    cream=mat('Cream',(.80,.75,.64),.6); win=mat('Pane',(.045,.065,.085),.06,Specular_IOR_Level=.9); gold=mat('GoldT',(1,.82,.45),.4,emit=.8); gold.cycles.emission_sampling='NONE'; warm=mat('Warm',(.95,.70,.36),.6,emit=.55); warm.cycles.emission_sampling='NONE'
    def strip(y0,y1,h,m,a=x0-90,b=x1+160,n=1): mesh('strip',[(a,y0,z(a)+h),(b,y0,z(b)+h),(b,y1,z(b)+h),(a,y1,z(a)+h)],[(0,1,2,3)],m,False)
    def step(y,h,m,s,a=x0-90,b=x1+160): f=[(0,1,2,3)] if s>0 else [(3,2,1,0)]; mesh('step',[(a,y,z(a)-.1),(b,y,z(b)-.1),(b,y,z(b)+h),(a,y,z(a)+h)],f,m,False)
    strip(YN-.1,YK,0,asph); strip(YK,YK+.17,.13,kerb); step(YK,.13,kerb,1); strip(YK+.17,YS+.2,.128,walk); strip(YN-.17,YN,.13,kerb); step(YN,.13,kerb,-1); strip(YN-3.2,YN-.17,.128,walk)
    for i in range(int(x0/3)-12,int(x1/3)+30): a,b=i*3.,i*3.+1.6; mesh('dash',[(a,-1.42,z(a)+.004),(b,-1.42,z(b)+.004),(b,-1.30,z(b)+.004),(a,-1.30,z(a)+.004)],[(0,1,2,3)],white,False)
    cols=[mat(f'Wall{i}',c,.85) for i,c in enumerate(WALL)]; brick=texmat('Brick','red_brick',2.2,(1.0,.92,.86)); cols[0]=brick; trims=[mat(f'Trim{i}',c,.45) for i,c in enumerate([(.03,.16,.17),(.30,.03,.035),(.05,.10,.22),(.09,.20,.08),(.16,.08,.04)])]; aw=[mat(f'Awn{i}',c,.7) for i,c in enumerate(AWN)]; awW=mat('AwnW',(.88,.85,.78),.7)
    inn=[]
    for i_,c in enumerate([(.30,.24,.16),(.22,.25,.25),(.33,.22,.18)]): m=mat(f'Inside{i_}',c,.12,Specular_IOR_Level=.8,emit=.32); m.cycles.emission_sampling='NONE'; inn.append(m)
    def shop(xm,w,name,s,i):
        """one building; s=+1 far side (front faces -Y), -1 near side"""
        e=empty('shop',(xm,YS if s>0 else YN-3.1,z(xm)+.12),0 if s>0 else 180); H=R.choice((6.6,7.4,8.6,9.4)); W=w/2-.02; wall=cols[(i*3+1+hue)%8] if name!='RUG EXCHANGE' else brick; tr=trims[(i+hue)%5] if name!='RUG EXCHANGE' else trims[1]; mxs=[]; M=[wall,tr,cream,win,warm,inn[i%3]]; it=[((-W,.05,-4),(W,5,H),0),((-W-.04,-.14,H),(W+.04,.5,H+.24),2),((-W+.02,-.16,2.95),(W-.02,.2,3.62),1),((-W,-.06,-3),(W,.1,.55),1),((-W+.05,-.10,-3),(W-.05,.02,.09),2)]
        for x in(-W+.1,-.62,.62,W-.1): it.append(((x-.10,-.10,-.5),(x+.10,.12,2.95),1))
        for sd,(a,b) in enumerate(((-W+.2,-.72),(.72,W-.2))):
            it+=[((a,.045,.55),(b,.06,2.95),5),((a,.0,.55),(b,.045,.62),2),((a,-.01,2.30),(b,.05,2.36),1)]; mxs.append((a,b))
        it+=[((-.52,.02,.0),(.52,.05,2.95),3),((-.46,.0,.08),(.46,.03,.6),1),((-.52,-.0,2.2),(.52,.05,2.28),1)]
        n=max(2,int(w/1.9)); q=2*W/n
        for lv in np.arange(4.35,H-1.7,2.55):
            for j in range(n): x=-W+(j+.5)*q; it+=[((x-.52,-.05,lv),(x+.52,.08,lv+1.75),2),((x-.43,-.06,lv+.09),(x+.43,-.03,lv+1.66),3),((x-.43,-.075,lv+.86),(x+.43,-.04,lv+.92),2),((x-.62,-.14,lv-.10),(x+.62,.06,lv),2)]
        boxes(it,M,'shopfront',0,e)
        for a,b in mxs: goods(name,a,b,e,R)
        fs=min(.44,(2*W-.5)/(len(name)*.72)); t=text(name,(0,-.185,3.28),fs,gold); t.parent=e
        if i%2==1:      # a striped awning
            a=aw[i%5]; P=[];F=[];mi=[]; N=int(2*W/.34)
            for j in range(N): u,v_=-W+2*W*j/N,-W+2*W*(j+1)/N; b=len(P); P+=[(u,-.15,2.92),(v_,-.15,2.92),(v_,-1.05,2.42),(u,-1.05,2.42),(v_,-1.05,2.22),(u,-1.05,2.22)]; F+=[(b,b+3,b+2,b+1),(b+3,b+5,b+4,b+2)]; mi+=[j%2]*2
            o=mesh('awning',P,F,None,False,e); o.data.materials.append(a); o.data.materials.append(awW); o.data.polygons.foreach_set('material_index',mi)
        return e
    names=names or SH; 
    def row(s):
        x=mid; i=0; w=6.6; shop(mid,w,names[0] if s>0 else 'TEA',s,0); a=mid+w/2; b=mid-w/2; q=names[1:]+SH*6
        if s<0: q=q[3:]
        k_=0
        while a<x1+(26 if ends else 0): w=R.uniform(5,6.6); shop(a+w/2,w,q[k_],s,k_+1); a+=w; k_+=1
        while b>x0-(26 if ends else 0): w=R.uniform(5,6.6); shop(b-w/2,w,q[k_],s,k_+1); b-=w; k_+=1
    row(1); 
    if near: row(-1)
    if props:
        lamp=LS.lamp()[0]; bn=LS.bin_()[0]; pl=LS.planter()[0]; hy=LS.hydrant()[0]
        for o in(lamp,bn,pl,hy): o.hide_render=True
        def at(o,x,y,t=0): c=link(bpy.data.objects.new('prop',o.data)); c.location=(x,y,z(x)+.128); c.rotation_euler=(0,0,math.radians(t))
        x=x0-20-(x0-20)%9+mid+4.4
        while x<x1+40:
            at(lamp,x,2.35); at(bn,x+1.0,2.5); at(pl,x+4.2,YS-.55); at(pl,x-2.6,YS-.55)
            if near: at(lamp,x+4.5,YN-.6)
            x+=9
    # green hills and sky behind it all
    g=sets.haze('HillT',(.10,.20,.07),.30); g2=sets.haze('HillT2',(.12,.20,.13),.55)
    for r0,h,m,s in((190,22,g,5),(300,46,g2,8)): sets.ridge(r0,h,m,s); o=[q for q in bpy.data.objects if q.name.startswith('ridge')][-1]; o.location=(0,0,z(60)*1.1) if k else (0,0,0)
def goods(name,a,b,e,R):
    """what the shop sells, in its window; all flat against the back"""
    P=lambda n,c,r=.5,**k:bpy.data.materials.get(n) or mat(n,c,r,**k); wh=P('GWhite',(.86,.84,.78)); dk=P('GDark',(.03,.03,.035)); wd=P('GWood',(.30,.15,.06)); cs=[P(f'G{i}',c) for i,c in enumerate([(.62,.05,.04),(.05,.22,.42),(.80,.50,.05),(.08,.32,.18),(.75,.62,.42)])]; w=b-a; n=max(2,int(w/.62)); q=w/n; it=[]; ms=[wh,dk,wd]+cs+[P('GGold',(.85,.55,.14)),P('GCurt',(.42,.03,.06)),P('GCheese',(.92,.66,.16))]
    disc=lambda x,z,r,m,y=-.005:setattr(lathe([(0,0),(r,0),(r,.025),(0,.025)],m,28,'d',e),'matrix_local',Matrix.Translation((x,y+.03,z))@Matrix.Rotation(pi/2,4,'X'))
    for j in range(n):
        x=a+(j+.5)*q; k=R.randrange(5)
        if name=='CLOCKS':
            for z in(1.05,1.80): z+=R.uniform(-.08,.08); r=R.uniform(.17,.25); disc(x,z,r,ms[2+R.randrange(6)],.0); disc(x,z,r*.84,wh,-.012); h=R.uniform(0,6.28); it+=[((x-.012,-.045,z-.01),(x+.012,-.036,z+r*.62),1),((x-.01,-.045,z-.012),(x+r*.5,-.036,z+.012),1)]
        elif name=='HATS AND LIDS':
            for z in(.70,1.42): it+=[((x-.20,-.03,z),(x+.20,.04,z+.03),3+k),((x-.12,-.03,z+.03),(x+.12,.04,z+.24),3+k),((x-.122,-.034,z+.04),(x+.122,.04,z+.08),1)]; k=(k+2)%5
        elif name=='RUG EXCHANGE': m=ST.rug_mat(*(('teal',ST.TEAL,3) if j%2 else ('persian',ST.PERSIAN,7))); o=mesh('hang',[(x-.25,-.01,.8),(x+.25,-.01,.8),(x+.25,-.01,2.25),(x-.25,-.01,2.25)],[(0,1,2,3)],m,False,e); u=o.data.uv_layers.new(); [setattr(l,'uv',c) for l,c in zip(u.data,((0,0),(0,1),(1,1),(1,0)))]
        elif name=='GRAND HOTEL':
            it+=[((x-q*.5,-.03,.62),(x-q*.5+q*.34,.04,2.9),9),((x+q*.5-q*.34,-.03,.62),(x+q*.5,.04,2.9),9),((x-.07,-.03,1.0),(x+.07,.04,1.05),8),((x-.02,-.03,1.05),(x+.02,.04,1.35),8),((x-.12,-.03,1.35),(x+.12,.04,1.62),0)]
        elif name=="TONY'S PIZZA":
            for z in(1.02,1.78): r=.27; disc(x,z,r,ms[7],.0); disc(x,z,r*.86,ms[3],-.010); disc(x,z,r*.80,ms[10],-.018); [disc(x+dx*r*.45,z+dz*r*.45,r*.15,ms[3],-.026) for dx,dz in((-1,.4),(.9,.8),(.2,-.9),(-.4,-.6),(.1,.2),(1.0,-.3))]
        elif name in('SANDWICHES','SOUP','TEA'):
            for z in(.62,1.30): it+=[((x-.20,-.03,z),(x+.20,.04,z+.07),7),((x-.21,-.035,z+.07),(x+.21,.04,z+.10),6),((x-.21,-.035,z+.10),(x+.21,.04,z+.13),3),((x-.19,-.03,z+.13),(x+.19,.04,z+.21),7)] if name=='SANDWICHES' else [((x-.13,-.03,z),(x+.13,.04,z+.30),3+k),((x-.132,-.034,z+.08),(x+.132,.04,z+.22),0)]
        elif name=='BUTTONS':
            for z in(1.0,1.62,2.05): r=R.uniform(.10,.19); disc(x+R.uniform(-.1,.1),z,r,ms[3+R.randrange(5)]); [disc(x+dx*r*.3,z+dz*r*.3,r*.10,dk,-.034) for dx in(-1,1) for dz in(-1,1)] if 0 else None
        elif name=='PIANO LESSONS': it+=[((x-q*.5,-.03,.95),(x+q*.5,.04,1.12),0)]+[((x-q*.5+i_*q/5+.02,-.036,1.01),(x-q*.5+i_*q/5+.06,.04,1.12),1) for i_ in range(5)]+[((x-q*.5,-.02,1.12),(x+q*.5,.04,1.7),1)]
        else:
            for z in(.62,1.02,1.42): it+=[((x-.18,-.03,z),(x+.18,.04,z+R.uniform(.18,.32)),3+R.randrange(5)),((x-.10,-.035,z+.05),(x+.10,.04,z+.12),0)]
    if it: boxes(it,ms,'goods',0,e)
def hedge_end(): pass
# ---------------------------------------------------------------- rugs
def slab(L,W,T,cols,name,seed,sag=.0,fr=.05,layers=1):
    """a folded rug, thick and soft: length along Y, width along X, bottom at z=0"""
    nx,ny=16,30; P=[];UV=[]; r=random.Random(seed)
    for sd in(1,-1):
        for j in range(ny+1):
            for i in range(nx+1):
                u=2*i/nx-1; v=2*j/ny-1; e=(max(0,1-abs(u)**9)*max(0,1-abs(v)**14))**.42; x=u*W/2; y=v*L/2; w=.010*noise.noise(V((x*5,y*4,seed)))+.006*noise.noise(V((x*14,y*11,seed+3))); d=-sag*(max(0,abs(u)-.55)/.45)**2-sag*.8*(max(0,abs(v)-.7)/.3)**2; P.append((x+.012*noise.noise(V((y*6,seed,1))),y+.012*noise.noise(V((x*6,seed,2))),T/2+sd*T/2*e+w+d)); UV.append((j/ny,i/nx))
    b=(nx+1)*(ny+1); F=[]
    for j in range(ny):
        for i in range(nx): q=(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i); F.append(q); F.append(tuple(b+a for a in q[::-1]))
    o=mesh('rugslab',P,F,ST.rug_mat(name,cols,seed),True); u=o.data.uv_layers.new()
    for l,lp in zip(u.data,o.data.loops): l.uv=UV[lp.vertex_index]
    if fr:
        fm=bpy.data.materials.get('Fringe') or mat('Fringe',(.72,.62,.44),.9); Q=[];G=[]
        for s in(-1,1):
            for k in range(int(W/.011)):
                x=-W/2+.01+k*.011; h=T*.5+r.uniform(-.3,.3)*T-sag*.8-sag*(max(0,abs(2*x/W)-.55)/.45)**2; b=len(Q); d=r.gauss(0,.006); l=r.uniform(.8,1.15)*fr; Q+=[(x-.0028,s*(L/2-.012),h),(x+.0028,s*(L/2-.012),h),(x+.0028+d,s*(L/2+l*.8),h-l*.55),(x-.0028+d,s*(L/2+l*.8),h-l*.55)]; G.append((b,b+1,b+2,b+3))
        f=mesh('fringe',Q,G,fm,False); f.parent=o
    e=empty('slab'); e.rotation_mode='QUATERNION'; o.parent=e; return e
def yanked(rest,t0,hand,cols,name,seed,fr,FPS,L=1.6,W=1.0,z0=.012,lag=0.):
    """a rug lying at rest=(x,y) that is grabbed by its +X edge at t0 and flies after the hand"""
    nx,ny=44,16; U=np.array([(i/nx,j/ny) for i in range(nx+1) for j in range(ny+1)]); s=U[:,0]*L; v=U[:,1]-.5
    F=[(i*(ny+1)+j,(i+1)*(ny+1)+j,(i+1)*(ny+1)+j+1,i*(ny+1)+j+1) for i in range(nx) for j in range(ny)]
    def at(t):
        x=rest[0]+L/2-s; y=rest[1]+v*W; z=np.full_like(x,z0)+.004*np.sin(x*9+y*7)
        if t>t0+lag:
            H=np.array(hand(t-lag)); u=t-t0-lag; k=min(1,u/.10); g=np.exp(-s*1.6)*(1-.0*u); nar=1-.62*k*np.exp(-s*2.2)
            lift=np.clip(u*3.2-s*.35,0,1); lift=lift*lift*(3-2*lift); wave=.13*lift*np.sin(s*7.5-u*26)*np.minimum(1,s*1.6)
            hx=H[0]-s*(.96-.05*lift); hz=(H[2]-z0)*(lift*(1-.38*s/L)+(1-lift)*np.exp(-s*3.0)*k)+z0+wave
            hy=H[1]+(v*W)*nar+(rest[1]-H[1])*(1-np.exp(-s*1.2))*np.exp(-u*3.)+.05*lift*np.sin(s*4-u*15)*(s/L)
            x=hx*k+x*(1-k); y=hy*k+y*(1-k); z=np.maximum(z0,hz)*k+z*(1-k)
        return np.stack([x,y,z],1)
    me=bpy.data.meshes.new('yank'); me.from_pydata(at(-9).tolist(),[],F); u=me.uv_layers.new()
    for l,lp in zip(u.data,me.loops): l.uv=tuple(U[lp.vertex_index])
    me.shade_smooth(); me.materials.append(ST.rug_mat(name,cols,seed)); o=link(bpy.data.objects.new('yank',me)); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.014; q.offset=1; ST.baked(o,fr,lambda f:at((f-1)/FPS)); return o
def puffs(fr,FPS,src,n=26,seed=1,col=(.80,.74,.66),size=.16,life=.55,rise=.35,drift=(0,0,0),op=.30):
    """soft balls of dust: src(i,n) -> (birth second, place) """
    m=mat('Dust',col,1.); t=m.node_tree; N,Lk=t.nodes,t.links; p=N['Principled BSDF']; lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=.75; mr.inputs[3].default_value=op; mr.inputs[4].default_value=0.; Lk.new(lw.outputs['Facing'],mr.inputs[0]); Lk.new(mr.outputs[0],p.inputs['Alpha']); R=random.Random(seed)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1,location=(0,0,-50)); b=bpy.context.object; b.data.materials.append(m); b.data.shade_smooth(); b.hide_render=True
    for i in range(n):
        t0,at=src(i,n); d=V((R.gauss(0,.35),R.gauss(0,.35),R.uniform(.3,1)*rise))+V(drift); s=size*R.uniform(.5,1.2); o=link(bpy.data.objects.new('puff',b.data)); o.visible_shadow=False
        for f in fr:
            u=((f-1)/FPS-t0)/life; on=0<u<1; o.hide_render=not on; o.keyframe_insert('hide_render',frame=f)
            if on: o.location=V(at)+d*u*life*(2-u); o.scale=(s*(.35+u)*(1-u**3)+1e-4,)*3; o.keyframe_insert('location',frame=f); o.keyframe_insert('scale',frame=f)
