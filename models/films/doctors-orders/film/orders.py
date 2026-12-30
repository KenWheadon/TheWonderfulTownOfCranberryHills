"""orders.py : what DOCTOR'S ORDERS needs in the examination room: the flip chart with its four orders, a palm that can be cut down, a saw, ten pounds, a glass cabinet, a curtain with something going on behind it, a carrot, a great many bags, and a clown in the shape of a triangle.
Things that move take do=[thing(...)] in shots.py; each returns a function of R (film.py): R.fr pictures, R.T(f) seconds, R.key, R.hide, R.A people."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix, Quaternion
import base, street as ST, setpieces as SP, opinion as O, oldcast as OC
from base import mat, box, boxes, mesh, lathe, tube, empty, link
from motion import smooth, curve
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x); HERE=os.path.dirname(os.path.abspath(__file__)); GEN=HERE+'/gen/'; os.makedirs(GEN,exist_ok=True)
F=lambda s,w='ExtraBold':__import__('PIL.ImageFont',fromlist=['x']).truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
def M_(n,*a,**k): return bpy.data.materials.get(n) or mat(n,*a,**k)
def picture(name,w,h,draw,mode='RGB',bg=(255,255,255)):
    p=f'{GEN}ord_{name}.png'
    if not os.path.exists(p):
        from PIL import Image,ImageDraw; im=Image.new(mode,(w,h),bg); draw(im,ImageDraw.Draw(im)); im.save(p+f'.{os.getpid()}.png'); os.replace(p+f'.{os.getpid()}.png',p)
    return p
def imat(name,path,rough=.5,alpha=False):
    m=bpy.data.materials.get(name)
    if m: return m
    m=mat(name,(1,1,1),rough); t=m.node_tree; p=t.nodes['Principled BSDF']; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(path,check_existing=True); t.links.new(i.outputs[0],p.inputs['Base Color'])
    if alpha: t.links.new(i.outputs[1],p.inputs['Alpha'])
    return m
def board(name,w,h,m,parent=None,top=False):
    """a picture standing up, facing -Y, its middle (top: its top edge) at the origin"""
    z=-h/2 if top else 0; o=mesh(name,[(-w/2,0,z-h/2),(w/2,0,z-h/2),(w/2,0,z+h/2),(-w/2,0,z+h/2)],[(0,1,2,3)],m,False,parent); u=o.data.uv_layers.new()
    for l,q in zip(u.data,((0,0),(1,0),(1,1),(0,1))): l.uv=q
    return o
# ------------------------------------------------------------------ where things are
X0,X1,Y1=-3.1,3.1,2.4; TZ=.80; TX=(-1.18,.16); SIT=(-.45,.66); CAB=(.16,2.40,1.95); POST=(-.92,2.385,1.97); PALM=(.86,1.30); CUT=.80; CHART=(2.02,1.02); CYAW=14; BX=(-3.0,-1.38); BY=1.60; TRI=(-2.02,.92)
# ------------------------------------------------------------------ the flip chart
PAGES=dict(cover=("DOCTOR'S",'ORDERS'),p1=('CUT','DOWN'),p2=('DROP','10','POUNDS'),p3=('WATCH','WHAT','YOU EAT'),p4=('GET IN','SHAPE'),end=())
PW,PH=.98,1.26
def page_art(k):
    def dr(im,d):
        W,H=im.size; d.rectangle((0,0,W,H),fill=(250,248,240)); ink,red=(22,26,40),(200,16,28); L=PAGES[k]
        for i in range(11): x=W*(i+.5)/11; d.ellipse((x-11,16,x+11,38),fill=(70,72,78))
        if k=='end': return
        if k=='cover': d.rounded_rectangle((W/2-70,120,W/2+70,400),14,fill=red); d.rounded_rectangle((W/2-140,190,W/2+140,330),14,fill=red); ys=(620,850); size=208
        else: d.text((W/2,110),"DOCTOR'S ORDERS",font=F(64,'Bold'),fill=(120,124,140),anchor='mm'); d.text((90,205),'No. '+k[1],font=F(92,'Black'),fill=red,anchor='lm'); n=len(L); size=330 if n==2 else 262; ys=[205+ (150 if n==3 else 205)+i*(size*.93) for i in range(n)]
        for t,y in zip(L,ys):
            z=size
            while d.textlength(t,font=F(z,'Black'))>W-110: z-=4
            d.text((W/2,y),t,font=F(z,'Black'),fill=ink,anchor='mm')
        if k!='cover': d.rounded_rectangle((W/2-92,H-262,W/2+92,H-78),18,outline=ink,width=16)
    return picture('page_'+k,1000,1286,dr)
def tick_art(im,d): d.line((70,250,190,370,430,70),fill=(214,10,24,255),width=62,joint='curve'); [d.ellipse((x-31,y-31,x+31,y+31),fill=(214,10,24,255)) for x,y in((70,250),(190,370),(430,70))]
def chart(states=((-9,'cover'),),ticks=(),shake=0.,at=CHART,yaw=CYAW,title=False):
    """states=((second, page), ...): the page before is thrown over the top at that second. ticks=((second, page), ...)"""
    def go(R):
        e=empty('easel',(*at,0),-yaw); s=O.steel(); w=M_('EaselW',(.30,.34,.40),.4); top=1.98
        box((-PW/2-.03,.015,top-PH-.05),(PW/2+.03,.045,top+.05),w,'back',.006,e); box((-PW/2-.03,-.02,top-.005),(PW/2+.03,.05,top+.055),s,'clamp',.006,e); [tube([(sx*.30,.05,top),(sx*.44,.10,0)],.014,s,8,'leg',e) for sx in(-1,1)]; tube([(0,.05,top),(0,.55,0)],.014,s,8,'leg',e); box((-.40,-.07,top-PH-.075),(.40,.02,top-PH-.05),s,'tray',.004,e)
        order=['cover','p1','p2','p3','p4','end']; used=[k for _,k in states]; i0=order.index(used[0]); seq=order[i0:]
        for n,k in enumerate(seq):
            m=imat('Page_'+k,page_art(k),.75); o=board('page_'+k,PW,PH,m,e,True); o.location=(0,-.001-.0016*(len(seq)-n),top); go_t=[t for t,p in states if order.index(p)>order.index(k)]; tg=min(go_t) if go_t else None
            tk=[t for t,p in ticks if p==k]
            if tk: q=board('tick',.30,.30,imat('Tick',picture('tick',500,440,tick_art,'RGBA',(255,255,255,0)),.5,True),o); q.location=(.03,-.0045,-PH*(1286-160)/1286); [R.hide(q,R.T(f)>=tk[0] and (tg is None or R.T(f)<tg+.2),f) for f in R.fr]
            if tg is not None:
                for f in R.fr: u=min(1,max(0,(R.T(f)-tg)/.30)); o.rotation_euler=(-3.3*u*u*(3-2*u),0,0); o.keyframe_insert('rotation_euler',frame=f); o.hide_render=u>=1; o.keyframe_insert('hide_render',frame=f)
        if ticks or shake:
            for f in R.fr: t=R.T(f); a=sum(math.exp(-(t-b)*7)*sin((t-b)*42) for b,_ in ticks if t>=b)*.006; e.rotation_euler=(a,0,math.radians(-yaw)); e.keyframe_insert('rotation_euler',frame=f)
    return go
def onchart(u,v,at=CHART,yaw=CYAW,out=.03):
    """a place on the page: u from -1 (left) to 1, v from 0 (top) to 1"""
    return V((*at,0))+R_(math.radians(-yaw),'Z')@V((u*PW/2,-out,1.98-v*PH))
# ------------------------------------------------------------------ the room
def poster_art(im,d):
    W,H=im.size; d.rectangle((0,0,W,H),fill=(252,246,226)); d.rectangle((0,0,W,150),fill=(30,92,170)); d.text((W/2,78),'KNOW YOUR SHAPES',font=F(84,'Black'),fill=(255,255,255),anchor='mm'); f=F(66,'Black'); k=(30,30,40)
    a,b=W*.27,W*.73; y1,y2=365,815; d.ellipse((a-135,y1-135,a+135,y1+135),fill=(222,40,40)); d.rectangle((b-125,y1-125,b+125,y1+125),fill=(40,120,220)); d.polygon(((a,y2-150),(a-165,y2+130),(a+165,y2+130)),fill=(245,150,10)); d.polygon(((b-75,y2-110),(b+75,y2-110),(b+165,y2+130),(b-165,y2+130)),fill=(40,160,80))
    for x,y,t in((a,y1+190,'CIRCLE'),(b,y1+190,'SQUARE'),(a,y2+185,'TRIANGLE'),(b,y2+185,'TRAPEZOID')): d.text((x,y),t,font=f,fill=k,anchor='mm')
def cabinet(R,bag=(0,99),door=None):
    """glass doors, a red cross, one bag. bag=(from, to) seconds it is in there; door: function of the time, degrees"""
    x,y,z=CAB; w=M_('CabW',(.86,.87,.86),.35); g=M_('CabG',(.85,.93,.95),.05,Alpha=.03); r=M_('CabR',(.70,.02,.03),.4); hw,hh,dp=.31,.30,.24; e=empty('cab',(x,y,z))
    boxes([((-hw,-dp,-hh),(hw,0,-hh+.03),0),((-hw,-dp,hh-.03),(hw,0,hh+.13),0),((-hw,-dp,-hh+.031),(-hw+.03,0,hh-.031),0),((hw-.03,-dp,-hh+.031),(hw,0,hh-.031),0),((-hw+.031,-.02,-hh+.031),(hw-.031,0,hh-.031),1)],[w,M_('CabIn',(.78,.84,.86),.6,0.,.12)],'cabb',0,e); boxes([((-.018,-dp-.008,hh-.005),(.018,-dp,hh+.105),0),((-.055,-dp-.0075,hh+.032),(-.0181,-dp,hh+.068),0),((.0181,-dp-.0075,hh+.032),(.055,-dp,hh+.068),0)],[r],'cross',0,e)
    d=empty('door',(-hw,-dp,0)); d.parent=e; boxes([((0,-.024,-hh+.036),(.035,-.002,hh-.056),0),((2*hw-.035,-.024,-hh+.036),(2*hw,-.002,hh-.056),0),((0,-.024,-hh),(2*hw,-.002,-hh+.035),0),((0,-.024,hh-.055),(2*hw,-.002,hh-.02),0),((.03,-.012,-hh+.03),(2*hw-.03,-.010,hh-.05),1),((2*hw-.026,-.045,-.035),(2*hw-.010,-.02,.035),2)],[w,g,O.steel()],'doorb',0,d)
    for i,(px,c) in enumerate(((-.235,(.50,.16,.03)),(.235,(.08,.30,.50)))): q=lathe([(0,0),(.030,0),(.030,.10),(.014,.125),(.014,.15),(0,.15)],M_('Bot%d'%i,c,.2),20,'bot',e); q.location=(px,-.13,-hh+.03)
    b=bagob(); b.parent=e; b.rotation_mode='QUATERNION'
    for f in R.fr: t=R.T(f); R.key(b,Tr((0,-.13,-hh+.03+.235))@R_(-.06,'X'),f,1.62); R.hide(b,bag[0]<=t<bag[1],f)
    if door:
        for f in R.fr: d.rotation_euler=(0,0,-math.radians(door(R.T(f)))); d.keyframe_insert('rotation_euler',frame=f)
def table(paper=True):
    s=O.steel(); v=M_('Vinyl',(.05,.17,.25),.35); a,b=TX; y0,y1=.36,1.00; box((a,y0,TZ-.11),(b,y1,TZ-.004),v,'pad',.025); boxes([((a+.03,y0+.04,.36),(b-.03,y1-.03,TZ-.11),0),((a+.10,y0+.032,.44),((a+b)/2-.02,y0+.042,TZ-.15),1),(((a+b)/2+.02,y0+.032,.44),(b-.10,y0+.042,TZ-.15),1)],[M_('CabW',(.86,.87,.86),.35),M_('DrawerF',(.60,.66,.66),.4)],'cab',.008); [box((x,y,0),(x+.05,y+.05,.36),s) for x in(a+.06,b-.11) for y in(y0+.07,y1-.12)]
    paper and box((-.80,y0-.004,TZ-.003),(-.10,y1+.004,TZ),M_('RollPaper',(.84,.84,.80),.9))
def room(R,view='W',bag=(0,99),door=None,poster=True,cab=True):
    wl=M_('ClinicW',(.40,.62,.57),.85); fl=O.tiles('ClinicF',(.70,.69,.62),(.56,.60,.56),2.,2.) ; low=M_('Skirt',(.80,.80,.74),.6); w=bpy.data.worlds.new('W'); sc=bpy.context.scene; sc.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(.95,.98,1.,1); b.inputs[1].default_value=.42
    t=fl.node_tree; br=[n for n in t.nodes if n.type=='TEX_BRICK'][0]; [t.links.remove(l) for l in list(br.inputs['Vector'].links)]; g=[n for n in t.nodes if n.type=='NEW_GEOMETRY'][0]; t.links.new(g.outputs['Position'],br.inputs['Vector'])
    S=[box((X0,-5,-.05),(X1,Y1,0),fl,'floor'),box((X0,Y1,0),(X1,Y1+.1,3.0),wl,'wall'),box((X0-.1,-5,0),(X0,Y1,3.),wl,'wl'),box((X1,-5,0),(X1+.1,Y1,3.),wl,'wr'),box((X0,-5,3.),(X1,Y1,3.05),M_('CeilW',(.75,.75,.72),.9),'ceil'),box((X0,Y1-.03,0),(X1,Y1,.86),low,'wains'),box((X0,Y1-.05,.86),(X1,Y1,.91),M_('RailW',(.30,.20,.12),.5),'rail')]
    if view!='W': S.append(box((X0,-5.1,0),(X1,-5,3.),wl,'wb'))
    for o in S: o.visible_shadow=False
    table()
    if poster: x,y,z=POST; box((x-.35,y-.012,z-.45),(x+.35,y+.012,z+.45),M_('PostF',(.12,.07,.04),.5)); q=board('poster',.64,.832,imat('Poster',picture('poster',1000,1300-220,poster_art),.7)); q.location=(x,y-.015,z)
    if cab: cabinet(R,bag,door)
    import gear as G
    A=lambda *a:G.area(*a); A((-.4,-.6,2.95),(-.3,.6,.9),1.8,78,(1.,.96,.90)); A((1.8,-1.2,2.8),(1.6,.8,1.3),1.4,46,(1.,.97,.92)); A((-2.4,-1.4,2.8),(-1.9,.9,1.),1.4,42,(1.,.95,.88))
# ------------------------------------------------------------------ the curtain
def curtain(open_=None,bumps=()):
    """open_: function of the time, 0 shut to 1 pulled aside. bumps=((second, x -1..1, z, size, how far), ...): elbows, or worse"""
    def go(R):
        s=O.steel(); a,b=BX; m=O.fabric('Curtain',(.10,.22,.50),.9,300,.3); tube([(a-.05,BY,2.32),(b,BY,2.32),(b,BY,2.4)],.016,s,8,'rail'); tube([(b,BY,2.32),(b,Y1,2.32)],.016,s,8,'rail'); n,k=150,26; z0,z1=.10,2.30
        for side in(0,1):
            L=(b-a) if side==0 else (Y1-BY); m_=n if side==0 else 60; U=np.linspace(0,1,m_+1); Z=np.linspace(z0,z1,k+1); P0=np.array([[(u*L,.045*sin(u*L*38)+.02*sin(u*L*17+1),z) for u in U] for z in Z]).reshape(-1,3); Fc=[(i*(m_+1)+j,i*(m_+1)+j+1,(i+1)*(m_+1)+j+1,(i+1)*(m_+1)+j) for i in range(k) for j in range(m_)]; o=mesh('curtain',P0,Fc,m,True)
            if side: o.location=(b,BY,0); o.rotation_euler=(0,0,pi/2); continue
            o.location=(a,BY,0); o.shape_key_add(name='Basis'); Q=P0.copy(); Q[:,0]=P0[:,0]*.17+.0; Q[:,1]=P0[:,1]*2.1; ko=o.shape_key_add(name='open'); ko.data.foreach_set('co',Q.astype(np.float32).ravel()); K=[]
            for i,(t0,x,z,r,far) in enumerate(bumps): Q=P0.copy(); q=np.exp(-(((P0[:,0]-L*(x+1)/2)/r)**2+((P0[:,2]-z)/r)**2)); Q[:,1]=P0[:,1]*(1-.7*q)-far*q; kb=o.shape_key_add(name=f'b{i}'); kb.slider_min=-1; kb.data.foreach_set('co',Q.astype(np.float32).ravel()); K.append((t0,kb))
            for f in R.fr:
                t=R.T(f); ko.value=ev_(open_,t); ko.keyframe_insert('value',frame=f)
                for t0,kb in K: u=t-t0; kb.value=0 if u<0 else min(1,u/.07)*math.exp(-u*3.2)*(1+.35*sin(u*26)*math.exp(-u*4)) ; kb.keyframe_insert('value',frame=f)
    return go
def ev_(v,t): return 0. if v is None else v(t) if callable(v) else v
# ------------------------------------------------------------------ the palm
def palm(state='up',fall=None,left=11,trunk=1.):
    """state: up | falling (fall=second it goes) | down | gone. left: fronds that nobody has eaten yet (number or function of the time)"""
    def go(R):
        x,y=PALM; pot=M_('PotT',(.55,.20,.08),.6); e=empty('pot',(x,y,0)); lathe([(0,0),(.17,0),(.21,.30),(.235,.30),(.235,.36),(.20,.36),(.19,.31),(0,.31)],pot,36,'pot',e,False); lathe([(0,.315),(.19,.315)],M_('Soil',(.05,.03,.02),.95),24,'soil',e,False)
        bk=M_('Bark',(.30,.17,.07),.9); bk2=M_('Bark2',(.20,.11,.045),.9); cutm=M_('CutW',(.80,.60,.34),.7); r0=.052
        def stem(z0,z1,par,off=0.):
            P=[];n=int((z1-z0)/.028); prof=[]
            for i in range(n+1): z=z0+(z1-z0)*i/n; prof+=[(r0*(1.12 if i%2 else .96),z)]
            lathe(prof,bk,18,'stem',par,True)
        stem(.30,CUT if state!='up' else 1.52,e)
        if state!='up': q=lathe([(0,0),(r0*.98,0)],cutm,18,'cut',e,False); q.location=(0,0,CUT+.003)
        if state=='gone': return
        t_=empty('top',(x,y,CUT if state!='up' else 0)); g=[M_('Frond%d'%i,c,.5) for i,c in enumerate(((.05,.24,.035),(.09,.33,.05),(.035,.18,.03)))]; r=random.Random(7); z1=1.52-(CUT if state!='up' else 0); FR=[]
        if state!='up' and trunk>.05: stem(.0+ (1-trunk)*z1,z1,t_); q=lathe([(0,0),(r0*.98,0)],cutm,18,'cut',t_,False); q.location=(0,0,(1-trunk)*z1-.003)
        for i in range(11):
            a=i*2.4; ln=r.uniform(.42,.56); up=r.uniform(.30,.95); P=[];Fc=[];n=16; sp=[V((cos(a)*ln*u*(1-.10*u),sin(a)*ln*u*(1-.10*u),up*.42*u-.62*u*u*(1.1-up*.4))) for u in np.linspace(0,1,n+1)]
            for j in range(1,n+1):
                p=sp[j]; d=(sp[j]-sp[j-1]).normalized(); sd=d.cross(V((0,0,1))).normalized(); w=.17*sin(pi*(.12+.86*j/n))**.8; 
                for s in(-1,1): b=len(P); q=p+sd*s*w+d*.075-V((0,0,.05*w/.17)); c=d*.011; P+=[p-c,p+c,q]; Fc.append((b,b+1,b+2))
            o=mesh('frond',P,Fc,g[i%3],False,t_); o.location=(0,0,z1); tube([tuple(p) for p in sp],.0055,g[2],6,'rib',o); FR.append(o)
        for f in R.fr:
            t=R.T(f); u=1. if state=='down' else 0.
            if state=='falling' and fall is not None: w=max(0,(t-fall)/1.05); u=min(1,w**2.3); u-= .05*abs(sin((w-1)*9))*math.exp(-(w-1)*5) if w>1 else 0
            if state!='up':
                M=Tr(V((x-.04*u,y-.34*u,CUT+(.055-CUT)*u**1.7)))@R_(-.12,'Z')@R_(u*(pi/2-.03),'X')@R_(.12,'Z'); t_.rotation_mode='QUATERNION'; R.key(t_,M,f)
            n=left(t) if callable(left) else left
            for i,o in enumerate(FR): R.hide(o,i<n,f)
    return go
# ------------------------------------------------------------------ a saw, ten pounds, a carrot
def saw():
    e=empty('saw'); e.rotation_mode='QUATERNION'; s=M_('SawS',(.70,.72,.74),.22,1.); w=M_('SawH',(.62,.10,.02),.4); n=44; L=.62; P=[(0,0,.055),(L,0,.020)]; T=[]
    for i in range(n+1): u=i/n; T.append((L*(1-u),0,-.045-.018*(i%2)*1.+.012*(1-u)*0))
    q=mesh('blade',P+T,[tuple(range(len(P)+len(T)))],s,False,e); q.modifiers.new('s','SOLIDIFY').thickness=.004; tube([(.02,0,.05),(-.05,0,.075),(-.12,0,.045),(-.135,0,-.02),(-.10,0,-.07),(-.03,0,-.065),(.02,0,-.04)],.019,w,10,'grip',e); return e
def saws(M,t0=-9,t1=99,size=1.):
    """M(t,R): blade along X, teeth down"""
    def go(R):
        o=saw()
        for f in R.fr: t=R.T(f); R.key(o,M(t,R),f,size); [R.hide(c,t0<=t<t1,f) for c in o.children]
    return go
def dumbbell():
    e=empty('bell'); e.rotation_mode='QUATERNION'; k=M_('BellK',(.030,.032,.040),.45); s=O.steel(); w=M_('BellW',(.95,.80,.10),.5); tube([(-.085,0,0),(-.04,0,0),(.04,0,0),(.085,0,0)],[.017,.021,.021,.017],s,14,'bar',e)
    for sx in(-1,1):
        q=lathe([(0,0),(.070,0),(.086,.014),(.086,.076),(.070,.09),(0,.09)],k,6,'head',e); q.rotation_euler=(0,sx*pi/2,0); q.location=(sx*.075,0,0); q.data.shade_flat()
        for yaw in(0,): t=SP.text('10',(sx*.120,-.0765,.012),.066,w,(90,0,0),.0006); t.parent=e; t=SP.text('LB',(sx*.120,-.0765,-.036),.036,w,(90,0,0),.0006); t.parent=e
    return e
def bell(M,size=1.5):
    """M(t,R) its middle, the bar along X, the numbers towards -Y"""
    def go(R):
        o=dumbbell(); [R.key(o,M(R.T(f),R),f,size) for f in R.fr]
    return go
def carrot(M,bite=99.,t1=99,size=1.):
    """tip along +X at .11; bitten at a second"""
    def go(R):
        o_=M_('Carrot',(.90,.24,.012),.5); g=M_('CarrotG',(.08,.34,.04),.6); e=empty('carrot'); e.rotation_mode='QUATERNION'; pr=lambda x:.021*(1-((x+.10)/.215))**.55*(1+.05*sin(x*260)); P=lambda a,b:[(pr(x) if x<b-1e-6 or b<.11 else .0,x) for x in np.linspace(a,b,18)]
        A=lathe([(0,-.100)]+P(-.10,.035),o_,18,'body',e,True); B=lathe(P(.035,.112),o_,18,'tip',e,True); [setattr(q,'rotation_euler',(0,pi/2,0)) for q in(A,B)]; r=random.Random(2)
        for i in range(9): a=i*.7; tube([(-.10,0,0),(-.135,.012*cos(a),.012*sin(a)),(-.19,.045*cos(a)*r.uniform(.6,1),.045*sin(a)*r.uniform(.6,1))],[.0025,.002,.0045],g,6,'leaf',e)
        for f in R.fr: t=R.T(f); R.key(e,M(t,R),f,size); [R.hide(c,t<t1,f) for c in e.children]; R.hide(B,t<bite and t<t1,f)
    return go
# ------------------------------------------------------------------ bags
def bag_png():
    """the everyday bag, in the orange of what is in it"""
    p=GEN+'ord_bag.png'
    if os.path.exists(p): return p
    from PIL import Image
    a=np.asarray(Image.open(ST.bag_png()).convert('HSV')).astype(int).copy(); h,s,v=a[...,0],a[...,1],a[...,2]; m=(s>120)&((h<22)|(h>235))&(v>90); a[...,0]=np.where(m,np.clip(np.where(h>200,0,h)+17,0,40),h); a[...,2]=np.where(m,np.clip(v*1.12,0,255),v); Image.fromarray(a.astype(np.uint8),'HSV').convert('RGB').save(p); return p
def bagob(full=1.): me=ST.bag_mesh(full); o=link(bpy.data.objects.new('bag',me)); me.materials.clear(); me.materials.append(imat('BagOrange',bag_png(),.3)); o.rotation_mode='QUATERNION'; return o
def held(who='c',S='Left',t0=-9,t1=99,size=1.35,full=1.,off=(.0,-.02,.085),yaw=0.,tip=0.):
    def go(R):
        o=bagob(full); a=R.A[who]
        for f in R.fr: t=R.T(f); g=a.grip(S,t).translation; Q=a.world(t).to_3x3().to_4x4(); R.key(o,Tr(g)@Q@R_(math.radians(yaw),'Z')@R_(tip,'Y')@Tr(off)@R_(.12,'X'),f,size); R.hide(o,t0<=t<t1,f)
    return go
def bagat(M,t0=-9,t1=99,size=1.35,full=1.):
    def go(R):
        o=bagob(full); [(R.key(o,M(R.T(f),R),f,size),R.hide(o,t0<=R.T(f)<t1,f)) for f in R.fr]
    return go
def puffat(when,who='c',S='Right',k=1.9):
    """a Cheeto in the fingers while when(t)"""
    def go(R):
        o=link(bpy.data.objects.new('bit',ST.puff_mesh(2))); a=R.A[who]
        for f in R.fr: t=R.T(f); G,P=a.solve(t); W=a.world(t); tp=lambda b:W@(P[S+b]+G[S+b]@(a.tail[S+b]-a.head[S+b])); R.key(o,Tr((tp('HandIndex3')+tp('HandThumb3'))/2)@R_(.6,'Y')@R_(1.,'Z'),f,k); R.hide(o,bool(when(t)),f)
    return go
def avalanche(L,who='c',floor=0.,lap=None,size=1.15,seed=4):
    """bags that leave somebody. L=((second, from, sideways, forward, up), ...); from: wig, neck, left, right. They land on the floor and stay there; crumbs fly"""
    def go(R):
        a=R.A[who]; r=random.Random(seed); ps=[ST.puff_mesh(i) for i in range(4)]
        def src(k,t):
            G,P=a.solve(t); W=a.world(t)
            if k=='wig': return W@(P['Head']+G['Head']@V((r.uniform(-.09,.09),-.02,.26)))
            if k=='neck': return W@(P['Neck']+V((r.uniform(-.08,.08),-.14,-.02)))
            return W@P[('Left' if k=='left' else 'Right')+'Hand']
        for i,(t0,k,vx,vy,vz) in enumerate(L):
            o=bagob(1.); p0=src(k,t0); v=V((vx,-vy,vz)); s=[r.uniform(-7,7) for _ in range(3)]; tl=(v.z+math.sqrt(v.z**2+2*9.8*(p0.z-floor-.05-.035*(i%3))))/9.8; pe=p0+v*tl; pe.z=floor+.05+.035*(i%3); yw=r.uniform(-2.5,2.5)
            fl=Matrix.Identity(4)@R_(yw,'Z')@R_(-pi/2+r.uniform(-.15,.15),'X')
            for f in R.fr:
                u=R.T(f)-t0; b=max(0,u-tl)
                if u<tl: p=p0+v*u-V((0,0,4.9*u*u)); q=min(1,max(0,u/tl))**2; M=R_(s[0]*(1-q)*.5,'X')@R_(s[1]*(1-q)*.4,'Y')@R_(s[2]*.3,'Z'); M=M.to_quaternion().slerp(fl.to_quaternion(),q).to_matrix().to_4x4()
                else: p=pe+V((vx,-vy,0))*.10*(1-math.exp(-b*8))+V((0,0,.05*abs(sin(min(b,.30)/.30*pi)))); M=fl
                R.key(o,Tr(p)@M,f,size*min(1,max(.35,u*7)) if u>=0 else 1e-4)
            for j in range(2):
                c=link(bpy.data.objects.new('crumb',ps[(i+j)%4])); w=v+V((r.gauss(0,.6),r.gauss(0,.4),r.uniform(0,.8)))
                for f in R.fr: u=max(0,R.T(f)-t0-.03*j); p=p0+w*u-V((0,0,4.9*u*u)); p.z=max(floor+.012,p.z); R.key(c,Tr(p)@R_(6*min(u,.8),'Y')@R_(i,'Z'),f,1.6 if R.T(f)>t0 else 1e-4)
    return go
def pile(n=13,seed=4,at=(-.45,.05),size=1.15):
    """the bags afterwards"""
    def go(R):
        r=random.Random(seed)
        for i in range(n): o=bagob(1.); a=r.uniform(-.2,pi+.2); d=r.uniform(.05,.55); R_all(R,o,Tr((at[0]+1.2*d*cos(a),at[1]-.55*d*sin(a)-.02,.05+.035*(i%3)))@R_(r.uniform(-2.5,2.5),'Z')@R_(-pi/2+r.uniform(-.15,.15),'X'),size)
    return go
def R_all(R,o,M,s=1.):
    l,q,k=M.decompose(); o.rotation_mode='QUATERNION'; o.location=l; o.rotation_quaternion=q; o.scale=k*s
def crumbs(t0,at,n=16,v=(0,0,1.4),spread=.6,seed=1,z=0.,size=1.8,chips=False):
    """orange bits in the air, then on the ground"""
    def go(R):
        r=random.Random(seed); ps=[ST.puff_mesh(i) for i in range(5)]; g=V(at(R) if callable(at) else at)
        for i in range(n):
            o=link(bpy.data.objects.new('crumb',ps[i%5])); w=V((r.gauss(v[0],spread),r.gauss(v[1],spread),v[2]*r.uniform(.5,1.3))); s=r.uniform(-12,12); k=size*r.uniform(.5,1.2)
            for f in R.fr: u=max(0,R.T(f)-t0); p=g+w*u-V((0,0,4.9*u*u)); p.z=max(p.z,z+.012); R.key(o,Tr(p)@R_(s*min(u,.9),'Y')@R_(i,'Z'),f,k if R.T(f)>=t0 else 1e-4)
    return go
# ------------------------------------------------------------------ something to read, a clipboard, a bandage
def mag_art(im,d):
    W,H=im.size; d.rectangle((0,0,W,H),fill=(250,214,50)); d.rectangle((0,0,W,170),fill=(200,20,50)); d.text((W/2,88),'HEALTH',font=F(142,'Black'),fill=(255,255,255),anchor='mm'); d.ellipse((130,260,470,600),fill=(230,60,30)); d.text((W/2,690),'EAT PAPER',font=F(84,'Black'),fill=(40,20,20),anchor='mm')
def magazine(M,keep=None):
    """M(t,R); keep(t): how much of it is left, 0 to 1, from the far end"""
    def go(R):
        e=empty('mag'); e.rotation_mode='QUATERNION'; m=imat('Mag',picture('mag',600,780,mag_art),.4); L=[]; n=6
        for i in range(n):
            a,b=i/n,(i+1)/n; w=.23; h=.30; o=mesh('magp',[(-w/2,0,-h/2+h*a),(w/2,0,-h/2+h*a),(w/2,0,-h/2+h*b),(-w/2,0,-h/2+h*b)],[(0,1,2,3)],m,False,e); u=o.data.uv_layers.new(); [setattr(l,'uv',q) for l,q in zip(u.data,((0,a),(1,a),(1,b),(0,b)))]; o.modifiers.new('s','SOLIDIFY').thickness=.006; L.append(o)
        for f in R.fr:
            t=R.T(f); R.key(e,M(t,R),f,1.); k=keep(t) if keep else 1.
            for i,o in enumerate(L): R.hide(o,(i+.5)/n<k,f)
    return go
def clipboard(who='d',S='Left',t0=-9,t1=99):
    def go(R):
        e=empty('clip'); e.rotation_mode='QUATERNION'; box((-.115,0,-.03),(.115,.006,.30),M_('ClipB',(.34,.17,.06),.5),'cb',.002,e); box((-.10,-.004,-.01),(.10,0,.265),M_('ClipP',(.90,.90,.86),.8),'cp',0,e); box((-.045,-.012,.262),(.045,.004,.300),O.steel(),'cc',.002,e); a=R.A[who]
        for f in R.fr: t=R.T(f); g=a.grip(S,t).translation; Q=a.world(t).to_3x3().to_4x4(); R.key(e,Tr(g)@Q@R_(2.6,'Z')@R_(-.75,'X')@Tr((.05,-.01,-.02)),f); [R.hide(c,t0<=t<t1,f) for c in e.children]
    return go
def marker(who='d',S='Right',t0=-9,t1=99):
    def go(R):
        o=lathe([(0,-.075),(.009,-.075),(.009,.04),(.006,.052),(.003,.062),(0,.062)],M_('MarkR',(.65,.01,.02),.35),16,'marker'); o.rotation_mode='QUATERNION'; a=R.A[who]
        for f in R.fr: t=R.T(f); R.key(o,a.grip(S,t)@Tr((0,-.03,.05)),f,1.3); R.hide(o,t0<=t<t1,f)
    return go
def bandage(who='d',S='Left'):
    """what ten pounds do to a shoe"""
    def go(R):
        a=R.A[who]; h=a.p; b=h.rig.data.bones; f0=b[S+'Foot'].head_local; t0=b[S+'ToeBase'].head_local; w=M_('Gauze',(.90,.88,.82),.95,Sheen_Weight=.3); c=(f0+t0)/2; c=V((t0.x,t0.y-.01,h.ground+.075)); P=[]; n,k=40,18
        for i in range(k+1):
            th=pi*i/k
            for j in range(n): q=2*pi*j/n; e=1+.030*sin(i*2.6+1.2*sin(q)); P.append((c.x+.090*e*sin(th)*cos(q),c.y-.125*e*cos(th),max(h.ground+.002,c.z+.080*e*sin(th)*sin(q))))
        me=mesh('gauze',P,[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k) for j in range(n)],w); h.rigid(S+'Foot',[me],'gauze')
    return go
def foot(a,S,t,fwd=.10): G,P=a.solve(t); return a.world(t)@(P[S+'Foot']+G[S+'Foot']@V((0,-fwd,0)))
def sawdust(at,n=46):
    """while it is being sawn"""
    def go(R):
        r=random.Random(5); m=M_('Dust',(.85,.62,.34),.9); bpy.ops.mesh.primitive_cube_add(size=.013,location=(0,0,-9)); b=bpy.context.object; b.data.materials.append(m); b.hide_render=True
        for i in range(n):
            o=link(bpy.data.objects.new('dust',b.data)); t0=r.uniform(-.4,1.7); w=V((r.gauss(.1,.35),r.gauss(-.6,.3),r.uniform(.2,1.2)))
            for f in R.fr: u=R.T(f)-t0; p=V(at)+w*max(0,u)-V((0,0,4.9*max(0,u)**2)); p.z=max(.006,p.z); R.key(o,Tr(p)@R_(9*max(0,u),'X')@R_(i,'Z'),f,1. if u>0 else 1e-4)
    return go
