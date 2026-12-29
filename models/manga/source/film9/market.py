"""What Market Price adds to Root Cause: a street in flames, the price of spaghetti, a man with noodles in his coat, the chart, the dial, the biggest BANG there ever was, letters."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix
import base, food as FD, noir as N, noise as NO, opinion as O, people as Q, crowd as CR, folk as FO, shrimp as S, spag, gear as G, mel as ME, roots as RT, setpieces as SP, hunt as HU
from base import mesh, tube, lathe, box, boxes
from people import mat, prim, link
from motion import smooth, curve
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; Tr=Matrix.Translation; Rot=Matrix.Rotation; M_=RT.M_
# ------------------------------------------------ fire, close up
def flamemat(name,lo,hi,k,soft):
    """a tongue of flame: yellow low down, red at the tip, thin at the edges, torn by noise that climbs"""
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; n=t.nodes; L=t.links; out=n['Material Output'].inputs[0]; tc=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],sp.inputs[0]); rp=n.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color=(*lo,1); rp.color_ramp.elements[0].position=.10; rp.color_ramp.elements[1].color=(*hi,1); rp.color_ramp.elements[1].position=.62; L.new(sp.outputs[2],rp.inputs[0])
    e=n.new('ShaderNodeEmission'); e.inputs[1].default_value=k; L.new(rp.outputs[0],e.inputs[0]); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(5.,5.,2.6); L.new(tc.outputs['Object'],mp.inputs[0]); nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.6; nz.inputs['Detail'].default_value=2.; L.new(mp.outputs[0],nz.inputs[0]); f=n.new('ShaderNodeLayerWeight'); f.inputs[0].default_value=.5
    M=lambda op,a,b,c=None:(lambda q:([L.new(x,q.inputs[i]) if hasattr(x,'links') else setattr(q.inputs[i],'default_value',x) for i,x in enumerate((a,b)+((c,) if c is not None else ()))],q.outputs[0])[1])((lambda q:(setattr(q,'operation',op),q)[1])(n.new('ShaderNodeMath')))
    inv=M('SUBTRACT',1.,f.outputs['Facing']); al=M('MULTIPLY',M('POWER',inv,soft),1.5); cut=M('MULTIPLY_ADD',nz.outputs[0],3.2,M('MULTIPLY_ADD',sp.outputs[2],-1.5,-.55)); cl=n.new('ShaderNodeClamp'); L.new(M('MULTIPLY',al,cut),cl.inputs[0]); tr=n.new('ShaderNodeBsdfTransparent'); x=n.new('ShaderNodeMixShader'); L.new(cl.outputs[0],x.inputs[0]); L.new(tr.outputs[0],x.inputs[1]); L.new(e.outputs[0],x.inputs[2]); L.new(x.outputs[0],out); return m,mp
class Fire:
    """tongues of flame at (x,y,z,size), each with its own light"""
    def __init__(s,L,watts=60):
        core,c1=flamemat('FireCoreN',(1.,.52,.08),(1.,.20,.012),2.2,1.2); skin,c2=flamemat('FireSkinN',(1.,.17,.010),(.80,.035,.003),1.35,.9); s.mp=(c1,c2); r=random.Random(4); s.F=[]; s.L=[]
        for x,y,z,k in L:
            for i in range(9):
                a=r.uniform(0,6.28); d=.34*k*r.random() if i else 0; h=k*(1.25 if i==0 else r.uniform(.45,1.))
                for m,q,dy in((skin,1.,0),(core,.62,-.05*k)):
                    P=[(h*q*.24*sin(pi*min(1,u*1.10+.12))**.8*(1-u)**.7,u*h*q*1.05) for u in np.linspace(0,1,14)]; o=lathe(P,m,16,cap=False); o.location=(x+d*cos(a),y+.5*d*sin(a)+dy,z-.02); o.visible_shadow=False; o.visible_diffuse=False; s.F.append((o,r.uniform(0,6)))
            s.L.append((N.point((x,y-.25*k,z+.5*k),watts*k,(1.,.38,.08),.15*k),watts*k,r.uniform(0,6)))
    def tick(s,t):
        for i,m in enumerate(s.mp): m.inputs['Location'].default_value=(i*3.,0,-t*(3.4+i))
        for o,p in s.F: o.scale=(1+.12*sin(t*13+p),1,.86+.22*sin(t*9+p)+.13*sin(t*21+p*2)); o.rotation_euler=(.10*sin(t*6+p*1.3),.16*sin(t*7+p),p)
        for l,w,p in s.L: l.data.energy=w*(.8+.2*sin(t*17+p)+.12*sin(t*31+p*2))
def nightred(): RT.sky((.30,.075,.020),(.030,.012,.020),1.,.35)
def dawn():
    RT.sky((1.,.55,.30),(.22,.34,.60),.55,.40); RT.sun((-.55,-.80,.42),2.6,(1.,.72,.46),.05)
# ------------------------------------------------ paper and boards
def page(name,W,H,draw,paper=(240,234,216)): return NO.page(name,W,H,draw,paper)
def onplane(m,w,h): return NO.sheetobj(m,w,h)
def price(k):
    """the menu board outside the oyster bar. k: night or dawn"""
    def dr(im,d,f):
        w=(236,232,220); y=(250,206,80); r=(236,92,76); d.rectangle((26,26,1174,1574),outline=(120,110,96),width=6); d.text((600,150),'SPAGHETTI',font=f(150,'ExtraBold'),fill=w,anchor='mm'); d.line((150,250,1050,250),fill=w,width=6); L=[('$4',380),('$40',560),('$400',740)]
        for s,q in L: d.text((600,q),s,font=f(140,'MediumItalic'),fill=(150,148,140),anchor='mm'); a=d.textlength(s,font=f(140,'MediumItalic'))/2+34; d.line((600-a,q+16,600+a,q-18),fill=r,width=15); d.line((600-a+10,q+34,600+a-6,q+4),fill=r,width=9)
        if k=='night': d.text((600,1020),'$4,000',font=f(290,'ExtraBold'),fill=y,anchor='mm'); d.text((600,1290),'A NOODLE',font=f(150,'ExtraBold'),fill=w,anchor='mm'); d.text((600,1460),'(market price)',font=f(76,'MediumItalic'),fill=(170,168,160),anchor='mm')
        else: d.text((600,930),'$4,000',font=f(150,'MediumItalic'),fill=(150,148,140),anchor='mm'); d.line((310,952,890,906),fill=r,width=17); d.text((600,1160),'FREE',font=f(300,'ExtraBold'),fill=y,anchor='mm'); d.text((600,1395),'PLEASE TAKE SOME',font=f(98,'ExtraBold'),fill=w,anchor='mm')
    return page('price_'+k,1200,1600,dr,(24,28,27))
def aboard(at,yaw,k='night',s=1.):
    had=set(bpy.data.objects); w=M_('BoardWood',(.30,.16,.07),.55); a=onplane(price(k),.72,.96); L=[a,box((-.40,.004,-.53),(.40,.03,.53),M_('BoardBack',(.02,.022,.02),.8),'back',.004)]+[box((x-.035,-.012,-.72),(x+.035,.03,.54),w,'leg',.006) for x in(-.385,.385)]+[box((-.40,-.012,z-.035),(.40,.03,z+.035),w,'rail',.006) for z in(-.505,.505)]
    M=Tr(at)@Rot(math.radians(yaw),4,'Z')@Tr((0,0,.72*s))@Rot(-.16,4,'X')@Matrix.Scale(s,4); bpy.context.view_layer.update()
    for o in L: o.matrix_world=M@o.matrix_world
    for i,q in enumerate(set(bpy.data.objects)-had): q.name='board_%d'%i
def chart(at,yaw=0,w=1.5):
    def dr(im,d,f):
        k=(34,34,40); r=(196,28,24); y=(206,140,10); b=(24,60,140); d.text((800,95),'THIS CITY',font=f(100,'ExtraBold'),fill=k,anchor='mm'); d.line([(170,190),(170,960),(1510,960)],fill=k,width=10); X0=860; d.line((X0,200,X0,960),fill=b,width=7)
        d.text((X0-24,230),'SHRIMP LEAVES',font=f(62,'ExtraBold'),fill=b,anchor='rm')
        P=[(170,900),(330,888),(470,904),(620,892),(X0,900),(905,820),(960,560),(1010,330),(1050,205)]; d.line(P,fill=r,width=20,joint='curve'); d.text((1120,300),'CRIME',font=f(88,'ExtraBold'),fill=r,anchor='lm')
        P=[(170,850),(400,846),(640,852),(X0,848),(960,760),(1080,600),(1200,470),(1290,425)]; d.line(P,fill=y,width=20,joint='curve'); d.text((1180,640),'PRICE OF',font=f(62,'ExtraBold'),fill=y,anchor='lm'); d.text((1180,715),'SPAGHETTI',font=f(62,'ExtraBold'),fill=y,anchor='lm'); d.text((500,1030),'ALL YEAR',font=f(56,'Bold'),fill=k,anchor='mm'); d.text((1180,1030),'LAST NIGHT',font=f(56,'Bold'),fill=k,anchor='mm')
    h=w*1100/1600; o=onplane(page('chart',1600,1100,dr),w,h); wd=M_('EaselWood',(.26,.13,.055),.5); L=[o,box((-w/2-.02,.004,-h/2-.02),(w/2+.02,.022,h/2+.02),wd,'back',.004)]+[box((x-.02,.024,-h/2-.75),(x+.02,.06,h/2+.12),wd,'leg',.005) for x in(-w*.3,w*.3)]; M=Tr(at)@Rot(math.radians(yaw),4,'Z')@Rot(-.10,4,'X'); bpy.context.view_layer.update()
    for q in L: q.matrix_world=M@q.matrix_world
def form2(at,rz):
    def dr(im,d,f):
        k=(28,28,34); b=(6,16,90); r=(176,22,22); d.rectangle((40,40,1160,1510),outline=k,width=5); d.text((600,130),'NOISE COMPLAINT',font=f(108,'ExtraBold'),fill=k,anchor='mm'); d.line((40,215,1160,215),fill=k,width=5)
        for i,(a,c) in enumerate((('WHO:','Shrimp Detective'),('HOW LOUD:','the loudest'),('WHEN:','last night, once'),('WHAT SHOULD WE DO?','send a polite letter'))): y=265+i*205; d.text((85,y),a,font=f(46,'Bold'),fill=k); d.text((120,y+66),c,font=f(92,'Bold'),fill=b); d.line((85,y+176,1115,y+176),fill=(120,120,120),width=3)
        I=__import__('PIL.Image',fromlist=['Image']).new('RGBA',(900,260),(0,0,0,0)); e=__import__('PIL.ImageDraw',fromlist=['ImageDraw']).Draw(I); e.rectangle((8,8,891,251),outline=(*r,230),width=14); e.text((450,130),'NO. 1 OF 400',font=f(110,'ExtraBold'),fill=(*r,230),anchor='mm'); I=I.rotate(9,expand=True); im.paste(I,(160,1130),I)
    o=onplane(page('form2',1200,1550,dr),.21,.271); o.matrix_world=Tr(at)@Rot(rz,4,'Z')@Rot(-pi/2,4,'X')
def letterpage():
    def dr(im,d,f):
        b=(4,10,70); F=lambda q:f(q,'ExtraBold'); d.text((90,120),'Dear tree,',font=F(170),fill=b); d.text((90,430),'How are',font=F(170),fill=b); d.text((90,630),'the roots?',font=F(170),fill=b); d.text((90,900),'Send more.',font=F(170),fill=b); d.text((90,1240),'S. Detective',font=f(140,'MediumItalic'),fill=b)
    return onplane(page('letter',1200,1550,dr,(205,192,160)),.21,.271)
# ------------------------------------------------ people
def dealer():
    h=NO.man('caucasian',.45,'average','skin_middleage_caucasian_male.jpg','hair_short02','outfit_toigo_male_double-breasted_suit',(.060,.052,.045),'eyes_grey.png','eyebrows_eyebrow008',{'head/head-oval':.7,'nose/nose-scale-depth-incr':.7,'cheek/l-cheek-volume-decr':.8,'cheek/r-cheek-volume-decr':.8},{'eye-left-slit':.45,'eye-right-slit':.45,'mouth-corner-puller':.35}); CR.specs(h,mat('SpecK',(.012,.010,.010),.25),.023); return h
class Coat:
    """he opens it. The lining is where he keeps the spaghetti"""
    def __init__(s,a,op,fr,T):
        s.a=a; s.op=op; m=M_('Lining',(.30,.012,.030),.45,Sheen_Weight=.6); e=M_('CoatOut',(.060,.052,.045),.85); s.P=[]; s.nd=ME.Skin((2*9*3,16),.0058,spag.pasta(),6); g=M_('TagW',(.86,.84,.76),.7); ink=M_('TagInk',(.5,.02,.02),.6); s.tag=[]
        for sx in(-1,1):
            n=12; o=mesh('panel',[(0,0,0)]*(n+1)**2,[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1)[::-sx] for i in range(n) for j in range(n)],m); o.data.materials.append(e); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.012; q.offset=-1; q.material_offset=1; s.P.append((o,sx,n))
            for w,tz in(('$4,000',.33),('$5,000',.62)): b=box((-.045,-.002,-.022),(.045,.002,.022),g,'tag'); x=SP.text(w,(0,-.004,0),.026,ink,(90,0,0),.0003,'ExtraBold'); r=O.group([b,x],'tagg'); s.tag.append((r,sx,tz,w))
    def tick(s,t):
        a=s.a; W=a.world(t); R=W.to_3x3(); c,_=a.chest(t); fw=R@V((0,-1,0)); u=smooth((t-s.op)/.45); N_=[]; k=0
        for o,sx,n in s.P:
            sd=R@V((sx,0,0)); g=a.grip('Left' if sx>0 else 'Right',t).translation; A=c+fw*.135+sd*.05+V((0,0,.10)); D=c+fw*.150+sd*.05-V((0,0,.52)); B=g+V((0,0,.05)); C=g+sd*.02-V((0,0,.62)); f=lambda x,z:(A.lerp(B,x)).lerp(D.lerp(C,x),z)+fw*(.05*sin(pi*x)*(1-.4*z))+fw*.012*sin(x*9+z*4)
            for i in range(n+1):
                for j in range(n+1): o.data.vertices[i*(n+1)+j].co=f(i/n,j/n)
            o.data.update(); o.hide_render=u<.02; nr=fw
            for rw in range(3):
                for q in range(9):
                    x=.14+.80*q/8; z=.05+.31*rw; p=f(x,z)+nr*.022; N_.append([tuple(p+nr*.004*sin(i*.8+q)+sd*(.012*sin(i*.55+q*1.7+t*3)*i/15)-V((0,0,.150*i/15))) for i in range(16)])
            for r,s2,tz,w in s.tag:
                if s2==sx: p=f(.55,tz-.05)+nr*.034; r.matrix_world=Tr(p)@Matrix.Rotation(math.atan2(fw.x,-fw.y),4,'Z')@Rot(.06*sin(t*3+tz*9),4,'Y')@Matrix.Scale(1.7,4); [setattr(q,'hide_render',u<.02) for q in [r]+list(r.children)]
        s.nd.put(N_ if u>.02 else None)
# ------------------------------------------------ the stage
def mic(at):
    had=set(bpy.data.objects); k=M_('MicBlack',(.012,.012,.014),.4,.6); st=O.steel(); g=M_('MicGrid',(.50,.50,.53),.30,1.); x,y,z=at; tube([(x,y,z-.06),(x,y+.012,z-.16),(x,y+.02,.13)],.012,st,10); lathe([(0,0),(.15,0),(.15,.02),(.03,.035),(0,.035)],k,30).location=(x,y+.02,.125); o=prim('sph',V((x,y,z)),(.060,.060,.066),g,bevel=0); tube([(x,y+.005,z-.03),(x,y+.02,z-.13)],[.026,.017],k,14)
    for i,q in enumerate(set(bpy.data.objects)-had): q.name='mic_%d'%i
    return o
def dial(shot,W,fr,T,TICK,key,hide):
    """how loud do you want it"""
    N.night((.02,.012,.018)); p=earth=M_('Panel',(.030,.030,.034),.35,.6); box((-1.2,0,-1.),(1.2,.1,1.),p); w=M_('PanelInk',(.85,.84,.80),.5); r=RT.emitter('PanelRed',(1.,.10,.04),1.2); L=[('QUIET?',200),('OK',152),('LOUD',107),('LOUDER',62),("PLEASE DON'T",-6)]
    for s,a in L: q=math.radians(a); big=s.startswith('PLEASE'); SP.text(s,(.40*cos(q)*(1.42 if big else 1.18),-.004,.34*sin(q)*1.25-.05),.085 if big else .066,r if big else w,(90,0,0),.001,'ExtraBold'); tube([(.245*cos(q),-.004,.245*sin(q)-.05),(.285*cos(q),-.004,.285*sin(q)-.05)],.006,r if big else w,8)
    k=[lathe([(.0,.12),(.13,.118),(.155,.10),(.165,.03),(.20,.015),(.20,0)],M_('Knob2',(.012,.012,.013),.3,Coat_Weight=.6),48),tube([(.02,0,.121),(.14,0,.119)],.009,r,8)]; e=link(bpy.data.objects.new('knob',None)); 
    for o in k: o.data.transform(Rot(pi/2,4,'X')) if o is k[0] else o.data.transform(Rot(pi/2,4,'X')); o.parent=e
    A=W['turn']
    for f in fr: e.location=(0,-.002,-.05); e.rotation_euler=(0,-math.radians(curve(A,T(f))),0); e.keyframe_insert('rotation_euler',frame=f)
    G.area((-.8,-1.4,1.2),(0,0,0),.6,26,(1.,.84,.66)); G.area((1.2,-1.,-.2),(0,0,0),.5,14,(1.,.15,.4)); G.area((-1.3,-.9,-.5),(0,0,0),.5,12,(.2,.4,1.)); return {}
RT.PLACES['dial']=dial
class Shock:
    """a ring of BANG, on the street: from p, at t0"""
    def __init__(s,p,t0,v=9.,n=3):
        s.t0=t0; s.v=v; s.R=[]
        for i in range(n):
            m=bpy.data.materials.new('Shock%d'%i); m.use_nodes=True; t=m.node_tree; o_=t.nodes['Material Output'].inputs[0]; e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1.,.86,.62,1); tr=t.nodes.new('ShaderNodeBsdfTransparent'); w=t.nodes.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.30; mu=t.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; pw=t.nodes.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.6; t.links.new(w.outputs['Facing'],pw.inputs[0]); t.links.new(pw.outputs[0],mu.inputs[0]); x=t.nodes.new('ShaderNodeMixShader'); t.links.new(mu.outputs[0],x.inputs[0]); t.links.new(tr.outputs[0],x.inputs[1]); t.links.new(e.outputs[0],x.inputs[2]); t.links.new(x.outputs[0],o_); o=prim('sph',V(p),(1,1,1),m,bevel=0,seg=40) if 0 else FD.obj(FD.blob(i,1.,m,squash=1.,sub=5,amp=.02)); o.location=p; o.visible_shadow=False; o.visible_diffuse=False; o.visible_glossy=False; s.R.append((o,mu,e,i*.10))
    def tick(s,t):
        for o,mu,e,d in s.R: u=t-s.t0-d; r=max(.01,s.v*u); o.scale=(r,r,r); o.hide_render=u<=0 or u>1.2; mu.inputs[1].default_value=.95*math.exp(-max(0,u)*2.6)
class Rain:
    """it rains spaghetti. box (x0,x1,y0,y1), from height z"""
    def __init__(s,bx,z,t0,n=220,floor=.0,k=1.,v=3.4,big=1.,m=None):
        r=np.random.default_rng(3); x0,x1,y0,y1=bx; s.n=n; s.p=np.stack([r.uniform(x0,x1,n),r.uniform(y0,y1,n)],1); s.b=t0+r.uniform(0,3.2,n) if t0>-5 else r.uniform(-4,3.,n); s.a=r.uniform(0,6.28,n); s.w=r.uniform(-3,3,n); s.v=v*r.uniform(.8,1.2,n); s.z=z; s.f=floor; s.L=r.uniform(.12,.26,n)*k; s.ph=r.uniform(0,6,n); s.sk=ME.Skin((n,9),.0075*big,m or spag.pasta(),5,.02)
    def tick(s,t):
        u=np.maximum(0,t-s.b); z=s.z-s.v*u; dn=z<=s.f+.01; tl=(s.z-s.f)/s.v; ue=np.minimum(u,tl); z=np.maximum(z,s.f+.008); a=s.a+s.w*ue; w=np.linspace(-.5,.5,9)[None,:]; til=np.where(dn,0,.6*np.sin(ue*4+s.ph)); X=s.p[:,0:1]+.15*np.sin(ue*2+s.ph)[:,None]+w*s.L[:,None]*np.cos(a)[:,None]+.02*np.sin(w*11+s.ph[:,None]); Y=s.p[:,1:2]+w*s.L[:,None]*np.sin(a)[:,None]+.02*np.cos(w*9+s.ph[:,None]); Z=z[:,None]+w*s.L[:,None]*til[:,None]+np.where(dn,.004,.02)[:,None]*np.abs(np.sin(w*8+s.ph[:,None])); Z=np.where((u<=0)[:,None],-50.,Z); s.sk.put(np.stack([X,Y,Z],2))
def slurp(A,k,TICK):
    """one noodle, four thousand dollars, gone"""
    a=A[k['by']]; sk=ME.Skin((1,24),.0070,spag.pasta(),8); g0=k.get('hand','Right')
    class Z:
        def tick(s,t):
            m=a.mouth(t); g=a.grip(g0,t).translation; u=smooth((t-k['t0'])/(k['t1']-k['t0'])); L=.40*(1-u); held=t<k['t0']-.05
            if L<.012: sk.put(None); return
            top=m+V((0,-.0,0)) if not held else None; P=[]
            for i in range(24):
                w=i/23
                if held: q=g+V((0,0,.02))-V((.004*sin(w*9+t*3),0,.36*w))
                else: q=top+V(k.get('fw',(0,-.02,0)))*min(1,w*6)+V((.02*sin(w*8+t*22)*w,.0,-L*w))
                P.append(tuple(q))
            sk.put([P])
    TICK.append(Z())
# ------------------------------------------------ the whole city gets it
def cityextra(k,TICK):
    """ring of BANG over the skyline; fires go out as it passes; then the weather changes"""
    t0=k['t0']; c=V(k.get('c',(-11,52,-2))); obs=[o for o in bpy.data.objects if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name in('FireCore','FireSkin')]; sm=[o for o in bpy.data.objects if o.name.startswith('runner_smk')]; bm=[o for o in bpy.data.objects if o.name.startswith('beam')]; ar=[o.data for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='AREA' and o.location.y>30]; sh=Shock(c,t0,26.,4); TICK.append(sh); pp=[]; r=random.Random(9); m=M_('CityPuff',(.92,.72,.42),1.)
    for i in range(26): p=V((r.uniform(-40,40),58+r.uniform(-8,4),r.uniform(-3,7))); d=(p-c).length; pp.append((link(bpy.data.objects.new('runner_cp',FD.blob(i,1.,m,squash=.9,sub=3,amp=.4))),p,t0+d/26.))
    class E:
        def tick(s,t):
            for o in obs: d=(V(o.location)-c).length; o.hide_render=t>t0+d/26.
            for l in ar: l.energy=l.energy if t<t0+.8 else l.energy*.0
            for o in bm: o.hide_render=t>t0+.9
            for o in sm: u=max(0.,t-t0-(V((o.location.x,58,0))-V((c.x,58,0))).length/26.); o.location+=V(((o.location.x-c.x)*.25*u*u,4*u,15*u**1.5)); o.hide_render=u>1.9
            for o,p,b in pp: u=t-b; o.hide_render=u<0 or u>1.6; q=2.6*(1-math.exp(-max(0,u)*5))*(1-smooth((u-.6)/1.)); o.scale=(q+.01,)*3; o.location=p+V((0,0,1.2*max(0,u)))
    TICK.append(E()); k.get('rain') and TICK.append(Rain((-26,26,8,46),24,t0+.7,1100,-6.,5.5,7.,6.5,RT.emitter('RainGlow',(1.,.66,.26),.75)))
# ------------------------------------------------ everything a shot can ask for
def extras(shot,A,fr,T,TICK,key,hide,THING):
    if 'fire' in shot: TICK.append(Fire(shot['fire'],shot.get('firew',60)))
    if shot.get('sky')=='red': nightred()
    if shot.get('sky')=='dawn': dawn()
    if 'price' in shot: aboard(*shot['price'])
    if 'chart' in shot: chart(*shot['chart'])
    if 'form2' in shot: form2(*shot['form2'])
    if 'coat' in shot: TICK.append(Coat(A[shot['coat']['by']],shot['coat']['t0'],fr,T))
    if 'mic' in shot: mic(shot['mic'])
    if 'shock' in shot: TICK.append(Shock(*shot['shock']))
    if 'rain' in shot: TICK.append(Rain(*shot['rain'][0],**shot['rain'][1]))
    if 'slurp' in shot: slurp(A,shot['slurp'],TICK)
    if 'citybang' in shot: cityextra(shot['citybang'],TICK)
    if 'letterlie' in shot: o=letterpage(); at,rz=shot['letterlie']; o.matrix_world=Tr(at)@Rot(rz,4,'Z')@Rot(-pi/2,4,'X')
    if 'treeletter' in shot:      # held up in front of her on a twig
        at,yaw,drop=shot['treeletter']; o=letterpage(); o2=onplane(M_('PaperBack',(.80,.77,.68),.8),.212,.273); e=O.group([o,o2],'tletter'); o2.location=(0,.002,0); tw=tube([(0,.03,.10),(.18,.10,.02),(.55,.18,-.10),(1.3,.35,-.35)],[.009,.014,.024,.045],RT.bark(),8); tw.parent=e; tube([(.0,-.012,.115),(.02,.02,.135),(.03,.05,.09)],.007,RT.bark(),6).parent=e
        for f in fr: t=T(f); key(e,Tr(V(at)-V((0,0,.55*smooth((t-drop)/.7))))@Rot(math.radians(yaw),4,'Z')@Rot(.05*sin(t*1.7),4,'Y')@Rot(-.10,4,'X')@Matrix.Scale(1.9,4),f)
ANIM=('fire','coat','shock','rain','slurp','citybang')
