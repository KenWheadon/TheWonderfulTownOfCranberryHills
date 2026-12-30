"""RUG EXCHANGE, the commercial. The shop front from Rug Pull in daylight, its salesman (a loud suit and a loose toupee), and rugs that get pulled out from under people.
MAKE[letter](d) builds a person: r the salesman, p Pig Man, g Granny, b the gym guy, s Shrimp Detective. book() is the end card, extras() plays the rugs."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix, Quaternion
import base, gear as G, people as Q, opinion as O, noise as NO, folk as FO, crowd as CR, street as ST, setpieces as SP
from base import box, lathe
from people import mat, cloth
from motion import curve, smooth
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; HERE=os.path.dirname(os.path.abspath(__file__)); Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x); M_=O.M_
ST.TICK['ad']=[('PERSIAN','12.40',ST.DN,'-40%'),('SHAG','0.00',ST.DN,'PULLED'),('BERBER','0.00',ST.DN,'PULLED')]           # as in the book's ad
ST.TICK['end']=[('SALESMAN','0.00',ST.DN,'PASTA'),('SALESMAN','0.00',ST.DN,'PASTA')]
# ------------------------------------------------------------------ the salesman
import cast
CR.EX['manic']=cast.EXPR['manic']
GINGER=(.50,.105,.012)
def toupee(seed=2,n=5200,a=.078,b=.098,h=.046):
    """a rug for the head: sits on z=0, front is -Y. A flat little island of ginger hair with a big swoop at the front"""
    m=M_('Toupee',GINGER,.42,Sheen_Weight=.4,Coat_Weight=.25,Coat_Roughness=.3); d=M_('ToupeeIn',(.24,.06,.01),.9); r=random.Random(seed)
    top=lambda x,y:h*math.sqrt(max(0,1-min(1,(x/a)**2+(y/b)**2)))
    cap=lathe([(a*.82*cos(t),h*.9*sin(t)-.010) for t in np.linspace(0,1.55,9)],d,30,'cap'); cap.scale=(1,b/a*.86,1); cap.location=(0,.012,0); P=[]
    for i in range(n):       # short hair combed back and to one side; at the front it goes up and over in a wave
        t=2*pi*r.random(); q=r.random()**.5; x,y=a*q*cos(t),b*q*sin(t); fr=max(0,(-y/b-.15)/.85); L=r.uniform(.035,.05)+.045*fr; side=.5+r.gauss(0,.22); clump=.006*sin(x*150+y*40); pts=[]
        for k in range(8):
            u=k/7; X=x+side*L*u+clump*u; Y=y+(L*u*.8 if fr<.05 else L*(.85*u*u-.55*u*(1-u)*fr)); rad=(X/a)**2+(Y/b)**2; Z=top(X,Y)+.008+(.010+.075*fr+clump*.6+r.gauss(0,.0015))*sin(min(1,u*1.15)*pi*.72)*(1-.25*u)-max(0,rad-1)*.030; pts.append((X,Y,Z))
        P.append((pts,False))
    me=SP.curves(P,.00105,m,'locks',0); o=base.link(bpy.data.objects.new('locks',me)); bpy.context.view_layer.update(); return NO.joined([cap,o],'toupee')
def ownhair(sk,seed=4,n=2600):
    """what he really has: short grey hair round the back and the sides"""
    m=M_('OwnHair',(.10,.09,.08),.6,Sheen_Weight=.3); r=random.Random(seed); S=sk['H']; Pc=[]; top=sk['top']; c=V((0,sk['y'],top-.10)); K=S[(S[:,2]<top-.050)&(S[:,2]>top-.165)&(S[:,1]>sk['y']-.030)]; K=K[np.linalg.norm(K[:,:2]-np.array([0,sk['y']]),axis=1)>.052]
    for i in range(n):
        p=V(K[r.randrange(len(K))])+V([r.gauss(0,.004) for _ in range(3)]); o=(p-c); o.z*=.3; o.normalize(); L=r.uniform(.010,.018); dn=V((0,.35,-1)); Pc.append(([tuple(p+o*(.0015+.007*u-.003*u*u)+dn*L*u) for u in(0,.35,.7,1)],False))
    return base.link(bpy.data.objects.new('ownhair',SP.curves(Pc,.0013,m,'ownhair',0)))
def plaid(col,line=(.80,.60,.26),line2=(.50,.08,.03),V0=None):
    """a loud suit: windowpane checks over the garment's own cloth; V0=(z of the button, z of the collar, half width): shirt and tie inside the lapels"""
    mk=cloth(col,normal=1.2)
    def make(s,name,meta):
        m=mk(s,name,meta); t=m.node_tree; N,L=t.nodes,t.links; mx=[n for n in N if n.type=='MIX' and n.blend_type=='MULTIPLY'][0]; a=Q.attr(t); sp=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],sp.inputs[0])
        def M(op,x,y=None,z=None):
            n=N.new('ShaderNodeMath'); n.operation=op
            for i,v in enumerate((x,y,z)):
                if v is None: continue
                if isinstance(v,(int,float)): n.inputs[i].default_value=v
                else: L.new(v,n.inputs[i])
            return n.outputs[0]
        X,Y,Z=(sp.outputs[i] for i in range(3)); stripe=lambda c,per,off,w: M('LESS_THAN',M('PINGPONG',M('ADD',c,off),per/2),w/2)
        def mixc(f,A,B):
            n=N.new('ShaderNodeMix'); n.data_type='RGBA'; L.new(f,n.inputs[0])
            for i,v in((6,A),(7,B)):
                if isinstance(v,tuple): n.inputs[i].default_value=(*v,1)
                else: L.new(v,n.inputs[i])
            return n.outputs[2]
        per=.062; A=M('MAXIMUM',stripe(X,per,10.*per,.0075),stripe(Z,per,10*per,.0075)); B=M('MAXIMUM',stripe(X,per,10.5*per,.0035),stripe(Z,per,10.5*per,.0035)); c=mixc(B,mixc(A,col,line),line2)
        if V0:
            z0,z1,w=V0; hw=M('MULTIPLY',M('DIVIDE',M('SUBTRACT',Z,z0),z1-z0),w); ins=M('MULTIPLY',M('LESS_THAN',M('ABSOLUTE',X),hw),M('LESS_THAN',Y,V0[3] if len(V0)>3 else 0.)); tie=M('LESS_THAN',M('ABSOLUTE',X),.026); c=mixc(ins,c,mixc(tie,(.80,.78,.72),(.85,.40,.02)))
        L.new(c,mx.inputs[6]); return m
    return make
