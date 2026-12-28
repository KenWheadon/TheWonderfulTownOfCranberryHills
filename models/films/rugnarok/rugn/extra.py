"""New for part 2: the tatami, the manhole man as a very long rug, the soy dish, and a giant Cheeto dressed as a clown."""
import bpy,math,random,os
import numpy as np
from mathutils import Vector,Matrix,noise
from PIL import Image,ImageDraw,ImageFilter
from setpieces import mat,link
import street as ST, cast as K
GEN=ST.GEN
def imgmat(name,path,rough=.9,scale=300,bump=.5):
    m=mat(name,(1,1,1),rough,Specular_IOR_Level=.2); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(path,check_existing=True); L.new(i.outputs[0],p.inputs['Base Color'])
    c=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; L.new(c.outputs['UV'],n.inputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.004; L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return m,i
def grid(name,nx,ny,V,m,th):
    q=lambda i,j:i*(ny+1)+j; me=bpy.data.meshes.new(name); me.from_pydata(np.asarray(V).tolist(),[],[(q(i,j),q(i+1,j),q(i+1,j+1),q(i,j+1)) for i in range(nx) for j in range(ny)]); u=me.uv_layers.new()
    for l,lp in zip(u.data,me.loops): i,j=divmod(lp.vertex_index,ny+1); l.uv=(i/nx,j/ny)
    me.shade_smooth(); me.materials.append(m); o=link(bpy.data.objects.new(name,me)); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=th; s.offset=1; return o
# ---------- tatami: x from MX0 to MX1, unrolls from Y0 towards the camera
MX0,MX1,MY0,ML,MTH=-.36,.56,.34,1.34,.024
def tatami_png():
    p=GEN+'tatami.png'
    if os.path.exists(p): return p
    w,h=1500,1030; r=np.random.default_rng(2); y=np.arange(h)[:,None]; x=np.arange(w)[None]; A=np.ones((h,w,3),np.float32)*np.array([176,170,104]); st=r.normal(0,1,(1,w)).repeat(h,0); A*=(1+.05*st+.10*np.sin(x*.55)*1.+.035*np.sin(y*.42)+.03*r.normal(0,1,(h,w)))[...,None]; im=Image.fromarray(np.clip(A,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    for y0 in(0,h-92):
        d.rectangle((0,y0,w,y0+92),fill=(22,44,34))
        for k in range(0,w,62): d.polygon([(k+31,y0+22),(k+53,y0+46),(k+31,y0+70),(k+9,y0+46)],fill=(170,142,70)); d.polygon([(k+31,y0+34),(k+42,y0+46),(k+31,y0+58),(k+20,y0+46)],fill=(22,44,34))
    im.save(p); return p
class Tatami:
    NX,NY=150,6
    def __init__(s,a=ML): m,_=imgmat('Tatami',tatami_png(),.7,500,.4); s.ob=grid('tatami',s.NX,s.NY,s.at(a),m,MTH)
    def at(s,a):
        """a = metres already lying flat; the rest is a roll"""
        S=np.linspace(0,ML,s.NX+1); R=math.sqrt(max(0,ML-a)*MTH*1.25/math.pi+.03**2); Y=np.empty_like(S); Z=np.empty_like(S); th=0.; last=a
        for i,q in enumerate(S):
            if q<=a: Y[i]=MY0-q; Z[i]=.003; continue
            r=math.sqrt(max(.03**2,R*R-(q-a)*MTH*1.25/math.pi)); th+=(q-last)/r; last=q; Y[i]=MY0-a-r*math.sin(th); Z[i]=.003+R-r*math.cos(th)
        X=np.linspace(MX0,MX1,s.NY+1); return np.array([(x,y,z) for y,z in zip(Y,Z) for x in X])
def roll_mesh():
    """the mat rolled up, 0.92 m long, along Y, centred"""
    m,_=imgmat('Tatami',tatami_png(),.7,500,.4); S=np.linspace(0,ML,151); R=math.sqrt(ML*MTH*1.25/math.pi+.03**2); V=[]; th=0.;last=0
    for q in S:
        r=math.sqrt(max(.03**2,R*R-q*MTH*1.25/math.pi)); th+=(q-last)/r; last=q
        for y in np.linspace(-.46,.46,7): V.append((r*math.sin(th),y,-r*math.cos(th)))
    return grid('roll',150,6,V,m,MTH*.8)
# ---------- the manhole man, now a rug. Runs from its tail (s=0) to his face (s=RL)
RL,RW=3.35,.60
def runner_png(open_):
    p=GEN+('runner_open.png' if open_ else 'runner.png')
    if os.path.exists(p): return p
    H=150; W=int(H*RL/RW); plum=(58,24,34); cream=(206,184,150); red=(140,34,34); gold=(196,150,70); navy=(22,28,52); im=Image.new('RGB',(W,H),plum); d=ImageDraw.Draw(im)
    for k in range(20,H-18,7): d.line((0,k,W,k),fill=(150,104,104) if (k//7)%2 else cream)     # his shirt's pinstripes
    for m,c in((0,navy),(4,gold),(6,red),(15,gold),(17,plum)): d.rectangle((m,m,W-m-1,H-m-1),outline=c,width=2 if m in(4,15) else 9 if m==6 else 4)
    dia=lambda x,y,s,c:d.polygon([(x,y-s),(x+s,y),(x,y+s),(x-s,y)],fill=c)
    for x in range(12,W,14):
        for y in(10,H-11): dia(x,y,4,gold); dia(x,y,2,navy)
    for x in range(75,W-190,95): dia(x,H//2,44,red); dia(x,H//2,37,navy); dia(x,H//2,30,cream); dia(x,H//2,22,red); dia(x,H//2,10,gold)
    F=Image.new('RGB',(116,150),navy); f=ImageDraw.Draw(F); sk=(206,150,112); sh=(168,108,80); dk=(30,20,18)   # woven portrait, drawn upright
    f.rectangle((3,3,112,146),outline=gold,width=2); f.ellipse((8,58,24,86),fill=sk); f.ellipse((92,58,108,86),fill=sk); f.ellipse((20,18,96,136),fill=sk); f.polygon([(20,60),(18,34),(34,14),(82,14),(98,34),(96,60),(88,40),(28,40)],fill=dk)
    f.line((30,54,50,50),fill=dk,width=4); f.line((66,50,86,54),fill=dk,width=4)
    for x in(41,75): f.ellipse((x-10,58,x+10,74),fill=(238,232,218)); f.ellipse((x-5,60,x+5,72),fill=(70,40,20)); f.ellipse((x-2,63,x+2,69),fill=(8,6,6))
    f.polygon([(58,62),(68,94),(48,94)],fill=sh); f.polygon([(58,97),(90,106),(94,113),(58,108),(22,113),(26,106)],fill=dk)
    if open_: f.ellipse((42,110,74,131),fill=(60,10,12)); f.rectangle((48,111,68,115),fill=(235,230,215))
    else: f.line((44,117,72,117),fill=(120,44,40),width=3)
    G=F.rotate(-90,expand=True).resize((150,H-36)); im.paste(G,(W-172,18))
    im=im.resize((W*4,H*4),Image.NEAREST); r=np.random.default_rng(3); A=np.asarray(im,np.float32); g=np.asarray(Image.fromarray(r.integers(0,255,A.shape[:2],dtype=np.uint8)).filter(ImageFilter.GaussianBlur(1.1)),np.float32); g=(g-g.mean())/g.std(); rib=1+.09*np.sin(np.arange(A.shape[1])*1.57)[None]; Image.fromarray(np.clip(A*(rib*(1+.10*g))[...,None],0,255).astype(np.uint8)).save(p); return p
class Runner:
    NX,NY=200,28
    def __init__(s,path,mouth,fr,fps):
        """path(t,S)-> centre line points for the arc lengths S; mouth(t)-> 0..1"""
        m,i=imgmat('Runner',runner_png(False),.95,420,.6); t=m.node_tree; j=t.nodes.new('ShaderNodeTexImage'); j.image=bpy.data.images.load(runner_png(True),check_existing=True); x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; t.links.new(i.outputs[0],x.inputs[6]); t.links.new(j.outputs[0],x.inputs[7]); t.links.new(x.outputs[2],t.nodes['Principled BSDF'].inputs['Base Color'])
        for f in fr: x.inputs[0].default_value=1. if mouth((f-1)/fps)>.28 else 0.; x.inputs[0].keyframe_insert('default_value',frame=f)
        s.path=path; s.ob=grid('runner',s.NX,s.NY,s.at(0),m,.012); ST.baked(s.ob,fr,lambda f:s.at((f-1)/fps))
    def at(s,t):
        S=np.linspace(0,RL,s.NX+1); P=np.asarray(s.path(t,S),float); T=np.gradient(P,axis=0); T[:,2]=0; T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; N=np.stack([-T[:,1],T[:,0],0*T[:,0]],1); w=np.linspace(-.5,.5,s.NY+1)*RW; g=np.clip(P[:,2]/.9,0,1); g=1-.52*g*g*(3-2*g); V=P[:,None]+N[:,None]*(w[None]*g[:,None])[...,None]; V[...,2]+=(1-g)[:,None]*.075*np.cos(w*31)[None]*.6; V[...,2]+=.004*np.sin(S*7)[:,None]*np.sin(w*14)[None]+.004; return V.reshape(-1,3)
# ---------- food
def dish():
    m=mat('Dish',(.80,.84,.82),.12,Coat_Weight=.8); so=mat('Soy',(.012,.005,.002),.03,Coat_Weight=1.); V=[];F=[];n=40; prof=[(.001,.0),(.022,.0),(.024,.004),(.045,.016),(.047,.0175),(.044,.0165),(.026,.008),(.001,.007)]
    for r,z in prof: V+=[(r*math.cos(6.28318*k/n),r*math.sin(6.28318*k/n),z) for k in range(n)]
    F=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(prof)-1) for k in range(n)]; b=len(V); V+=[(.037*math.cos(6.28318*k/n),.037*math.sin(6.28318*k/n),.0128) for k in range(n)]; F.append(tuple(b+k for k in range(n)))
    me=bpy.data.meshes.new('dish'); me.from_pydata(V,[],F); me.materials.append(m); me.materials.append(so); me.shade_smooth(); me.polygons[len(me.polygons)-1].material_index=1; return link(bpy.data.objects.new('dish',me))
def giant():
    """a Cheeto as tall as a clown, in the clown's wig, nose, eyes and ruff; stands on the origin, faces -Y"""
    e=link(bpy.data.objects.new('giant',None)); T,S=110,56; H=1.55; V=[]
    for k in range(T):
        u=k/(T-1); g=math.sin(math.pi*min(max(u,.004),.996))**.30; bx=.10*math.sin(u*3.3+.3)
        for j in range(S):
            a=6.2832*j/S; q=Vector((math.cos(a),math.sin(a),u*4.4)); n=1+.17*noise.noise(q*1.7)+.13*noise.noise(q*4.)+.07*noise.noise(q*9.)+.03*noise.noise(q*21); r=.215*g*n; V.append((r*math.cos(a)+bx-.09,r*math.sin(a),u*H))
    F=[(k*S+j,k*S+(j+1)%S,(k+1)*S+(j+1)%S,(k+1)*S+j) for k in range(T-1) for j in range(S)]+[tuple(range(S))[::-1],tuple((T-1)*S+j for j in range(S))]; me=bpy.data.meshes.new('giant'); me.from_pydata(V,[],F); me.shade_smooth(); ST.puff_mesh(0); m=bpy.data.materials['Puff'].copy(); m.node_tree.nodes['Noise Texture'].inputs['Scale'].default_value=60; b=m.node_tree.nodes['Bump']; b.inputs['Distance'].default_value=.012; me.materials.append(m); o=link(bpy.data.objects.new('giant',me)); o.parent=e
    P=np.array(V); fr=lambda x,z:float(P[(abs(P[:,0]-x)<.035)&(abs(P[:,2]-z)<.03)][:,1].min()); zc=1.20; xc=.10*math.sin(zc/H*3.3+.3)-.09
    add=lambda me:setattr(link(bpy.data.objects.new('bit',me)),'parent',e)
    add(K.curls(Vector((xc,.02,zc+.20)),(.27,.26,.20),1100,lambda d:d.z>-.35 and not(d.y<-.35 and d.z<.25),5,(.02,.36,.42),'wig')); add(K.sphere((xc,fr(xc,zc-.03)-.02,zc-.03),.042,mat('Nose',(.75,.015,.02),.28,Coat_Weight=.6),'nose'))
    w=mat('EyeW',(.9,.89,.85),.1,Coat_Weight=1.); k=mat('EyeK',(.02,.08,.30),.08,Coat_Weight=1.); bk=mat('EyeP',(.005,.005,.005),.05)
    for sx in(-1,1): x=xc+sx*.072; y=fr(x,zc+.06); add(K.sphere((x,y+.004,zc+.06),.046,w,'e')); add(K.sphere((x+.004,y-.034,zc+.063),.020,k,'i')); add(K.sphere((x+.005,y-.047,zc+.064),.011,bk,'p'))
    zr=.86; xr=.10*math.sin(zr/H*3.3+.3)-.09; add(K.ruff((xr,0,zr),.17,.34,mat('Ruff',(.88,.87,.83),.8,Sheen_Weight=.3),'ruff')); return e
