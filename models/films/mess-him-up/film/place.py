"""place.py : the street of The Shrimp Dance, by day, all made in code. stop() is the wide pavement with the bus stop; street(names) any other stretch.
The pole has two signs: BUS, and one that says NO LOITERING, which has a poster taped over it. Boombox, bench, open manhole."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix
import base, lrset as LS, town as TW
from base import mat, box, boxes, mesh, lathe, tube, empty, link
from setpieces import text
V=Vector; pi=math.pi; WK=.128; POLE=V((-2.05,4.05,0)); BENCH=V((-3.35,4.75,WK)); SEATN=V((-3.72,4.62,0)); SEATS=V((-2.98,4.62,0)); SGN=V((POLE.x,POLE.y-.045,1.93)); SW,SH_=.74,.92; HOLE=V((2.75,.85,0)); BOX0=V((-1.45,3.55,WK))
HERE=os.path.dirname(os.path.abspath(__file__))
def picture(name,w,h,draw):
    p=f'{HERE}/../t/{name}.png'
    if not os.path.exists(p):
        from PIL import Image,ImageDraw; im=Image.new('RGB',(w,h),(255,255,255)); draw(im,ImageDraw.Draw(im)); os.makedirs(os.path.dirname(p),exist_ok=True); im.save(p+'.part.png'); os.replace(p+'.part.png',p)
    return p
F=lambda s,w='ExtraBold':__import__('PIL.ImageFont',fromlist=['x']).truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
def fit(d,s,w,big=400,wt='ExtraBold'):
    while d.textlength(s,font=F(big,wt))>w: big-=2
    return F(big,wt)
def sign_art(im,d):
    W,H=im.size; d.rectangle((0,0,W,H),fill=(196,14,18)); d.rounded_rectangle((22,22,W-22,H-22),34,fill=(250,248,242)); red=(196,14,18); c=(W/2,H*.29); r=150
    d.ellipse((c[0]-r,c[1]-r,c[0]+r,c[1]+r),outline=red,width=34)       # somebody standing there, crossed out
    d.ellipse((c[0]-24,c[1]-108,c[0]+24,c[1]-60),fill=(20,20,24)); d.rounded_rectangle((c[0]-30,c[1]-52,c[0]+30,c[1]+30),16,fill=(20,20,24)); d.rounded_rectangle((c[0]-26,c[1]+10,c[0]-4,c[1]+104),8,fill=(20,20,24)); d.rounded_rectangle((c[0]+4,c[1]+10,c[0]+26,c[1]+104),8,fill=(20,20,24)); k=r*.70; d.line((c[0]-k,c[1]-k,c[0]+k,c[1]+k),fill=red,width=32)
    d.text((W/2,H*.60),'NO',font=F(150),fill=red,anchor='mm'); d.text((W/2,H*.785),'LOITERING',font=fit(d,'LOITERING',W-90),fill=red,anchor='mm'); d.text((W/2,H*.905),'THANK YOU',font=F(44,'Bold'),fill=(40,40,44),anchor='mm')
def shrimp_art(d,cx,cy,R,col,dark):
    """a curled shrimp, drawn by a detective"""
    for i in range(26,-1,-1):
        a=math.radians(200-i*9.6); u=i/26; r=R*(.36-.24*u); x,y=cx+R*.62*math.cos(a),cy-R*.62*math.sin(a); d.ellipse((x-r,y-r,x+r,y+r),fill=col if i%3 else dark)
    a=math.radians(200); hx,hy=cx+R*.62*math.cos(a),cy-R*.62*math.sin(a); d.ellipse((hx-R*.14,hy-R*.14,hx-R*.02,hy-R*.02),fill=(20,14,14)); 
    for k in(0,1): d.arc((hx-R*1.0,hy-R*(1.15+.25*k),hx+R*.5,hy+R*.2),200,330,fill=dark,width=9)
    for k in range(5): a=math.radians(175-k*28); x,y=cx+R*.34*math.cos(a),cy-R*.34*math.sin(a); d.line((x,y,x+R*.12,y+R*.20),fill=dark,width=11)
def poster_art(im,d):
    W,H=im.size; d.rectangle((0,0,W,H),fill=(255,214,60)); d.rectangle((16,16,W-16,H-16),outline=(30,60,120),width=10); b=(30,60,120); d.text((W/2,H*.115),'THE',font=F(92),fill=b,anchor='mm'); d.text((W/2,H*.235),'SHRIMP',font=fit(d,'SHRIMP',W-90),fill=(206,50,24),anchor='mm'); d.text((W/2,H*.375),'DANCE',font=fit(d,'DANCE',W-90),fill=(206,50,24),anchor='mm'); shrimp_art(d,W*.52,H*.645,W*.25,(236,104,66),(178,44,24)); d.text((W/2,H*.905),'EVERYBODY WELCOME',font=fit(d,'EVERYBODY WELCOME',W-90),fill=b,anchor='mm')
def imat(name,p,rough=.6,**k):
    m=bpy.data.materials.get(name)
    if m: return m
    m=mat(name,(1,1,1),rough,**k); t=m.node_tree; n=t.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(p,check_existing=True); t.links.new(n.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); return m
def board(name,w,h,m,nx=1,nz=1):
    """a flat picture, middle at the origin, facing -Y"""
    P=[(-w/2+w*i/nx,0,-h/2+h*j/nz) for j in range(nz+1) for i in range(nx+1)]; o=mesh(name,P,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)],m,nx>1); u=o.data.uv_layers.new()
    for l,lp in zip(u.data,o.data.loops): i,j=lp.vertex_index%(nx+1),lp.vertex_index//(nx+1); l.uv=(i/nx,j/nz)
    return o
def pole():
    m=mat('PoleM',(.30,.32,.33),.35,.8); lathe([(.10,WK),(.10,WK+.05),(.032,WK+.07),(.032,3.05),(0,3.07)],m,20,'pole').location=(POLE.x,POLE.y,0); b=mat('BusBlue',(.015,.12,.42),.4); w=mat('BusWhite',(.9,.9,.88),.5)
    e=empty('bus',(POLE.x,POLE.y-.05,2.76)); box((-.30,-.012,-.21),(.30,.012,.21),b,'busb',.01,e); t=text('BUS',(0,-.016,.0),.26,w); t.parent=e
    s=empty('sign',tuple(SGN)); box((-SW/2-.008,.004,-SH_/2-.008),(SW/2+.008,.018,SH_/2+.008),mat('SignEdge',(.55,.55,.56),.4,.8),'signb',.004,s); o=board('signface',SW,SH_,imat('SignFace',picture('sign',740,920,sign_art),.35)); o.parent=s
    for z in(-.40,.40): q=lathe([(0,0),(.012,0),(.012,.006),(0,.008)],mat('Bolt',(.6,.6,.6),.3,1.),10,'bolt',s); q.rotation_euler=(pi/2,0,0); q.location=(0,-.002,z)
    return s
class Poster:
    """the dance poster. Taped over the sign; swing(t) lets the top go, fall(t) seconds since it let go altogether"""
    W,H=.66,.80
    def __init__(s):
        s.o=board('poster',s.W,s.H,imat('PosterFace',picture('poster',660,800,poster_art),.7),10,24); s.P=np.array([v.co for v in s.o.data.vertices]); s.o.location=SGN+V((.012,-.022,-.012)); s.t=[]; tm=mat('Tape',(.86,.84,.74),.35,Alpha=.75)
        for sx in(-1,1):
            for sz in(-1,1): q=box((-.055,-.004,-.02),(.055,.0,.02),tm,'tape'); q.location=s.o.location+V((sx*(s.W/2-.02),-.002,sz*(s.H/2-.02))); q.rotation_euler=(0,sx*sz*.75,0); s.t.append(q)
    def set(s,curl=0.,drop=None,turn=.02):
        """curl 0..1: the paper peels forward from the top; drop: seconds since it came off"""
        P=s.P.copy(); u=(P[:,2]+s.H/2)/s.H; a=curl*2.5*np.clip(u-.05,0,1)
        if curl>0:       # roll it forwards, row by row, keeping its length
            zs=np.linspace(0,1,60)*s.H; an=curl*2.6*np.clip(zs/s.H-.0,0,1)**1.3; y=-np.cumsum(np.sin(an))*(zs[1]-zs[0]); z=np.cumsum(np.cos(an))*(zs[1]-zs[0]); P[:,1]=np.interp(u*s.H,zs,y); P[:,2]=np.interp(u*s.H,zs,z)-s.H/2
        o=V((.012,-.022,-.012)); r=turn
        if drop is not None:
            d=max(0,drop); o=o+V((.16*math.sin(d*5.2)*min(1,d*3),-.10-.35*min(1,d*1.6)-.05*math.sin(d*7),-min(1.62,.35*d+1.05*d*d))); P[:,1]+=.05*np.sin(P[:,0]*7+d*9)*min(1,d*4); r=.5*math.sin(d*5.2+1)*min(1,d*3)
        s.o.data.vertices.foreach_set('co',P.astype(np.float32).ravel()); s.o.data.update(); s.o.location=SGN+o; s.o.rotation_euler=(0 if drop is None else -.9*min(1,max(0,drop)*1.3),r,0)
        for q in s.t: q.hide_render=curl>.02 or drop is not None
def bench():
    w=mat('BenchW',(.36,.17,.06),.55); i=mat('BenchI',(.02,.03,.03),.45,.6); e=empty('bench',tuple(BENCH)); it=[]
    for k in range(4): it.append(((-.86,-.24+.125*k,.43),(.86,-.135+.125*k,.465),0))
    for k in range(3): it.append(((-.86,.255+.02*k,.56+.125*k),(.86,.285+.02*k,.66+.125*k),0))
    for x in(-.72,.0,.72): it+=[((x-.025,-.20,0),(x+.025,-.15,.43),1),((x-.025,.20,0),(x+.025,.25,.43),1),((x-.025,-.24,.40),(x+.025,.27,.43),1),((x-.025,.26,.43),(x+.025,.30,.90),1)]
    boxes(it,[w,i],'benchm',.006,e); return e
class Boombox:
    """an enormous one. Origin under its middle, faces -Y, .84 wide"""
    def __init__(s):
        r=mat('BoxR',(.62,.035,.025),.28,Coat_Weight=.6); k=mat('BoxK',(.015,.015,.017),.4); si=mat('BoxS',(.62,.62,.62),.22,1.); s.e=empty('boombox'); s.e.rotation_mode='QUATERNION'; ye=mat('BoxY',(1.,.66,.05),.4,emit=1.2); s.cone=[]
        box((-.42,-.11,.03),(.42,.11,.44),r,'case',.03,s.e); box((-.40,-.118,.045),(.40,-.10,.425),k,'front',.012,s.e)
        for sx in(-1,1):
            c=empty('spk',(sx*.255,-.120,.20),0,); c.parent=s.e; q=lathe([(.132,.0),(.140,.012),(.128,.020),(.120,.012)],si,40,'rim',c); q.rotation_euler=(pi/2,0,0); d=lathe([(0,.012),(.030,.014),(.038,.004),(.112,.014),(.120,.006)],mat('Cone',(.045,.045,.05),.6),40,'cone',c,False); d.rotation_euler=(pi/2,0,0); s.cone.append(d); b=box((sx*.255-.10,-.122,.365),(sx*.255+.10,-.112,.40),si,'grille',.003,s.e)
        box((-.10,-.128,.13),(.10,-.112,.27),mat('Deck',(.10,.10,.11),.2,.5),'deck',.006,s.e); box((-.075,-.132,.165),(.075,-.124,.24),mat('Tape_',(.85,.80,.66),.5),'cassette',.003,s.e)
        for sx in(-1,1): q=lathe([(0,.0),(.016,.0),(.016,.006),(0,.007)],k,16,'reel',s.e); q.rotation_euler=(pi/2,0,0); q.location=(sx*.035,-.131,.205)
        for j in range(5): box((-.095+.039*j,-.140,.085),(-.062+.039*j,-.112,.115),si if j!=2 else ye,'key',.003,s.e)
        s.led=[]
        for j in range(8): s.led.append(box((-.092+.0235*j,-.123,.31+.0*j),(-.076+.0235*j,-.114,.345),mat(f'Led{j}',(.05,.9,.15) if j<5 else (1,.35,.02),.4,emit=3.),'led',0,s.e))
        tube([(-.36,0,.43),(-.36,0,.56),(-.33,0,.60),(.33,0,.60),(.36,0,.56),(.36,0,.43)],.016,si,12,'handle',s.e); tube([(.30,.06,.44),(.42,.10,1.02)],.004,si,8,'aerial',s.e)
    def tick(s,f,amp,b):
        """amp 0..1, b: beats"""
        q=math.exp(-(b%1)*3.2)*amp
        for d in s.cone: d.location=(0,-.022*q,0); d.scale=(1+.05*q,)*2+(1,); d.keyframe_insert('location',frame=f); d.keyframe_insert('scale',frame=f)
        n=8*amp*(.35+.65*q)+math.sin(b*9)*amp
        for j,o in enumerate(s.led): o.hide_render=j>=n; o.keyframe_insert('hide_render',frame=f)
def manhole(at,lid=None):
    """an open manhole and its lid beside it"""
    dk=mat('Shaft',(.004,.004,.004),1.); n=48; mesh('hole',[(at[0],at[1],at[2]+.006)]+[(at[0]+.34*math.cos(a*2*pi/n),at[1]+.34*math.sin(a*2*pi/n),at[2]+.006) for a in range(n)],[(0,1+i,1+(i+1)%n) for i in range(n)],dk,False)
    a,b=LS.cover(); b.location=(at[0],at[1],at[2]+.002); a.location=(at[0]+(lid or (.78,.12))[0],at[1]+(lid or (.78,.12))[1],at[2]+.004); a.rotation_euler=(0,.0,.4); return a
def sky(res,spp,**k): return LS.sky(res,spp,**k)
def street(res,spp,names,ys=4.9,x=(-14,14),near=False,mid=0.,seed=2,props=True,sky_=None):
    TW.YS=ys; sky(res,spp,**(sky_ or {})); TW.town(x[0],x[1],0,names,near=near,mid=mid,seed=seed,props=props)
def stop(res,spp,near=False,hole=True):
    street(res,spp,['CLOCKS','SOLE MATES','SANDWICHES','HATS AND LIDS','SOUP'],6.6,(-16,16),near,-1.6,props=False)
    for x in(-7.4,7.6): o=LS.lamp()[0]; o.location=(x,2.5,WK)
    for x in(4.9,-5.6): p=LS.planter()[0]; p.location=(x,6.05,WK)
    bench(); s=pole(); hole and manhole(tuple(HOLE)); return s