CR.EX['pitch']={'eyebrows-left-up':1.1,'eyebrows-right-up':1.1,'eyebrows-left-inner-up':.35,'eyebrows-right-inner-up':.35,'eye-left-opened-up':.9,'eye-right-opened-up':.9,'mouth-corner-puller':1.15,'mouth-upward-retraction':.35,'mouth-open':.12}   # a man with something to sell
def tan(h,k=(1.,.80,.66)):
    """a man who has been on holiday, or under a lamp"""
    done=set()
    for n_,o in h.parts.items():
        if n_[:3] in('eye','lid') or n_ in('teeth','tongue'): continue
        for m in o.data.materials:
            if not m or m.name in done or 'skin' not in (m.name+n_).lower() and n_ not in('body','head','hands'): continue
            done.add(m.name); t=m.node_tree; p=t.nodes.get('Principled BSDF'); l=p and p.inputs['Base Color'].links
            if l: a=l[0].from_socket; x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[7].default_value=(*k,1); t.links.new(a,x.inputs[6]); t.links.new(x.outputs[2],p.inputs['Base Color'])
    print('tan',done,list(h.parts))
SUITV=(.405,.62,.066)
def seller(d):
    h=NO.man('caucasian',.45,'average','skin_middleage_caucasian_male.jpg',None,'outfit_toigo_male_double-breasted_suit',plaid((.03,.27,.27),V0=SUITV),'eyes_blue.png','eyebrows_eyebrow006',{'head/head-rectangular':.5,'chin/chin-prominent-incr':.6,'mouth/mouth-scale-horiz-incr':.8,'cheek/l-cheek-volume-incr':.5,'cheek/r-cheek-volume-incr':.5},{},shoes=(.75,.72,.66))
    tan(h); sk=h.sk; h.rigid('Head',[ownhair(sk)],'ownhair')
    if d.get('wig','on')!='off':
        w=d.get('wig') if isinstance(d.get('wig'),(list,tuple)) else (.004,0,.05,.10); o=toupee(); o.matrix_world=Tr((w[0],sk['y']-.022,sk['top']-.052+w[1]))@R_(w[2],'X')@R_(w[3],'Y'); bpy.context.view_layer.update(); h.rigid('Head',[o],'toupee')
    print('seller head',{k:round(float(v),3) for k,v in sk.items() if k!='H'}); return h
