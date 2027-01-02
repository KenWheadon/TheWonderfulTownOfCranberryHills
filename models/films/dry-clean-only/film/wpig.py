"""The pig man in his bathing trunks: shower cap, four red shoes, a curly tail, and a behind that wobbles, dents and stretches. Plus his extra legs, the clown and their props."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix, noise
from character import to_blender
import folk as FK, wgear as G, cast as K, street as ST, base
from base import mat, link, lathe, tube, mesh
from people import prim, attr
V=Vector; HERE=os.path.dirname(os.path.abspath(__file__)); GEN=HERE+'/gen/'; pi=math.pi
def _big_on():
    FK.PIG['shape'].update({'buttocks/buttocks-volume-incr':1.,'torso/measure-hips-circ-incr':.6} if os.path.exists(HERE+'/mpfb/targets/torso/measure-hips-circ-incr.target.gz') else {'buttocks/buttocks-volume-incr':1.})
    FK.PIG['shape'].pop('hip/x',None)
    EX=dict(FK.EXPR); EX['manic']={'eye-left-opened-up':1.4,'eye-right-opened-up':1.4,'eyebrows-left-up':.8,'eyebrows-right-up':.8,'mouth-corner-puller':1.0,'mouth-part-later':.4}; EX['fury']={'eye-left-opened-up':1.7,'eye-right-opened-up':1.7,'eyebrows-left-down':.9,'eyebrows-right-down':.9,'mouth-retraction':.7,'mouth-part-later':.4}
    FK.PIG['expressions']=EX
    FK.pig_sculpt=big
TR=(.78,.10,.26)
def trunks(m,z0,z1,slope,yc):
    """pink trunks with white dots, painted between two heights of the resting body"""
    t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; k=p.inputs['Base Color'].links[0].from_socket; a=attr(t); q=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],q.inputs[0])
    def ma(op,x,y,c=None):
        n=N.new('ShaderNodeMath'); n.operation=op
        for i,u in enumerate((x,y,c)):
            if u is None: continue
            if isinstance(u,(int,float)): n.inputs[i].default_value=u
            else: L.new(u,n.inputs[i])
        return n.outputs[0]
    zt=ma('MULTIPLY_ADD',ma('SUBTRACT',q.outputs[1],yc),slope,z1); lo=ma('GREATER_THAN',q.outputs[2],z0); hi=ma('LESS_THAN',q.outputs[2],zt); on=ma('MULTIPLY',lo,hi)
    v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=17; v.inputs['Randomness'].default_value=0; L.new(a.outputs['Vector'],v.inputs['Vector']); dot=ma('LESS_THAN',v.outputs['Distance'],.36)
    band=ma('MAXIMUM',ma('LESS_THAN',q.outputs[2],z0+.012),ma('GREATER_THAN',q.outputs[2],ma('SUBTRACT',zt,.018)))
    c=N.new('ShaderNodeMix'); c.data_type='RGBA'; L.new(ma('MAXIMUM',dot,band),c.inputs[0]); c.inputs[6].default_value=(*TR,1); c.inputs[7].default_value=(.90,.86,.84,1)
    x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(on,x.inputs[0]); L.new(k,x.inputs[6]); L.new(c.outputs[2],x.inputs[7]); L.new(x.outputs[2],p.inputs['Base Color'])
    for n,v0,v1 in(('Specular IOR Level',.45,.12),('Subsurface Weight',.2,0.)): o=N.new('ShaderNodeMapRange'); L.new(on,o.inputs[0]); o.inputs[3].default_value=v0; o.inputs[4].default_value=v1; L.new(o.outputs[0],p.inputs[n])
def wetten(m,k=1.):
    p=m.node_tree.nodes['Principled BSDF']; p.inputs['Coat Weight'].default_value=.85*k; p.inputs['Coat Roughness'].default_value=.10
def keyset(ob,name,co):
    if not ob.data.shape_keys: ob.shape_key_add(name='Basis')
    k=ob.shape_key_add(name=name); k.data.foreach_set('co',np.asarray(co,np.float32).ravel()); k.slider_min=-9; k.slider_max=9; k.value=0
def rest(ob): d=ob.data; s=d.shape_keys.key_blocks[0].data if d.shape_keys else d.vertices; v=np.empty(len(s)*3,np.float32); s.foreach_get('co',v); return v.reshape(-1,3).astype(float)
def tail(h,b,m0):
    """b = where it grows"""
    def path(kind):
        P=[]
        for i in range(44):
            u=i/43
            if kind=='curl': a=u*2.3*2*pi; r=.042*min(1,u*6)*(1-.25*u); P.append((b[0]+r*math.sin(a),b[1]-.01+.045+.075*u if u>.12 else b[1]-.01+.054*u/.12,b[2]+r*(1-math.cos(a))-.004))
            elif kind=='str': P.append((b[0],b[1]-.01+.30*u,b[2]+.02*u))
            else: a=u*2.3*2*pi; r=.042*min(1,u*6)*(1-.25*u); P.append((b[0]+r*math.sin(a)+.075*u,b[1]-.01+.045+.055*u if u>.12 else b[1]-.01+.054*u/.12,b[2]+r*(1-math.cos(a))-.004))
        return P
    rr=[.0165*(1-.62*i/43) for i in range(44)]; o=tube(path('curl'),rr,m0,10,'tail'); FK.attrs(o,rosy=lambda v:np.full(len(v),.25),dark=lambda v:np.zeros(len(v)))
    for n,k in(('straight','str'),('wag','wag')): q=tube(path(k),rr,m0,10,'x'); c=rest(q); bpy.data.objects.remove(q); keyset(o,n,c)
    h.weld('tail',o,'Hips')
def cap(h):
    s=h.sk; c=V((0,s['y']+.012,s['top']-.055)); m=mat('Cap',(.55,.80,.84),.16,Coat_Weight=.7,Alpha=.93); nr=36; P=[]; rg=random.Random(2)
    for i in range(15):
        u=i/14; a=u*pi*.56; 
        for j in range(nr): t=2*pi*j/nr; r=(s['w']+.050)*math.sin(a)*(1+.035*math.sin(t*9+3*u)*u+.05*noise.noise(V((math.cos(t)*2,math.sin(t)*2,u*3)))); P.append((r*math.cos(t),r*math.sin(t)*1.12,.105*math.cos(a)+.012*noise.noise(V((math.cos(t)*3,math.sin(t)*3,u*5)))))
    F=[(i*nr+j,i*nr+(j+1)%nr,(i+1)*nr+(j+1)%nr,(i+1)*nr+j) for i in range(14) for j in range(nr)]
    M=Matrix.Translation(c)@Matrix.Rotation(math.radians(-16),4,'X'); o=mesh('cap',[M@V(p) for p in P],F,m); h.weld('cap',o,'Head')
    n=132; P=[];z=.105*math.cos(pi*.56)
    for k,(dr,dz) in enumerate(((-.010,.006),(.006,-.004),(.026,-.012),(.030,-.018))):
        for j in range(n): t=2*pi*j/n; r=(s['w']+.050)*math.sin(pi*.56)*(1+.035*math.sin(t*9+3))+dr; w=.008*k/3*math.sin(t*33)+.004*k/3*math.sin(t*13); P.append((r*math.cos(t),r*1.12*math.sin(t),z+dz+w*1.3))
    o=mesh('frill',[M@V(p) for p in P],[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(3) for j in range(n)],mat('Frill',(.85,.90,.90),.5)); h.weld('frill',o,'Head')
def limits(h): b=h.rig.data.bones; hz=b['LeftUpLeg'].head_local.z; return hz
_sc=FK.pig_sculpt
def big(s_):
    """a proper ham: wide hips, two big round cheeks, thick thighs and a belly"""
    P=_sc(s_).copy(); B=to_blender(P).astype(float); n=13380; z0=B[:n,2].min()+.955; X,Y,Z=B[:n].T; arm=np.abs(X)>.30; k=np.exp(-((Z-z0)/.17)**2)*(Z<z0+.5)*(~arm | (Z<z0-.25)); k2=np.exp(-((Z-z0+.02)/.26)**2)
    trunk=(np.abs(X)<.27)&(Z>z0-.55)&(Z<z0+.50); yc=np.median(Y[trunk&(np.abs(Z-z0)<.1)]); w=k*trunk; back=np.clip((Y-yc)/.06,0,1)
    X2=X*(1+.30*w); ch=np.exp(-(((np.abs(X)-.085)/.105)**2+((Z-z0+.01)/.13)**2)); Y2=Y+back*trunk*(.115*ch+.03*k2); b=np.exp(-((X/.19)**2+((Z-z0-.17)/.17)**2))*np.clip((yc-Y)/.05,0,1); Y2=Y2-.05*b*trunk; u=np.exp(-((Z-z0-.28)/.22)**2)*(np.abs(X)<.24)*trunk; X2=X2*(1+.12*u)
    B[:n,0]=X2; B[:n,1]=Y2; P[:n]=FK.b2mh(B[:n]); return P
FK.PIG_BIG=big
def pig(light=False,wet=0,hat=True):
    _big_on(); h=FK.pig([(G.SH,G.nice(G.RED),None)],light); b=h.parts['body']; m=b.data.materials[0]; hz=limits(h); v=rest(b); near=(np.abs(v[:,2]-(hz-.01))<.09)&(np.abs(v[:,0])<.16); yb=v[near][:,1].max(); yc=h.rig.data.bones['Hips'].head_local.y
    m0=m.copy(); trunks(m,hz-.15,hz+.075,.22,yc); h.butt=V((0,float(yb),hz-.005))
    # butt shapes
    r=np.hypot(v[:,0],(v[:,2]-h.butt.z)*1.0); back=np.clip((v[:,1]-(yb-.24))/.12,0,1); c=np.hypot(np.abs(v[:,0])-.085,v[:,2]-h.butt.z)
    q=v.copy(); q[:,1]-=.075*np.exp(-(r/.13)**2)*back; q[:,0]*=1+.10*np.exp(-(((r-.20)/.08)**2))*back; keyset(b,'dent',q)
    for n,ph in(('jig1',0),('jig2',pi/2)): q=v.copy(); w=np.exp(-(r/.26)**2)*back; q[:,1]+=.028*np.cos(r*42-ph)*w; q[:,2]+=.020*np.sin(r*42-ph)*w*np.sign(v[:,2]-h.butt.z); keyset(b,n,q)
    q=v.copy(); e=np.clip(1.12*np.exp(-(np.maximum(r-.045,0)/.075)**1.1),0,1)*back; e=np.minimum(e,1); q[:,1]+=.36*e-e*(v[:,1]-yb)*.9; w=np.exp(-(r/.20)**2)*back; q[:,0]*=1-.25*w*(1-e); q[:,2]=h.butt.z+(q[:,2]-h.butt.z)*(1-.35*w*(1-e)); keyset(b,'pull',q)
    q=v.copy(); w=np.exp(-(c/.16)**2)*back; q[:,1]+=.055*w; q[:,0]+=np.sign(v[:,0])*.03*w; keyset(b,'swell',q)
    top=v[(np.abs(v[:,0])<.02)&(np.abs(v[:,2]-(hz+.088))<.03)]; tail(h,(0,float(top[:,1].max()),hz+.088),m0)
    if hat: cap(h)
    if wet: wetten(m)
    return h
def legs(wet=0):
    _big_on(); F,T,A=FK.Folk,FK.trotter,FK.attr; FK.Folk=lambda c:F(dict(c,dress=[(G.SH,G.nice(G.RED),None)])); FK.trotter=lambda *a:None
    try: h=FK.pig_legs()
    finally: FK.Folk,FK.trotter=F,T
    m=h.parts['body'].data.materials[0]; t=m.node_tree; p=t.nodes['Principled BSDF']      # take the denim off again
    x=p.inputs['Base Color'].links[0].from_node; t.links.new(x.inputs[6].links[0].from_socket,p.inputs['Base Color'])
    hz=limits(h); trunks(m,hz-.15,hz+.3,0,0)
    if wet: wetten(m)
    return h
# ---------------------------------------------------------------- props
def bag_art():
    p=GEN+'nacho.png'
    if os.path.exists(p): return p
    from PIL import Image,ImageDraw,ImageFont
    os.makedirs(GEN,exist_ok=True); W,H=700,960; im=Image.new('RGB',(W,H),(208,26,22)); d=ImageDraw.Draw(im); I='/usr/share/fonts/opentype/inter/Inter-Black.otf'
    for i in range(24): a=i/24*2*pi; b=a+.13; d.polygon([(W/2,560),(W/2+900*math.cos(a),560+900*math.sin(a)),(W/2+900*math.cos(b),560+900*math.sin(b))],fill=(228,66,20))
    d.rectangle((0,0,W,70),fill=(120,8,14)); d.rectangle((0,H-70,W,H),fill=(120,8,14))
    d.polygon([(40,250),(660,170),(660,370),(40,430)],fill=(24,12,14)); t=Image.new('RGBA',(680,220),(0,0,0,0)); f=ImageFont.truetype(I,142); ImageDraw.Draw(t).text((340,110),'CRONCH',font=f,anchor='mm',fill=(255,214,40)); t=t.rotate(6,resample=Image.BICUBIC,expand=1); im.paste(t,(W//2-t.width//2,302-t.height//2),t)
    for (x,y,s,r) in((250,640,170,.2),(450,690,190,1.0),(340,560,150,2.4)):
        q=[(x+s*math.cos(r+k*2.0944),y+s*math.sin(r+k*2.0944)) for k in range(3)]; d.polygon(q,fill=(246,150,24),outline=(150,60,6)); rg=random.Random(int(x))
        for _ in range(60): u,v=sorted((rg.random(),rg.random())); a,b,c=u,v-u,1-v; xx=sum(w*g[0] for w,g in zip((a,b,c),q)); yy=sum(w*g[1] for w,g in zip((a,b,c),q)); d.ellipse((xx-5,yy-4,xx+5,yy+4),fill=(214,72,8))
    f=ImageFont.truetype(I,46); d.text((W/2,850),'NOW WITH MORE',font=f,anchor='mm',fill=(255,236,190)); im.save(p); return p
ST.bag_png=bag_art
def bag_mesh(opened=True): return ST.bag_mesh(1.,opened)
def chip_mat():
    m=bpy.data.materials.get('Chip')
    if m: return m
    m=mat('Chip',(.85,.33,.03),.6,Specular_IOR_Level=.25); t=m.node_tree; N,L=t.nodes,t.links; c=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=140; n.inputs['Detail'].default_value=4; L.new(c.outputs['Object'],n.inputs[0]); r=N.new('ShaderNodeValToRGB'); L.new(n.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.40; e[0].color=(.90,.42,.04,1); e[1].position=.62; e[1].color=(.70,.12,.006,1); L.new(r.outputs[0],N['Principled BSDF'].inputs['Base Color']); return m
def chip(seed=0,size=.075):
    rg=random.Random(seed); n=7; P=[];F=[];ix={}; A=[V((math.cos(a),math.sin(a),0))*size*.60 for a in(pi/2,pi/2+2.0944,pi/2+4.18879)]
    for i in range(n+1):
        for j in range(n+1-i):
            a,b=i/n,j/n; c=1-a-b; p=A[0]*a+A[1]*b+A[2]*c; k=max(a,b,c); p=p*(1-.14*max(0,(k-.78)/.22)**1.5); u=p/size; p.z=size*(.32*u.x*u.x+.06*noise.noise(V((u.x*4+seed*3,u.y*4,seed)))); ix[i,j]=len(P); P.append(tuple(p))
    for i in range(n):
        for j in range(n-i):
            F.append((ix[i,j],ix[i+1,j],ix[i,j+1]))
            if j<n-i-1: F.append((ix[i+1,j],ix[i+1,j+1],ix[i,j+1]))
    me=bpy.data.meshes.new('chip'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(chip_mat()); return me
def into(L,name):
    """one empty that carries the pieces"""
    e=base.empty(name); e.rotation_mode='QUATERNION'
    for o in L: o.parent=e
    return e
def plunger():
    r=mat('PlungeR',(.50,.035,.02),.35,Coat_Weight=.3); w=mat('PlungeW',(.62,.40,.18),.5); return into([lathe([(.105,-.035),(.112,-.02),(.106,.0),(.098,.045),(.062,.085),(.034,.10),(.034,.135),(.0,.14)],r,40,'cup'),prim('cyl',V((0,0,.42)),(.030,.030,.64),w,bevel=.006)],'plunger')
def shovel():
    """handle up +Z, blade below, its flat back towards -Y"""
    b=mat('ShovelB',(.35,.36,.38),.28,1.); w=mat('ShovelW',(.55,.36,.17),.5); L=[prim('cyl',V((0,0,0)),(.034,.034,1.05),w,bevel=.003)]; P=[];n=14
    for i in range(12):
        u=i/11
        for j in range(n+1): x=(j/n-.5)*.30*(1 if u<.55 else math.sqrt(max(0,1-((u-.55)/.45)**2))*.98+.02); P.append((x,-.012-.03*(2*x/.30)**2,-.50-.36*u))
    o=mesh('blade',P,[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(11) for j in range(n)],b,True); o.modifiers.new('s','SOLIDIFY').thickness=.005; L.append(o); L.append(prim('box',V((0,0,.54)),(.13,.036,.036),mat('ShovelG',(.6,.05,.02),.4),bevel=.01)); return into(L,'shovel')
def torch():
    k=mat('TorchK',(.60,.42,.03),.35,Coat_Weight=.5); g=mat('TorchG',(1,.9,.7),.3,emit=9); g.cycles.emission_sampling='NONE'; return into([lathe([(0,0),(.018,0),(.018,.14),(.032,.17),(.034,.20),(.030,.20)],k,24,'t',cap=False),lathe([(0,.197),(.030,.197)],g,24,'g',cap=False)],'torch')
