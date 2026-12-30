"""rh.py : what RED-HANDED needs on top of the street: a crossing with its light, a colour chart, handprints, rugs that are carried, rolled, pulled and arrested, handcuffs, the emergency bag, sauce.
Things that move take do=[thing(...)] in shots.py; each returns a function of R (film.py): R.fr pictures, R.T(f) seconds, R.key, R.hide, R.A people."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix, Quaternion
from mathutils.bvhtree import BVHTree
import base, street as ST, lrset as LS, rugs as RG, setpieces as SP, noise as NO, opinion as O
from base import mat, box, boxes, mesh, lathe, tube, empty, link
from motion import smooth, curve
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x); WK=.128; HERE=os.path.dirname(os.path.abspath(__file__)); GEN=HERE+'/gen/'
ORANGE=(.90,.17,.0); RED=(.58,.0,.004)
def M_(n,*a,**k): return bpy.data.materials.get(n) or mat(n,*a,**k)
F=lambda s,w='ExtraBold':__import__('PIL.ImageFont',fromlist=['x']).truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
def picture(name,w,h,draw,mode='RGB',bg=(255,255,255)):
    p=f'{GEN}rh_{name}.png'
    if not os.path.exists(p):
        from PIL import Image,ImageDraw; im=Image.new(mode,(w,h),bg); draw(im,ImageDraw.Draw(im)); im.save(p+f'.{os.getpid()}.png'); os.replace(p+f'.{os.getpid()}.png',p)
    return p
def hand(d,cx,cy,s,fill,spread=1.,grow=0.):
    """an open hand, s = its height in pixels, thumb on the right"""
    w=s*.105*(1+grow); base_=(cx,cy+s*.18); d.rounded_rectangle((cx-s*.215,cy-s*.06,cx+s*.205,cy+s*.42),s*.13,fill=fill)
    for x,a,l in((-.165,-13,.40),(-.055,-4,.47),(.055,4,.45),(.158,13,.36)):
        a=math.radians(a*spread); x0,y0=cx+x*s,cy+s*.05; x1,y1=x0+sin(a)*l*s,y0-cos(a)*l*s; d.line((x0,y0,x1,y1),fill=fill,width=int(w)); r=w/2; [d.ellipse((X-r,Y-r,X+r,Y+r),fill=fill) for X,Y in((x0,y0),(x1,y1))]
    w*=1.12; x0,y0,x1,y1=cx+s*.13,cy+s*.27,cx+s*.34,cy+s*.02; xm,ym=cx+s*.255,cy+s*.20; d.line((x0,y0,xm,ym,x1,y1),fill=fill,width=int(w),joint='curve'); [d.ellipse((X-w/2,Y-w/2,X+w/2,Y+w/2),fill=fill) for X,Y in((x0,y0),(xm,ym),(x1,y1))]
def imat(name,path,rough=.5,emit=0.,alpha=False):
    m=bpy.data.materials.get(name)
    if m: return m
    m=mat(name,(1,1,1),rough); t=m.node_tree; p=t.nodes['Principled BSDF']; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(path,check_existing=True); t.links.new(i.outputs[0],p.inputs['Base Color'])
    if emit: t.links.new(i.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=emit; m.cycles.emission_sampling='NONE'
    if alpha: t.links.new(i.outputs[1],p.inputs['Alpha'])
    return m
def board(name,w,h,m,nx=1,ny=1,parent=None):
    """a picture standing up, facing -Y, its middle at the origin"""
    P=[(-w/2+w*i/nx,0,-h/2+h*j/ny) for j in range(ny+1) for i in range(nx+1)]; Fc=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]; o=mesh(name,P,Fc,m,False,parent); u=o.data.uv_layers.new()
    for l,lp in zip(u.data,o.data.loops): k=lp.vertex_index; l.uv=((k%(nx+1))/nx,(k//(nx+1))/ny)
    return o
# ------------------------------------------------------------------ the crossing
def crossing(x0=-1.7,x1=1.7):
    w=M_('PaintX',(.80,.79,.75),.65)
    for i in range(6): y=-4.15+i*1.02; mesh('bar',[(x0,y,.007),(x1,y,.007),(x1,y+.52,.007),(x0,y+.52,.007)],[(0,1,2,3)],w,False)
def led(kind):
    def dr(im,d):
        from PIL import Image,ImageDraw,ImageFilter
        W=im.size[0]; g=Image.new('RGB',im.size,(0,0,0)); e=ImageDraw.Draw(g); c=(255,8,2) if kind=='hand' else (235,245,255)
        if kind=='hand': hand(e,W*.485,W*.50,W*.80,c)
        else:
            q=W/100; e.ellipse((44*q,10*q,60*q,26*q),fill=c); ln=lambda *p,w=11:(e.line([v*q for v in p],fill=c,width=int(w*q),joint='curve'),[e.ellipse(((p[i]-w/2)*q,(p[i+1]-w/2)*q,(p[i]+w/2)*q,(p[i+1]+w/2)*q),fill=c) for i in range(0,len(p),2)])
            ln(51,34,48,58,w=15); ln(48,58,60,70,64,88); ln(47,58,42,74,30,87); ln(51,35,66,46,72,56,w=8); ln(49,35,36,44,33,58,w=8)
        a=np.asarray(g,float); n=W; C=11; k=np.arange(n)%C-C/2+.5; m=((k[:,None]**2+k[None]**2)<20)*1.; b=np.asarray(g.filter(ImageFilter.GaussianBlur(10)),float); im.paste(Image.fromarray(np.clip(a*(.35+.75*m[...,None])+b*.25,0,255).astype(np.uint8)))
    return picture('led_'+kind,660,660,dr)
def signal(at=(2.35,2.45),states=((-9,'hand'),),face=0,size=1.05,z=2.35,post=True):
    """the light: states=((second, 'hand' or 'man'), ...)"""
    def go(R):
        e=empty('signal',(at[0],at[1],WK),face); k=M_('SigBlack',(.012,.012,.014),.45); y=M_('SigYellow',(.78,.44,.02),.45); s=size/2
        if post: lathe([(.11,0),(.11,.12),(.055,.16),(.05,z+size+.15),(.0,z+size+.17)],M_('SigPost',(.10,.13,.11),.45,.5),20,'post',e)
        boxes([((-s-.09,-.10,z-.09),(s+.09,.10,z+size+.09),0),((-s,-.12,z),(s,-.09,z+size),1)],[y,k],'sigbox',.02,e)
        boxes([((-s-.05,-.34,z+size+.0),(s+.05,-.08,z+size+.045),0),((-s-.05,-.34,z+.1),(-s-.01,-.08,z+size),0),((s+.01,-.34,z+.1),(s+.05,-.08,z+size),0)],[k],'hood',.008,e)
        for kind in('hand','man'):
            o=board('led_'+kind,size*.94,size*.94,imat('Led_'+kind,led(kind),.4,3.0 if kind=='hand' else 3.),parent=e); o.location=(0,-.126,z+s); q=o.data.materials[0].node_tree; bc=q.nodes['Principled BSDF'].inputs['Base Color']; [q.links.remove(l) for l in list(bc.links)]; bc.default_value=(.002,.002,.002,1); q.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0.; q.nodes['Principled BSDF'].inputs['Roughness'].default_value=1.
            for f in R.fr: t=R.T(f); st=[b for a,b in states if t>=a][-1]; R.hide(o,st==kind,f)
        l=bpy.data.lights.new('SigGlow','AREA'); l.size=size; q=link(bpy.data.objects.new('SigGlow',l)); q.parent=e; q.location=(0,-.4,z+s); q.rotation_euler=(pi/2,0,0); q.visible_camera=False
        for f in R.fr: st=[b for a,b in states if R.T(f)>=a][-1]; l.color=(1,.08,.02) if st=='hand' else (.85,.93,1); l.energy=22; l.keyframe_insert('color',frame=f)
    return go
def bounce(k=1.):
    """the near side of the street is in the shade: light that comes back from the sunny side"""
    for x,e in((-3.,700),(3.5,560)): l=bpy.data.lights.new('Bounce','AREA'); l.shape='DISK'; l.size=5.; l.energy=e*k; l.color=(1,.93,.82); o=link(bpy.data.objects.new('Bounce',l)); o.location=(x,2.4,4.6); o.rotation_euler=(V((x*.3,-5.,1.0))-V(o.location)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; o.visible_glossy=False
# ------------------------------------------------------------------ colour chart
def chart_art(im,d):
    W,H=im.size; d.rectangle((0,0,W,H),fill=(246,243,234)); d.rounded_rectangle((8,8,W-8,H-8),26,outline=(40,40,46),width=8); d.text((W/2,62),'COLORS',font=F(74,'Black'),fill=(30,30,36),anchor='mm')
    for i,(n,c,tc) in enumerate((('RED',(206,8,14),(255,255,255)),('ORANGE',(255,122,4),(60,20,0)),('YELLOW',(255,214,20),(60,44,0)))): y=112+i*230; d.rounded_rectangle((34,y,W-34,y+212),20,fill=c); d.text((W/2,y+110),n,font=F(112,'Black'),fill=tc,anchor='mm')
def chart(): e=empty('chart'); o=board('chartface',.44,.62,imat('ChartFace',picture('chart',600,840,chart_art),.55),parent=e); o.location=(0,-.006,.36); box((-.225,-.004,.045),(.225,.006,.675),M_('ChartBack',(.20,.12,.06),.7),'chartback',.004,e); return e
def showchart(who='j',S='Right',to=None,tilt=0.,turn=0.,size=1.,t0=-9,t1=99):
    """the chart in somebody's hand, facing the way to(t) says (a world point) or the way they face"""
    def go(R):
        o=chart(); a=R.A[who]; o.rotation_mode='QUATERNION'
        for f in R.fr:
            t=R.T(f); g=a.grip(S,t).translation; q=(V(to)-g) if to else a.world(t).to_3x3()@V((0,-1,0)); q.z*=.4; q.normalize(); z=V((0,0,1)); y=-q; x=y.cross(z).normalized(); z=x.cross(y).normalized(); M=Matrix((x.normalized(),y.normalized(),z)).transposed().to_4x4(); M.translation=g; R.key(o,M@R_(math.radians(turn),'Y')@Tr((0,-.02,-.10)),f,size); R.hide(o,True,f)
            for c in o.children: R.hide(c,t0<=t<t1,f)
    return go