def pig(d): h=FO.pig(light=True); h.sk_mouth=h.mouth; return h
def shrimp_(d): import shrimp as S; return S.shrimp()
def gym(d): FO.EXPR=CR.EX; h=FO.gymbro(); return CR.finish(h) or h
MAKE=dict(r=seller,p=pig,g=lambda d:CR.granny(),b=gym,s=shrimp_)
# ------------------------------------------------------------------ rugs
PAL=dict(persian=(ST.PERSIAN,7),teal=(ST.TEAL,3),plum=(ST.PLUM,9),cream=(ST.CREAM,5))
class Carpet:
    """a rug lying at `at`, its long side W along `yaw` (degrees). pull(t) metres it has been dragged forwards, lift(t) how high its front edge is held"""
    def __init__(s,at=(0,0),W=1.9,D=1.25,yaw=0.,kind='persian',pull=None,lift=None,z=0.,rep=1,wave=1.):
        s.at,s.W,s.D,s.yaw,s.z,s.wave=V((*at,0)),W,D,math.radians(yaw),z,wave; s.pull=pull or (lambda t:0.); s.lift=lift or (lambda t:0.); s.nx=int(W/.03); s.ny=36
        s.uv=[(i/s.nx,j/s.ny) for i in range(s.nx+1) for j in range(s.ny+1)]; q=lambda i,j:i*(s.ny+1)+j; F=[(q(i,j),q(i+1,j),q(i+1,j+1),q(i,j+1)) for i in range(s.nx) for j in range(s.ny)]
        me=bpy.data.meshes.new('carpet'); me.from_pydata(s.mesh(0).tolist(),[],F); u=me.uv_layers.new()
        for l,lp in zip(u.data,me.loops): a,b=s.uv[lp.vertex_index]; l.uv=((a*rep)%1.0001 if rep>1 else a,b)
        cols,seed=PAL[kind]; m=bpy.data.materials.get('Rug_'+kind) or ST.rug_mat(kind,cols,seed); me.shade_smooth(); me.materials.append(m); s.ob=base.link(bpy.data.objects.new('Carpet',me)); so=s.ob.modifiers.new('s','SOLIDIFY'); so.thickness=.014; so.offset=1
        r=random.Random(1); s.fr=[(e,(k+.5)/150,(-1 if e==0 else 1)*r.uniform(.05,.07),r.gauss(0,.008)) for k in range(150) for e in(0,1)]
        me=bpy.data.meshes.new('fringe'); me.from_pydata(s.fringe(0).tolist(),[],[(4*k,4*k+1,4*k+2,4*k+3) for k in range(len(s.fr))]); me.materials.append(bpy.data.materials.get('Fringe') or mat('Fringe',(.78,.70,.52),.9)); s.fo=base.link(bpy.data.objects.new('Fringe',me))
    def pts(s,a,b,t):
        """a metres from the back edge, b metres from the middle"""
        a=np.asarray(a,float); b=np.asarray(b,float); p=s.pull(t); h=s.lift(t); go=min(1,p/.25)
        L=min(1.0,s.W*.5); u=np.clip((a-(s.W-L))/L,0,1.12); up=h*u**1.7; back=(1-math.sqrt(max(.05,1-(min(h,.95*L)/L)**2)))*L*u if h>0 else 0*u
        x=a-s.W/2+p-back; w=s.wave*go; z=.006+.003*np.sin(a*9+b*4)*np.sin(b*11)+w*(.045+.055*np.abs(np.sin(a*4.6-p*5)))*(1-u*.7)*np.abs(np.sin(a*8.2-p*9+.8*np.sin(b*3)))+up
        c,q=cos(s.yaw),sin(s.yaw); return np.stack([s.at.x+x*c-b*q,s.at.y+x*q+b*c,z+s.z],-1)
    def mesh(s,t): U=np.array(s.uv); return s.pts(U[:,0]*s.W,(U[:,1]-.5)*s.D,t)
    def fringe(s,t):
        E=np.array(s.fr); a=E[:,0]*s.W; b=(E[:,1]-.5)*s.D; o=np.stack([np.stack([a,b-.0022],1),np.stack([a,b+.0022],1),np.stack([a+E[:,2],b+E[:,3]+.0022],1),np.stack([a+E[:,2],b+E[:,3]-.0022],1)],1).reshape(-1,2); v=s.pts(np.maximum(o[:,0],-.07),o[:,1],t); v[:,2]+=.004; return v
    def edge(s,b,t): return V(s.pts([s.W-.02],[b],t)[0])
