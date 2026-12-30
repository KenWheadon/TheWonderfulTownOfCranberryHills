"""place.py : Doreen's Diner on karaoke day, and everybody in it. The stage stands where the window booths were, the audience sits on the counter stools with their backs to the counter.
x runs along the counter (y=0), the kitchen is at -y, the stage at y=3..4.45, .22 up. Screen: what the karaoke machine shows; it thinks the singing could be better."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix
import diner as D; D.H=3.75
import base, room as RM, noon as NN, setpieces as SP, gear as G
from base import mat, box, boxes, lathe, mesh, tube, empty, link
from people import prim
from beats import BT
V=Vector; pi=math.pi; HERE=os.path.dirname(os.path.abspath(__file__)); FILL=34; AO=.62; EXPOSURE=.12
SZ=.22; SY=3.50; XC,XM=-.95,.95; AMP=(0,3.75,SZ+.62); BOWL=V((.30,.12,1.05)); SCREEN=V((0,4.36,3.14)); SW,SH_=3.3,.86
import oldcast as OC, folk as FO, cyclops as CY, noise as NO
def doreen():
    h=NN.doreen(); W=h.rig.data.bones['Hips'].head_local.z+.10
    for o in bpy.data.objects:          # her apron hangs in front of her, not in her
        if o.type=='MESH' and o.name.split('.')[0] in('apron','trim'):
            for v in o.data.vertices: v.co.y-=  .045*min(1,max(0,(W+.10-v.co.z)/.14))
    return h
MAKE=dict(d=doreen,n=NN.man,c=OC.clown,p=FO.pig,y=CY.cyclops,q=NO.mime); KIND=dict(d='doreen',n='noon',y='cyclops')
F=lambda s,w='ExtraBold':__import__('PIL.ImageFont',fromlist=['x']).truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
def fit(d,s,w,big=400,wt='ExtraBold'):
    while d.textlength(s,font=F(big,wt))>w: big-=4
    return F(big,wt)
def picture(k):
    """k: kind|words|more. T title, L a line of the song with so many words lit, W a remark, S the score"""
    p=f'{HERE}/../t/scr_'+''.join(c if c.isalnum() else '_' for c in k)+'.png'
    if os.path.exists(p): return p
    from PIL import Image,ImageDraw,ImageFilter; W,H=1650,430; a=(k.split('|')+['',''])[:3]; g=np.zeros((H,W,3),np.uint8); y,x=np.mgrid[0:H,0:W]; c0,c1=dict(T=((60,10,110),(200,30,120)),L=((14,18,92),(40,70,170)),W=((120,6,14),(190,20,24)),S=((8,80,60),(20,150,90)),M=((60,64,74),(120,126,140)))[a[0]]; u=(y/H*.7+x/W*.3)[...,None]; g[:]=np.array(c0)*(1-u)+np.array(c1)*u; im=Image.fromarray(g); d=ImageDraw.Draw(im); wh,ye,cy=(255,255,255),(255,214,40),(120,225,255)
    if a[0]=='T': d.text((W/2,H*.42),a[1],font=fit(d,a[1],W-150,250,'Black'),fill=ye,anchor='mm',stroke_width=8,stroke_fill=(50,0,60)); d.text((W/2,H*.83),a[2],font=F(66,'SemiBold'),fill=wh,anchor='mm')
    elif a[0]=='L':
        n=int(a[2]); wd=a[1].split(); f=fit(d,a[1],W-150,190); X=(W-d.textlength(a[1],font=f))/2
        for i,w in enumerate(wd): d.text((X,H*.5),w,font=f,fill=ye if i<n else wh,anchor='lm',stroke_width=7,stroke_fill=(8,10,50)); X+=d.textlength(w+' ',font=f)
    elif a[0]=='S': d.text((W/2,H*.38),a[1],font=F(250,'Black'),fill=ye,anchor='mm',stroke_width=8,stroke_fill=(0,50,30)); d.text((W/2,H*.83),a[2],font=F(78),fill=wh,anchor='mm')
    else: d.text((W/2,H*.5),a[1],font=fit(d,a[1],W-170,260,'Black'),fill=wh,anchor='mm')
    os.makedirs(os.path.dirname(p),exist_ok=True); im.save(p+'.%d.png'%os.getpid()); os.replace(p+'.%d.png'%os.getpid(),p); return p
def glow(name,p,k=1.3):
    m=mat(name,(0,0,0),.35); t=m.node_tree; n=t.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(p,check_existing=True); q=t.nodes['Principled BSDF']; t.links.new(n.outputs[0],q.inputs['Emission Color']); q.inputs['Emission Strength'].default_value=k; return m
def pane(w,h,m,name='pane'):
    o=mesh(name,[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],m,False); u=o.data.uv_layers.new()
    for l,q in zip(u.data,((0,0),(1,0),(1,1),(0,1))): l.uv=q
    return o
def screen(R,states):
    """states: [(second, key)]; each holds until the next"""
    k=mat('ScrK',(.012,.012,.014),.35); X,Y,Z=SCREEN; boxes([((X-SW/2-.07,Y+.01,Z-SH_/2-.07),(X+SW/2+.07,Y+.10,Z+SH_/2+.07))],[k],'scrb',.02); [tube([(sx*1.2,Y+.05,Z+SH_/2),(sx*1.2,Y+.05,3.75)],.02,k,8) for sx in(-1,1)]; O={}
    for _,s in states:
        if s not in O: O[s]=pane(SW,SH_,glow('scr'+s,picture(s)),'scr'); O[s].location=(X,Y,Z)
    for f in R.fr:
        t=R.T(f); cur=[s for q,s in states if q<=t+1e-6][-1:] or [states[0][1]]
        for s,o in O.items(): o.hide_render=s!=cur[0]; o.keyframe_insert('hide_render',frame=f)
def curtain(R,sway=0.):
    """gold foil strips, the cheapest glamour there is"""
    r=random.Random(3); g=[mat('Foil%d'%i,c,.20,1.) for i,c in enumerate(((.62,.03,.30),(.42,.02,.34),(.80,.10,.42)))]; P=[];FF=[];mi=[]
    for j,x in enumerate(np.arange(-2.02,2.02,.036)):
        a=r.uniform(-.8,.8); dy=r.uniform(-.03,.03); w=.030; n=len(P); K=9
        for i in range(K+1): z=SZ+.02+2.46*i/K; b=a+.5*math.sin(i*1.1+j); P+=[(x-w/2*math.cos(b),4.40+dy-w/2*math.sin(b),z),(x+w/2*math.cos(b),4.40+dy+w/2*math.sin(b),z)]
        FF+=[(n+2*i,n+2*i+1,n+2*i+3,n+2*i+2) for i in range(K)]; mi+=[r.randrange(3)]*K
    o=mesh('foil',P,FF,None,False); [o.data.materials.append(m) for m in g]; o.data.polygons.foreach_set('material_index',mi); box((-2.06,4.36,2.66),(2.06,4.44,2.71),mat('Rail',(.80,.62,.30),.22,1.),'frail')
    if sway:
        Q=np.array(P); a=Q.copy(); u=(2.7-Q[:,2])/2.5; a[:,0]+=.05*u*np.sin(Q[:,0]*7); a[:,1]-=.05*u*(1+np.cos(Q[:,0]*11)); o.shape_key_add(name='Basis'); kb=o.shape_key_add(name='s'); kb.data.foreach_set('co',a.astype(np.float32).ravel()); kb.slider_min=-2
        for f in R.fr: kb.value=sway*math.sin(R.beat(R.T(f))*pi); kb.keyframe_insert('value',frame=f)
def mic(x,y=3.12,h=1.42,tilt=0.):
    k=mat('MicK',(.02,.02,.022),.35,.4); s=mat('MicS',(.72,.72,.74),.25,1.); e=empty('mic',(x,y,SZ)); lathe([(0,0),(.13,0),(.13,.015),(.02,.028),(0,.028)],k,32,'mb',e,False); tube([(0,0,.02),(0,0,h-.10),(0,.05,h-.02)],.010,s,8,'mp',e); q=lathe([(0,-.10),(.014,-.10),(.018,.02),(.027,.045),(.029,.07),(.020,.092),(0,.098)],k,20,'mh',e,False); q.location=(0,.05,h-.02); q.rotation_euler=(-1.1,0,0); q.scale=(1.25,)*3; b=lathe([(.0285,.040),(.031,.068),(.021,.095),(0,.101)],s,18,'mg',e,False); b.location=q.location; b.rotation_euler=q.rotation_euler; b.scale=q.scale; return e
def stage(R,states,sway=0.,mics=True):
    k=mat('StageK',(.05,.035,.05),.5); w=mat('StageW',(.30,.13,.05),.32,Coat_Weight=.4); l=mat('StageL',(1.,.80,.45),.4,emit=5.); boxes([((-2.05,2.95,0),(2.05,4.5,SZ-.03),0),((-2.09,2.91,SZ-.03),(2.09,4.5,SZ),1)],[k,w],'stage',.006); boxes([((x-.05,2.925,.075),(x+.05,2.945,.125),0) for x in np.arange(-1.9,1.95,.2)],[l],'sl')
    curtain(R,sway); screen(R,states)
    a=mat('AmpK',(.016,.016,.018),.7); g=mat('AmpG',(.10,.09,.08),.9); s=mat('AmpS',(.70,.70,.72),.25,1.); boxes([((-.44,3.24,SZ),(.44,4.22,SZ+.62),0),((-.39,3.228,SZ+.05),(.39,3.242,SZ+.46),1),((-.39,3.224,SZ+.49),(.39,3.242,SZ+.585),2)],[a,g,s],'amp',.012); [setattr(lathe([(0,0),(.018,0),(.016,.018),(0,.018)],a,16,'knob'),'location',(-.30+.1*i,3.224,SZ+.538)) for i in range(7)]
    for o in bpy.data.objects:
        if o.name.startswith('knob'): o.rotation_euler=(pi/2,0,0)
    if mics: mic(XC,3.10,1.60); mic(XM,3.12,1.40)
BOOTHS=(-3.75,3.75)
def front(M):
    """the window side without the booths that stood where the stage is"""
    f=M['chrome']; X0,X1,YW,H=D.X0,D.X1,D.YW,D.H; L=[box((X0,YW,0),(X1,YW+.1,.80),M['teal'],'wf'),box((X0,YW,2.45),(X1,YW+.1,H),M['teal'],'wf')]
    for a,b in((.78,.83),(2.43,2.48)): box((X0,YW-.02,a),(X1,YW+.12,b),f,'sill',.004)
    for x in(X0,-3.9,-2.4,2.4,3.9,X1-.05): box((x-.03,YW-.01,.80),(x+.03,YW+.09,2.45),f,'mu',.004)
    for x in BOOTHS:
        box((x-.42,YW-1.15,.70),(x+.42,YW-.06,.735),M['cream'],'tb',.006); prim('cyl',V((x,YW-.6,.35)),(.07,.07,.70),f,bevel=0)
        for s in(-1,1): bx=x+s*.80; box((min(bx-s*.18,bx+s*.04),YW-1.17,.10),(max(bx-s*.18,bx+s*.04),YW-.05,.50),M['red'],'bs',.03); box((min(bx+s*.03,bx+s*.12),YW-1.17,.45),(max(bx+s*.03,bx+s*.12),YW-.05,1.08),M['red'],'bk',.03)
        D.dispenser((x-.22,YW-.28,.735),20); D.bottle((x-.07,YW-.22,.735),(.55,.015,.01),'kt'); D.bottle((x+.02,YW-.26,.735),(.90,.52,.02),'ms')
        prim('cyl',V((x,YW-.62,2.9)),(.012,.012,1.6),M['black'],bevel=0); lathe([(.03,.16),(.06,.15),(.15,.05),(.17,0),(.165,0)],M['red'],32,'pl',empty('pl',(x,YW-.62,2.10)),False); prim('sph',V((x,YW-.62,2.14)),(.10,.10,.08),mat('PenB',(1.,.72,.40),.4,emit=7),bevel=0,seg=16)
    sk=mat('Outside',(.80,.88,1.),1.,emit=1.5); box((-14,9,-1),(14,9.1,7),sk,'sky'); r=random.Random(5); x=-13; i=0
    while x<13: w=r.uniform(2.4,3.6); c=((.80,.45,.35),(.90,.76,.50),(.55,.68,.72),(.78,.60,.66))[i%4]; box((x,8.6,-1),(x+w-.05,8.9,r.uniform(3,5.5)),mat('Hs%d'%i,c,.9,emit=.5)); x+=w; i+=1
    return L
def sign(kind='wall'):
    """KARAOKE TODAY. ONE SONG = ONE SOUP."""
    w=mat('SignW',(.88,.82,.68),.5); r=mat('SignR',(.56,.018,.020),.5); k=mat('SignK',(.02,.018,.018),.5); c=mat('SignC',(.78,.79,.81),.2,1.); y=D.YK+.06
    if kind=='wall': box((-1.32,y-.02,2.02),(1.32,y+.01,3.02),c,'sf',.008); box((-1.29,y,2.05),(1.29,y+.018,2.99),w,'sb'); [SP.text(s,(0,y+.022,z),sz,m,(90,0,180)) for s,z,sz,m in(('KARAOKE TODAY',2.76,.26,r),('ONE SONG = ONE SOUP',2.34,.205,k))]
    else:
        e=empty('card',kind[:3],kind[3] if len(kind)>3 else 180); box((-.21,-.012,0),(.21,.004,.30),w,'cb',.004,e); box((-.225,-.004,-.004),(.225,.010,.312),c,'cf',.004,e)
        for s,z,sz,m in(('KARAOKE',.245,.066,r),('ONE SONG',.165,.056,k),('=',.115,.05,k),('ONE SOUP',.060,.056,k)): SP.text(s,(0,-.016,z),sz,m,(90,0,0)).parent=e
def table(x,y,salad=True):
    M=D.pal; c=mat('Cream2',(.74,.66,.50),.5); s=mat('Chrome2',(.78,.79,.81),.12,1.); lathe([(0,.60),(.34,.60),(.35,.61),(.35,.625),(0,.63)],c,40,'tt',empty('t',(x,y,0)),False); lathe([(.35,.602),(.356,.612),(.35,.624)],s,40,'te',empty('t',(x,y,0)),False); lathe([(0,0),(.20,0),(.20,.015),(.035,.04),(.03,.60),(0,.60)],s,24,'tl',empty('t',(x,y,0)),False); p=D.plate(.15); p.location=(x,y,.63)
    if salad:
        r=random.Random(4); g=[mat('Leaf%d'%i,q,.5) for i,q in enumerate(((.10,.32,.05),(.22,.46,.09),(.06,.22,.04)))]; e=empty('salad',(x,y,.645))
        for i in range(34): a=r.uniform(0,6.28); q=.085*math.sqrt(r.random()); o=prim('sph',V((0,0,0)),(.060,.045,.006),g[i%3],seg=10); o.parent=e; o.location=(q*math.cos(a),q*math.sin(a),.012+.040*r.random()*(1-q/.12)); o.rotation_euler=(r.uniform(-.6,.6),r.uniform(-.6,.6),r.uniform(0,6))
        for i in range(4): a=i*1.7; o=prim('sph',V((0,0,0)),(.030,.030,.028),mat('Tom',(.62,.03,.015),.2,Coat_Weight=.5),seg=12); o.parent=e; o.location=(.055*math.cos(a),.055*math.sin(a),.052)
def bowl(R,at=None):
    """the prize. at: a place or a function of the time"""
    b=NN.bowl(); s=NN.steam(); p=at or BOWL; b.scale=(1.35,)*3; s.e.scale=(1.5,)*3
    for f in R.fr: q=V(p(R.T(f))) if callable(p) else V(p); b.location=q; s.e.location=q+V((0,0,.085)); b.keyframe_insert('location',frame=f); s.e.keyframe_insert('location',frame=f)
    R.TICK.append(lambda t:s.upd(t+2)); return b
def lights(R,view,show):
    sc=bpy.context.scene; w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(1.,.90,.80,1); b.inputs[1].default_value=.34*(1-.45*show); A=G.area; k=1-.35*show
    A((0,2.0,3.6),(0,2.6,0),2.6,120*k,(1.,.93,.82)); A((-2.8,.6,3.4),(0,3.6,1.4),1.4,80*k,(1.,.90,.76)); A((2.8,.6,3.4),(0,3.6,1.4),1.4,80*k,(1.,.90,.76))
    if view!='W': A((0,2.6,3.5),(0,.3,1.2),2.0,110*k,(1.,.93,.84)); A((0,-1.0,3.5),(0,-2.1,1.8),1.8,60*k,(1.,.84,.66))
    import noir as N
    for i,(x,c) in enumerate(((-2.4,(1.,.25,.65)),(0,(1.,.85,.45)),(2.4,(.25,.70,1.)))):       # three coloured spots that take turns on the beat
        o=N.spot((x,1.7,3.6),((-.95,0,.95)[2-i] if i!=1 else 0,3.5,1.1),1.,46,c,.12,.6)
        for f in R.fr:
            t=R.T(f); q=R.beat(t); e=show*(150+330*max(0,1-((q-i)%3)/1.4))+70; o.data.energy=e; o.data.keyframe_insert('energy',frame=f)
def build(R,view='W',states=((0,'T|KARAOKE|one song = one soup'),),show=0.,sway=0.,card=None,mics=True,tab=True,salad=True,soup=True,stools=True):
    """view: W towards the stage (no kitchen), K towards the kitchen, A both"""
    M=D.pal(); D.put=RM.cake; D.menu=lambda *a:None; D.floor(); D.counter(M); wl=D.kitchen(M) if view!='W' else []; fr=front(M) if view!='K' else []; stools and D.stools(M)
    e=[box((D.X0-.1,D.YK,0),(D.X0,D.YW,D.H),M['cream'],'ws'),box((D.X1,D.YK,0),(D.X1+.1,D.YW,D.H),M['cream'],'ws'),box((D.X0-.2,D.YK-2.,D.H),(D.X1+.2,D.YW+.12,D.H+.05),mat('CeilD',(.60,.55,.46),.9),'ceil')]
    for o in wl+e+fr: o.visible_diffuse=False; o.visible_shadow=False
    if view!='W': sign()
    if view!='K': stage(R,states,sway,mics)
    if card: sign(card)
    if tab: table(-.62,2.02,salad)
    if soup: bowl(R,None if soup is True else soup)
    D.condiments(M,(-1.95,-.06)); lights(R,view,show)