# ------------------------------------------------------------------ handprints
def print_png(k):
    def dr(im,d):
        from PIL import Image,ImageFilter
        W=im.size[0]; m=Image.new('L',im.size,0); hand(__import__('PIL.ImageDraw',fromlist=['x']).Draw(m),W*.47,W*.50,W*.86,255,1.3); a=np.asarray(m.filter(ImageFilter.GaussianBlur(3)),float)/255; r=np.random.default_rng(k); n=np.asarray(Image.fromarray((r.random((90,90))*255).astype(np.uint8)).resize(im.size,Image.BICUBIC),float)/255; n2=r.random(im.size[::-1]); a=np.clip(a*1.3-.25*(n>.72)*(a>.2)-.10*n2*a,0,1); 
        o=np.zeros((*a.shape,4),np.uint8); o[...,:3]=255; o[...,3]=(a*255).astype(np.uint8); im.paste(Image.fromarray(o,'RGBA'))
    return picture(f'print{k}',512,512,dr,'RGBA',(255,255,255,0))
def pmat(col,k):
    n='Print%d_%.3f%.3f'%(k,*col[:2]); m=bpy.data.materials.get(n)
    if m: return m
    m=mat(n,col,.75); t=m.node_tree; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(print_png(k),check_existing=True); t.links.new(i.outputs[1],t.nodes['Principled BSDF'].inputs['Alpha']); p=t.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=.04; return m