def held(k,b): 
    """the point on the front edge of a rug (its shot data), for a hand to hold"""
    c=object.__new__(Carpet); d=dict(at=(0,0),W=1.9,D=1.25,yaw=0.,z=0.,wave=1.); d.update({x:y for x,y in k.items() if x in d}); c.at,c.W,c.D,c.yaw,c.z,c.wave=V((*d['at'],0)),d['W'],d['D'],math.radians(d['yaw']),d['z'],d['wave']; c.pull=k.get('pull',lambda t:0.); c.lift=k.get('lift',lambda t:0.); return lambda t:c.edge(b,t)
def lid(): SP.imported(SP.DL+'water_manhole_cover/water_manhole_cover.gltf',(*ST.HOLE,0))
def shop(fps,fr,t0,tk='ad'):
    ST.TK=tk; SP.daylight(); ST.street(fps,fr,t0); lid()
def extras(shot,A,fr,T,key,hide,THING):
    for k in shot.get('rugs',[]):
        c=Carpet(**k)
        if 'pull' in k or 'lift' in k: ST.baked(c.ob,fr,lambda f:c.mesh(T(f))); ST.baked(c.fo,fr,lambda f:c.fringe(T(f)))
    if 'wigfly' in shot:      # the toupee leaves his head: wigfly=(who,t0,velocity)
        w,t0,vel=shot['wigfly']; o=toupee(); a=A[w]; sk=a.p.sk; p0=a.point('Head',V((0,sk['y'],sk['top']-.045)),t0)
        for f in fr: t=T(f); u=max(0,t-t0); key(o,Tr(p0+V(vel)*u+V((0,0,-3.2*u*u)))@R_(a.yaw,'Z')@R_(-5*u,'X')@R_(3*u,'Y'),f)
def book(fps,fr):
    """the end card: the book standing on a Persian rug outside the shop, next to what is left of the salesman"""
    shop(fps,fr,17.,'end'); Carpet((0,.25),2.3,1.5,0)
    m=bpy.data.materials.new('Cover'); m.use_nodes=True; t=m.node_tree; p=t.nodes['Principled BSDF']; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(HERE+'/cover-front.png'); t.links.new(i.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.45; p.inputs['Coat Weight'].default_value=.2; p.inputs['Coat Roughness'].default_value=.3
    w,h,d=.56,.80,.047; b=box((-w/2,0.001,0),(w/2,d,h),M_('Pages',(.90,.88,.82),.8),'book',.002)
    me=bpy.data.meshes.new('cover'); me.from_pydata([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[],[(0,1,2,3)]); u=me.uv_layers.new(); [setattr(u.data[k],'uv',q) for k,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]; me.materials.append(m); c=base.link(bpy.data.objects.new('cover',me))
    bk=box((-w/2,d,0),(w/2,d+.002,h),M_('CoverBack',(.75,.05,.03),.45),'bookback'); M=Tr((-.36,-.02,.022))@R_(.16,'Z')@R_(-.06,'X')
    for o in(b,c,bk): o.matrix_world=M