def print_(at,n=(0,0,1),up=(0,1,0),size=.24,col=ORANGE,k=0,mirror=False,parent=None,lift=.006):
    """a handprint: at a place, on a surface that faces n, fingers towards up"""
    o=board('print',size*(-1 if mirror else 1),size,pmat(col,k%4),parent=parent); n=V(n).normalized(); up=V(up); up=(up-n*up.dot(n)).normalized(); y=-n; x=y.cross(up); M=Matrix((x,y,up)).transposed().to_4x4(); M.translation=V(at)+n*lift; o.matrix_local=M; o.visible_shadow=False; return o
def prints(L,t0=None):
    """many of them. L=[(at,n,up,size,colour)]; t0: second they show"""
    def go(R):
        for i,p in enumerate(L):
            o=print_(p[0],p[1],p[2],p[3] if len(p)>3 else .24,p[4] if len(p)>4 else ORANGE,i,i%2)
            if t0 is not None or len(p)>5: b=p[5] if len(p)>5 else t0; [R.hide(o,R.T(f)>=b,f) for f in R.fr]
    return go
def onbody(h,x,z,size=.21,col=ORANGE,back=False,roll=0.,bone='Spine2',k=1):
    """a handprint on what somebody wears; x and z in the rest pose"""
    dg=bpy.context.evaluated_depsgraph_get(); trees=[]
    for n,o in h.parts.items():
        if o.type!='MESH' or n[:3] in('eye','lid','bel') or n in('teeth','tongue','kit','hair','cap'): continue
        P=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',P); trees.append(BVHTree.FromPolygons(P.reshape(-1,3).tolist(),[tuple(p.vertices) for p in o.data.polygons]))
    z+=h.ground; sy=1 if back else -1; n=12; Q=[]; c,s=cos(roll),sin(roll)
    for j in range(n+1):
        for i in range(n+1):
            u,v=(i/n-.5)*size,(j/n-.5)*size; X,Z=x+(u*c-v*s),z+(u*s+v*c); best=None
            for T in trees:
                q=T.ray_cast(V((X,sy*2,Z)),V((0,-sy,0)))
                if q[0] is not None and abs(q[0].y)<.45 and (best is None or q[0].y*sy>best*sy): best=q[0].y
            Q.append((X,(best if best is not None else np.nan),Z))
    Q=np.array(Q); y=Q[:,1]; y[np.isnan(y)]=np.nanmean(y); g=y.reshape(n+1,n+1)
    for _ in range(2): p=np.pad(g,1,'edge'); g=np.maximum(g*sy,((p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:])/4)*sy)*sy
    Q[:,1]=g.ravel()+sy*.010; m=n+1; W=np.zeros((len(Q),len(h.bones)),np.float32); W[:,h.bones.index(bone)]=1; o=h.skinned(f'bodyprint{x:.2f}',Q,[(j*m+i,j*m+i+1,(j+1)*m+i+1,(j+1)*m+i) for j in range(n) for i in range(n)],W,[pmat(col,k)],0,0); u=o.data.uv_layers.new()
    for l,lp in zip(u.data,o.data.loops): l.uv=((lp.vertex_index%m)/n,(lp.vertex_index//m)/n)
    return o
def handcolor(h,col=ORANGE,amount=1.,keys=None,R=None,wrist=.05,part='body'):
    """both hands covered in something. keys=[(second, colour, amount), ...]"""
    b=h.parts[part]; me=b.data; co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); W=np.zeros(len(co)); B=h.rig.data.bones
    for S in('Left','Right'):
        p=np.array(B[S+'Hand'].head_local); q=np.array(B[S+'HandMiddle1'].head_local); d=(q-p)/np.linalg.norm(q-p); s=(co-p)@d; near=np.linalg.norm(co-(p+q)/2,axis=1)<.26; n=.012*np.sin(co[:,0]*160+co[:,2]*90)*np.sin(co[:,1]*140); W=np.maximum(W,np.clip((s+n+.012)/.02,0,1)*near)
    at=me.attributes.new('paw','FLOAT','POINT'); at.data.foreach_set('value',W.astype(np.float32))
    for m in me.materials:
        if not m or not m.node_tree: continue
        t=m.node_tree; N,L=t.nodes,t.links; p=N.get('Principled BSDF')
        if not p: continue
        a=N.new('ShaderNodeAttribute'); a.attribute_name='paw'; k=N.new('ShaderNodeMath'); k.operation='MULTIPLY'; L.new(a.outputs['Fac'],k.inputs[0]); k.inputs[1].default_value=amount; x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[7].default_value=(*col,1); L.new(k.outputs[0],x.inputs[0]); l=p.inputs['Base Color'].links
        if l: L.new(l[0].from_socket,x.inputs[6])
        else: x.inputs[6].default_value=p.inputs['Base Color'].default_value
        L.new(x.outputs[2],p.inputs['Base Color']); e=N.new('ShaderNodeMath'); e.operation='MULTIPLY'; L.new(k.outputs[0],e.inputs[0]); e.inputs[1].default_value=.03; L.new(x.outputs[2],p.inputs['Emission Color']); L.new(e.outputs[0],p.inputs['Emission Strength'])
        if keys:
            for f in R.fr:
                t_=R.T(f); c0=keys[0]; c=c0
                for u,v in zip(keys,keys[1:]):
                    if t_>=u[0]: w=smooth((t_-u[0])/max(1e-3,v[0]-u[0])) if t_<v[0] else 1.; c=(0,tuple(a_+(b_-a_)*w for a_,b_ in zip(u[1],v[1])),u[2]+(v[2]-u[2])*w)
                x.inputs[7].default_value=(*c[1],1); x.inputs[7].keyframe_insert('default_value',frame=f); k.inputs[1].default_value=c[2]; k.inputs[1].keyframe_insert('default_value',frame=f)
# ------------------------------------------------------------------ rugs
def red_art(im,d):
    W,H=im.size; r=random.Random(3); d.rectangle((0,0,W,H),fill=(188,8,18)); [d.rectangle((0,y,W,y+14),fill=(214,166,60)) for y in(26,H-40)]
    for i in range(9000): x,y=r.randrange(W),r.randrange(H); d.point((x,y),fill=(150,4,12))
def welcome_art(im,d):
    W,H=im.size; r=random.Random(5); d.rectangle((0,0,W,H),fill=(236,222,186)); d.rectangle((34,34,W-34,H-34),outline=(52,42,34),width=16); d.text((W/2,H/2),'WELCOME',font=F(148,'Black'),fill=(52,42,34),anchor='mm')
    for i in range(60000): x,y=r.randrange(W),r.randrange(H); c=im.getpixel((x,y)); k=r.uniform(.84,1.08); d.line((x,y,x+r.randint(-3,3),y+r.randint(-3,3)),fill=tuple(int(min(255,v*k)) for v in c))
def persian_o(im,d):
    from PIL import Image,ImageDraw
    p=Image.open(ST.rug_png(7,ST.PERSIAN,'rug_persian')).convert('RGB').resize(im.size); im.paste(p); r=random.Random(8)
    for i,(x,y) in enumerate(((.14,.28),(.30,.60),(.44,.24),(.60,.66),(.72,.30),(.86,.62),(.20,.82),(.48,.86),(.88,.20),(.56,.44),(.36,.40),(.74,.84))):
        l=Image.new('L',(300,300),0); hand(ImageDraw.Draw(l),145,150,168,255,1.3); l=l.rotate(r.uniform(0,360),Image.BICUBIC); im.paste((250,112,0),(int(x*im.size[0]-150),int(y*im.size[1]-150)),l)
ART=dict(redc=(1200,400,red_art),welcome=(960,620,welcome_art),persian_o=(1200,760,persian_o))
def rugmat(kind):
    if kind in ART: w,h,f=ART[kind]; return imat('Rug_'+kind,picture('rug_'+kind,w,h,f),.95)
    cols,seed=RG.PAL[kind]; return bpy.data.materials.get('Rug_'+kind) or ST.rug_mat(kind,cols,seed)
for k_ in ART: RG.PAL.setdefault(k_,(ST.PERSIAN,7))
def carpet(kind,at,W=1.9,D=1.25,yaw=0.,z=WK,pull=None,lift=None,wave=1.,t1=None):
    """a rug on the ground; pull(t) metres it has been dragged along yaw, lift(t) how high that edge is held"""
    def go(R):
        rugmat(kind); c=RG.Carpet(at,W,D,yaw,kind if kind in RG.PAL else 'persian',pull,lift,z,1,wave)
        if kind=='redc': c.fo.hide_render=True
        if pull or lift: ST.baked(c.ob,R.fr,lambda f:c.mesh(R.T(f))); ST.baked(c.fo,R.fr,lambda f:c.fringe(R.T(f)))
        if t1 is not None:
            for o in(c.ob,)+((c.fo,) if kind!='redc' else ()): [R.hide(o,R.T(f)<t1,f) for f in R.fr]
    return go
edge=RG.held
def roll(kind,L=1.25,r=.105):
    """a rolled rug along Z, its middle at the origin"""
    e=empty('roll'); n=40; m=rugmat(kind); P=[];Fc=[];UV=[]; rr=lambda a:r*(1+.05*sin(a*3)+.10*(a/(2*pi)))
    for z in(-L/2,L/2):
        for i in range(n+1): a=2*pi*i/n; P.append((rr(a)*cos(a),rr(a)*sin(a),z)); UV.append((.05+.55*i/n,0. if z<0 else 1.))
    Fc=[(i,i+1,n+2+i,n+1+i) for i in range(n)]; o=mesh('rollskin',P,Fc,m,True,e); u=o.data.uv_layers.new(); [setattr(l,'uv',(UV[lp.vertex_index][1],UV[lp.vertex_index][0])) for l,lp in zip(u.data,o.data.loops)]
    dk=M_('RollEnd',(.55,.44,.30) if kind!='redc' else (.40,.05,.05),.95); ln=M_('RollLine',(.06,.03,.02),.9)
    for s in(-1,1):
        mesh('rollend',[(0,0,s*(L/2-.012))]+[(rr(2*pi*i/n)*.97*cos(2*pi*i/n),rr(2*pi*i/n)*.97*sin(2*pi*i/n),s*(L/2-.012)) for i in range(n)],[(0,1+i,1+(i+1)%n)[::s] for i in range(n)],dk,False,e)
        tube([((.012+(r-.016)*k/70)*cos(k*.36),(.012+(r-.016)*k/70)*sin(k*.36),s*(L/2-.010)) for k in range(71)],.0045,ln,5,'spiral',e)
    if kind=='redc':
        for s in(-1,1): o=lathe([(r*1.13,-.015),(r*1.13,.015)],M_('GoldTrim',(.85,.60,.15),.4,.6),32,'trim',e,False); o.location=(0,0,s*(L/2-.10))
    e.rotation_mode='QUATERNION'; return e
def underarm(kind,who='c',S='Left',L=1.2,off=(.275,-.02,-.17),pitch=10,t0=-9,t1=99,r=.095):
    """a rolled rug carried under an arm"""
    def go(R):
        o=roll(kind,L,r); a=R.A[who]; sx=1 if S=='Left' else -1
        for f in R.fr:
            t=R.T(f); c,_=a.chest(t); Q=a.world(t).to_3x3().to_4x4(); R.key(o,Tr(c)@Q@Tr((sx*off[0],off[1],off[2]))@R_(math.radians(pitch),'X')@R_(pi/2,'X'),f)
            for q in o.children: R.hide(q,t0<=t<t1,f)
    return go
def standing(kind,at,z=WK,L=1.55,r=.13,tilt=0.,cuffs=True,path=None,turn=0.):
    """a rolled carpet on its end, in handcuffs. path(t) -> (x,y,bob) moves it"""
    def go(R):
        o=roll(kind,L,r); 
        if cuffs:
            k=M_('Cuff',(.62,.64,.68),.18,1.)
            for s in(-1,1): q=mesh_torus(.085,.014,k); q.parent=o; q.location=(s*.095,-r-.02,.12); q.rotation_euler=(pi/2+.35*s,.5*s,0)
            q=mesh_torus(r*1.10,.014,k); q.parent=o; q.location=(0,0,.12); tube([(-.02,-r-.05,.11),(.0,-r-.06,.09),(.02,-r-.05,.11)],.007,k,8,'link',o)
        for f in R.fr:
            t=R.T(f); x,y,b=path(t) if path else (*at,0.); R.key(o,Tr((x,y,(z if not callable(z) else z(t))+L/2+b))@R_(math.radians(tilt)+(.05*sin(b*40) if b else 0),'Y')@R_(turn,'Z'),f)
    return go
def mesh_torus(R0,r,m):
    n,k=36,10; P=[((R0+r*cos(2*pi*j/k))*cos(2*pi*i/n),(R0+r*cos(2*pi*j/k))*sin(2*pi*i/n),r*sin(2*pi*j/k)) for i in range(n) for j in range(k)]; return mesh('torus',P,[(i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n) for j in range(k)],m,True)
def cuffsbetween(who='o',to=None,S='Right'):
    """handcuffs from somebody's wrist to a carpet"""
    def go(R):
        a=R.A[who]; k=M_('Cuff',(.62,.64,.68),.18,1.); q=mesh_torus(.050,.011,k); q.rotation_mode='QUATERNION'; L=[mesh_torus(.018,.006,k) for _ in range(12)]
        for f in R.fr:
            t=R.T(f); G,P=a.solve(t); W=a.world(t); h=W@P[S+'Hand']; e=W@P[S+'ForeArm']; d=(h-e).normalized(); p=h-d*.02; R.key(q,Tr(p)@d.to_track_quat('Z','Y').to_matrix().to_4x4(),f); z=V(to(t)); n=len(L)
            for i,o in enumerate(L): u=(i+.5)/n; c=p.lerp(z,u)-V((0,0,.16*sin(pi*u))); g=(z-p).normalized(); R.key(o,Tr(c)@g.to_track_quat('X','Z').to_matrix().to_4x4()@R_(pi/2*(i%2),'X')@Matrix.Diagonal((1.5,1,1,1)),f)
    return go
class Mat_:
    """the WELCOME mat: stiff, .96 by .62. e carries it; prints hang on it. Lying: face up"""
def welcome(M,prnts=(),t0=-9,t1=99,W=.96,H=.62):
    """M(t,R) -> its matrix: X along the words, Z up the mat, faces -Y. prnts=[(x,z,colour,second,roll)]"""
    def go(R):
        e=empty('welcome'); m=rugmat('welcome'); o=board('welcomeface',W,H,m,12,8,e); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.022; so.offset=-1; O_=[o]
        for i,(x,z,c,b,ro) in enumerate(prnts):
            q=print_((x,0,z),(0,-1,0),(sin(ro),0,cos(ro)),.23,c,i,i%2,e,.007); O_.append(q); [R.hide(q,R.T(f)>=b and t0<=R.T(f)<t1,f) for f in R.fr]
        for f in R.fr: R.key(e,M(R.T(f),R),f); R.hide(o,t0<=R.T(f)<t1,f)
    return go
def flat(at,yaw=0,z=WK,lift=.026): return lambda t,R:Tr((*at,z+lift))@R_(math.radians(yaw),'Z')@R_(-pi/2,'X')
# ------------------------------------------------------------------ bags
def hot_png():
    p=GEN+'rh_bag_hot.png'
    if os.path.exists(p): return p
    from PIL import Image,ImageDraw
    ST.bag_png(); w,h=700,960; im=Image.new('RGB',(w,h),(196,4,10)); d=ImageDraw.Draw(im)
    for j in range(h): k=j/h; d.line((0,j,w,j),fill=(int(214-70*k),int(10-6*k),int(16-8*k)))
    r=random.Random(3)
    for i in range(9): x=i*w/8; hh=r.uniform(170,330); d.polygon([(x-60,h-40),(x-34,h-hh*.5),(x+r.uniform(-20,20),h-hh),(x+36,h-hh*.45),(x+62,h-40)],fill=(20,4,6))
    d.rectangle((0,0,w,46),fill=(20,4,6)); d.rectangle((0,h-46,w,h),fill=(20,4,6)); d.text((w/2,330),'HOT',font=F(290,'Black'),fill=(255,232,60),anchor='mm',stroke_width=14,stroke_fill=(20,4,6)); d.text((w/2,540),'EMERGENCY ONLY',font=F(62,'Black'),fill=(255,255,255),anchor='mm'); im.save(p); return p
def orange_png():
    """the everyday bag, the colour of what is in it, so that nobody takes it for the hot one"""
    p=GEN+'rh_bag_orange.png'
    if os.path.exists(p): return p
    from PIL import Image
    a=np.asarray(Image.open(ST.bag_png()).convert('HSV')).astype(int).copy(); h,s,v=a[...,0],a[...,1],a[...,2]; m=(s>120)&((h<22)|(h>235))&(v>90); a[...,0]=np.where(m,np.clip(np.where(h>200,0,h)+17,0,40),h); a[...,2]=np.where(m,np.clip(v*1.12,0,255),v); Image.fromarray(a.astype(np.uint8),'HSV').convert('RGB').save(p); return p
def bagob(hot=False,full=1.):
    me=ST.bag_mesh(full); o=link(bpy.data.objects.new('bag',me)); me.materials.clear(); me.materials.append(imat('BagOrange',orange_png(),.3))
    if hot: me.materials.clear(); m=imat('BagHot',hot_png(),.24); me.materials.append(m)
    o.rotation_mode='QUATERNION'; return o
def held(hot=False,who='c',S='Left',t0=-9,t1=99,size=1.22,full=1.,off=(.0,-.02,.085),tip=None,face=None,yaw=0.):
    """a snack bag in a hand. tip(t): radians it is turned upside down"""
    def go(R):
        o=bagob(hot,full); a=R.A[who]
        for f in R.fr:
            t=R.T(f); g=a.grip(S,t).translation; Q=a.world(t).to_3x3().to_4x4(); u=tip(t) if tip else 0.; R.key(o,Tr(g)@Q@R_(math.radians(yaw),'Z')@R_(u,'Y')@Tr(off)@R_(.12,'X'),f,size); R.hide(o,t0<=t<t1,f)
    return go
def snackbit(when,who='c',S='Right',hot=False):
    """a Cheeto in the fingers while when(t)"""
    def go(R):
        o=link(bpy.data.objects.new('bit',ST.puff_mesh(2))); a=R.A[who]
        if hot: o.data=o.data.copy(); o.data.materials.clear(); o.data.materials.append(M_('PuffHot',(.62,.01,.008),.85))
        for f in R.fr: t=R.T(f); g=a.grip(S,t); G,P=a.solve(t); W=a.world(t); tip=W@(P[S+'HandIndex3']+G[S+'HandIndex3']@(a.tail[S+'HandIndex3']-a.head[S+'HandIndex3'])); th=W@(P[S+'HandThumb3']+G[S+'HandThumb3']@(a.tail[S+'HandThumb3']-a.head[S+'HandThumb3'])); R.key(o,Tr((tip+th)/2)@R_(.6,'Y')@R_(1.,'Z'),f,1.9); R.hide(o,bool(when(t)),f)
    return go
def crumbs(t0,at,n=16,v=(0,0,1.4),spread=.6,seed=1,hot=False,z=WK,size=1.8):
    """Cheetos in the air, then on the ground"""
    def go(R):
        r=random.Random(seed); ps=[ST.puff_mesh(i) for i in range(5)]; p0=at if callable(at) else (lambda R_:V(at)); g=V(p0(R))
        for i in range(n):
            o=link(bpy.data.objects.new('crumb',ps[i%5])); w=V((r.gauss(v[0],spread),r.gauss(v[1],spread),v[2]*r.uniform(.5,1.3))); s=r.uniform(-12,12)
            for f in R.fr: u=max(0,R.T(f)-t0); p=g+w*u-V((0,0,4.9*u*u)); p.z=max(p.z,z+.012); R.key(o,Tr(p)@R_(s*min(u,.9),'Y')@R_(i,'Z'),f,size if R.T(f)>=t0 else 1e-4)
    return go
# ------------------------------------------------------------------ sauce
def smat(): return M_('Sauce',(.33,.004,.002),.22,Coat_Weight=.5)
def pot():
    e=empty('pot'); e.rotation_mode='QUATERNION'; s=M_('PotSteel',(.62,.63,.64),.22,1.); lathe([(.0,.0),(.165,.0),(.18,.02),(.18,.22),(.19,.23),(.172,.235),(.168,.03),(0,.03)],s,40,'potb',e,False); q=lathe([(0,.195),(.168,.195)],smat(),40,'sauce',e,False)
    for sx in(-1,1): tube([(sx*.18,-.05,.17),(sx*.235,-.045,.175),(sx*.235,.045,.175),(sx*.18,.05,.17)],.010,s,8,'handle',e)
    return e
def blob(at,r,seed=1,z=None,flatk=.10,parent=None):
    """a puddle of sauce"""
    n=48; rr=random.Random(seed); ph=[rr.uniform(0,6.28) for _ in range(5)]; R0=lambda a:r*(1+.16*sin(3*a+ph[0])+.11*sin(5*a+ph[1])+.07*sin(8*a+ph[2])); P=[(0,0,.022)]; k=7
    for i in range(1,k+1):
        u=i/k; P+=[(R0(2*pi*j/n)*u*cos(2*pi*j/n),R0(2*pi*j/n)*u*sin(2*pi*j/n),.022*(1-u**6)) for j in range(n)]
    Fc=[(0,1+j,1+(j+1)%n) for j in range(n)]+[(1+(i-1)*n+j,1+i*n+j,1+i*n+(j+1)%n,1+(i-1)*n+(j+1)%n) for i in range(1,k) for j in range(n)]; o=mesh('puddle',P,Fc,smat(),True,parent); o.location=at; return o
def splash(t0,at,n=40,v=(0,0,3.),spread=1.,seed=2,z=WK,size=.03):
    def go(R):
        r=random.Random(seed); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1,location=(0,0,-50)); b=bpy.context.object; b.data.materials.append(smat()); b.data.shade_smooth(); b.hide_render=True
        g=V(at(R)) if callable(at) else V(at)
        for i in range(n):
            o=link(bpy.data.objects.new('drop',b.data)); w=V((r.gauss(v[0],spread),r.gauss(v[1],spread),r.gauss(v[2],spread*.7))); s=size*r.uniform(.5,1.5)
            for f in R.fr:
                u=max(0,R.T(f)-t0); p=g+w*u-V((0,0,4.9*u*u)); hit=p.z<z+.004; p.z=max(p.z,z+.004); st=1+.12*min(6,(w-V((0,0,9.8*u))).length) if not hit else 1; d=(w-V((0,0,9.8*u))).normalized() if not hit else V((0,0,1)); R.key(o,Tr(p)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((s*(1 if not hit else 1.9),s*(1 if not hit else 1.9),s*(st if not hit else .25),1)),f,1. if R.T(f)>=t0 else 1e-4)
    return go
# ------------------------------------------------------------------ sweat, dust
def sweat(who='c',L=((-.055,.10,0),(.060,.08,.4),(-.030,.125,.8),(.035,.13,.2)),t0=0.):
    """drops that run down a face. L=(x, height over the mouth, second)"""
    def go(R):
        a=R.A[who]; m=M_('Sweat',(.55,.82,1.),.05,Coat_Weight=1.); mo=a.p.sk_mouth
        body=[o for n,o in a.p.parts.items() if n in('body','head')][0]; P=np.empty(len(body.data.vertices)*3); (body.data.shape_keys.key_blocks[0].data if body.data.shape_keys else body.data.vertices).foreach_get('co',P); T=BVHTree.FromPolygons(P.reshape(-1,3).tolist(),[tuple(p.vertices) for p in body.data.polygons])
        for x,h,b in L:
            o=lathe([(0,-.008),(.0045,-.005),(.0055,0),(.004,.005),(.0015,.011),(0,.014)],m,14,'drop'); o.rotation_mode='QUATERNION'
            for f in R.fr:
                t=R.T(f); u=max(0,t-t0-b); z=mo.z+h-.05*min(1.6,u)**1.3; q=T.ray_cast(V((x,-1,z)),V((0,1,0))); y=q[0].y if q[0] else mo.y; G,P_=a.solve(t); W=a.world(t)@Tr(P_['Head'])@G['Head'].to_4x4()@Tr(-a.head['Head']); R.key(o,W@Tr((x,y-.002,z)),f,min(1.25,u*3) if u>0 else 1e-4)
    return go
def dust(t0,at,n=14,seed=1,size=.15,z=WK):
    def go(R):
        import town as TW; TW.puffs(R.fr,24,lambda i,n_:(t0+.02*(i%5),(at[0]+.35*cos(i*2.4),at[1]+.28*sin(i*2.4),z+.05)),n,seed,(.82,.77,.70),size)
    return go
