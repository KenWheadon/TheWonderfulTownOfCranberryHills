"""cover.py [PAGES] [OUTDIR] : the KDP paperback wrap of Shrimp Detective, Volume 3 (back, spine, front) in one picture.
Without a number it takes the page count from ../build/plan.py, and that sets the spine. The words are in TEXT. The drawing helpers and the checks are
Volume 2's (../../book-2/cover/cover.py); the lettering is Volume 1's. The figures in art/ are the panels of cover_panels.py: `python cover.py pull ~/w/art15` takes them in.
It always writes the light preview. The 600 dpi CMYK PDF for KDP is only written with PRINT=1. See README.md."""
import sys,os,math,random,zlib,json,numpy as np,cv2
from PIL import Image,ImageDraw,PngImagePlugin
HERE=os.path.dirname(os.path.abspath(__file__)); MG=HERE+'/../..'; sys.path[:0]=[MG+'/cover',HERE+'/../build']
from lettering import Pg,INK,PAPER,RED,font
Image.MAX_IMAGE_PIXELS=None; ART=HERE+'/art/'
def pull(src):
    """cut every figure out of its picture, with the line round it, and keep where its shoulders are"""
    os.makedirs(ART,exist_ok=True)
    for f in sorted(os.listdir(src)):
        if not(f.startswith('c3_') and f.endswith('.png')) or f.endswith('_a.png'): continue
        n=f[3:-4]; a=Image.open(f'{src}/{f}').convert('RGB'); m=np.asarray(Image.open(f'{src}/c3_{n}_a.png').convert('L').resize(a.size,Image.BILINEAR)); J=json.load(open(f'{src}/c3_{n}.json'))['pt']; h0=np.load(f'{src}/c3_{n}.npz')['oi'].shape[0]/2
        r=max(1,round(a.height/2000)); m=cv2.GaussianBlur(cv2.dilate((m>100).astype('u1')*255,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)),(0,0),.8)
        if n=='s': m[int(.2915*m.shape[0]):int(.355*m.shape[0]),int(.117*m.shape[1]):int(.134*m.shape[1])]=0      # the end of a feeler, which looked like a drip under the trigger
        a.putalpha(Image.fromarray(m)); g=a.getbbox(); k=a.height/h0
        i=PngImagePlugin.PngInfo(); i.add_text('full',str(a.width)); i.add_text('peg',json.dumps({q:[J[q][0]*k-g[0],J[q][1]*k-g[1]] for q in('pegl','pegr') if q in J})); a.crop(g).save(ART+n+'.png',pnginfo=i,optimize=True); print(n,a.size,g)
if sys.argv[1:2]==['pull']: pull(os.path.expanduser(sys.argv[2])); sys.exit()
import plan
TEXT=dict(
  title=('SHRIMP','DETECTIVE'), sub='CLEANING UP THIS TOWN.', vol=('VOLUME','3'), author='KEN WHEADON', label=('EVIDENCE','REMOVER'),
  spine=('SHRIMP DETECTIVE','3','WHEADON'), hook=('CLEANING UP','THIS TOWN.'),
  head='SALANDRA\u2019S LIST', todo=(('Wash the dishes.',1),('Dust the vase.',1),('Hang out the laundry.',1),('Don\u2019t shoot anything.',0)), cap='THE VASE',
  blurb='He hung up his hat and put on an apron.\nThe house has never been cleaner.\nNobody has seen the neighbors.',
  foot='Six more cases from the\nwonderful town of Cranberry Hills.')
GROUND=PAPER; LINES=INK      # Volume 1 is red, Volume 2 is black, this one is white: the three inks of the manga
PAGES=int(sys.argv[1]) if len(sys.argv)>1 else plan.TOTAL; PAGES+=PAGES%2
D=300; SPINE=PAGES*.002252          # standard color on white paper, KDP help G201953020
WIN,HIN=.25+14+SPINE,10.25; PW,PH=round(WIN*D),round(HIN*D); S=int(os.environ.get('S','2'))     # drawn at 600 dpi, placed in 300ths
SX0=(.125+7)*D; SX1=SX0+SPINE*D; FX0=SX1; TOP=37.5; BOT=PH-37.5
sh=Image.new('RGB',(PW*S,PH*S),GROUND); C=Pg(sh); d=C.d; LOG=[]
def art(n): im=Image.open(n if '/' in n else f'{ART}{n}.png'); im.load(); return im.convert('RGB'),im.getchannel('A'),json.loads(im.text.get('peg','{}')) if hasattr(im,'text') else {}
def blit(im,a,x,y,line=0,halo=0):
    """line: an ink line round the figure; halo: a white edge outside it, so that it stands off whatever is behind"""
    p=int((line+halo+4)*S); e=np.pad(np.asarray(a),p); E=lambda w:cv2.GaussianBlur(cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(w*S)*2+1,)*2)),(0,0),max(.5,.5*S))
    for w,c in((line+halo,PAPER),(line,INK)):
        if (w==line and not line) or (c==PAPER and not halo): continue
        g=Image.fromarray(E(w)); sh.paste(Image.new('RGB',g.size,c),(round(x)-p,round(y)-p),g)
    sh.paste(im,(round(x),round(y)),a)
def paste(n,cx,base,h=None,w=None,rot=0,flip=False,**k):
    im,a,_=art(n); q=(h*S/im.height) if h else (w*S/im.width); z=(round(im.width*q),round(im.height*q)); im,a=im.resize(z,Image.LANCZOS),a.resize(z,Image.LANCZOS)
    if flip: im,a=[v.transpose(Image.FLIP_LEFT_RIGHT) for v in(im,a)]
    if rot: im,a=im.rotate(rot,Image.BICUBIC,expand=True,fillcolor=PAPER),a.rotate(rot,Image.BICUBIC,expand=True)
    x,y=cx*S-im.width/2,base*S-im.height; blit(im,a,x,y,**k); return x/S,y/S,im.width/S,im.height/S
def rays(at,r0,r1,n,seed,wd,lo,hi,clear=()):
    """impact lines, sharp at both ends where they would reach the spine (KDP can shift the fold), open where they leave the page. a line that would touch one of the boxes in `clear` is left out"""
    r=random.Random(seed)
    for i in range(n):
        a=2*math.pi*(i+r.random()*.8)/n; c,q=math.cos(a),math.sin(a); e=r0*r.uniform(1.,1.45); lim=min([(hi-at[0])/c if c>1e-6 else 9e9,(lo-at[0])/c if c<-1e-6 else 9e9]); w=wd*r.uniform(.3,1.3)
        if lim>r1 or lim*c+at[0]<0 or lim*c+at[0]>PW: Q=[(e,0),(r1,-w),(r1,w)]
        else:
            lim*=r.uniform(.86,1.)
            if lim<e*1.15: continue
            m=e+(lim-e)*.6; ww=w*(m-e)/(r1-e)*1.1; Q=[(e,0),(m,-ww),(lim,0),(m,ww)]
        P=[((at[0]+t*c-u*q)*S,(at[1]+t*q+u*c)*S) for t,u in Q]
        def meets(q):
            x0,y0,x1,y1=[round(v*S) for v in q]; m=Image.new('1',(x1-x0,y1-y0)); ImageDraw.Draw(m).polygon([(x-x0,y-y0) for x,y in P],fill=1); return m.getbbox()
        if any(meets(q) for q in clear): continue
        d.polygon(P,fill=LINES)
def words(xy,t,fn,size,fill,name,**k):
    w,h=C.size(t,fn,size,k.get('gap',1.02)); st=k.get('stroke',0); LOG.append((name,xy[0]-w/2-st,xy[1]-h/2-st,xy[0]+w/2+st,xy[1]+h/2+st,size)); C.text(xy,t,fn,size,fill,**k)
def big(xy,t,size,name,rot=0,**k):
    C.sfx(xy,t,size,rot=rot,**k); T=Image.new('RGB',sh.size,(0,0,0)); c=Pg(T); c.sfx(xy,t,size,rot=rot,**{**k,'fill':PAPER,'edge':PAPER,'halo':None}); b=T.getbbox(); LOG.append((name,*[v/S for v in b],size))
# ---------- front
fc=FX0+1050; cy=1640; R0=905
rays((fc,cy),1010,2700,125,7,30,SX1+30,PW+3000)
def disc(x,y,r,fill): d.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill=fill)
disc(fc,cy,R0+20,INK); disc(fc,cy,R0,PAPER)
def dots(x,y,r,pitch=27,rad0=9.2,col=RED):
    """they fade out behind his head, so that it stands on white"""
    n=int(r/pitch)+2
    for j in range(-2*n,2*n+1):
        for i in range(-2*n,2*n+1):
            u,v=(i+(j%2)*.5)*pitch*1.414,j*pitch*.707
            rad=rad0*min(1,max(0,(math.hypot(u+35,(v+110)*.8)-250)/480)); 
            if rad>1.2 and math.hypot(u,v)<r-rad: d.ellipse([(x+u-rad)*S,(y+v-rad)*S,(x+u+rad)*S,(y+v+rad)*S],fill=col)
dots(fc,cy,R0-8)
# the clothes line: everybody hangs on it by the shoulders
def rope(x): u=(x-fc)/1100; return LY+SAG*(1-u*u)+TILT*u
LY,SAG,TILT=1135,80,-25
def line_(x0,x1,f):
    P=[(x*S,f(x)*S) for x in np.linspace(x0,x1,160)]; [d.line(P,fill=c,width=round(w*S),joint='curve') for w,c in((34,PAPER),(21,INK),(11,PAPER))]
    for x in np.arange(x0,x1,17): y=f(x); d.line([((x-4)*S,(y+5)*S),((x+5)*S,(y-5)*S)],fill=INK,width=round(2.6*S))      # its twist
def peg(x,y,rot=0,k=1.):
    """a wooden clothes peg, seen from the front"""
    w,h=int(70*k*S),int(190*k*S); M=int(16*S); p=Image.new('RGBA',(w+2*M,h+2*M),(0,0,0,0)); g=ImageDraw.Draw(p); t=lambda *q:[M+v*k*S for v in q]; o=round(6*S)
    for c,e in((PAPER,15),(INK,6),(RED,0)):
        e*=S; X=t(9,0,61,190); g.rounded_rectangle([X[0]-e,X[1]-e,X[2]+e,X[3]+e],radius=20*k*S+e,fill=c)
    X=t(35,112,35,190); g.line(X,fill=INK,width=o); g.ellipse([*t(25,92),*t(45,112)],fill=PAPER,outline=INK,width=o); g.line(t(9,70,61,70),fill=INK,width=round(9*S)); g.line(t(9,58,61,58),fill=INK,width=round(4*S)); g.line(t(22,14,22,42),fill=PAPER,width=round(5*S))
    p=p.rotate(rot,Image.BICUBIC,expand=True); sh.paste(p.convert('RGB'),(round(x*S-p.width/2),round(y*S-p.height/2)),p.getchannel('A'))
PEGS=[]
def hung(n,x,m,rot=0,drop=.055,flip=False,wide=1.,**k):
    """m: pixels to the metre. The figure hangs with the middle of its shoulders under x"""
    im,a,pg=art(n); q=m*S*dict(f=1.60,e=1.25,l=1.25,d=1.25)[n[0]]/int(Image.open(f'{ART}{n}.png').text['full'])
    z=(round(im.width*q),round(im.height*q)); im,a=im.resize(z,Image.LANCZOS),a.resize(z,Image.LANCZOS); P=[np.array(pg[s])*q for s in('pegr','pegl')]; c=(P[0]+P[1])/2
    if flip: im,a=[v.transpose(Image.FLIP_LEFT_RIGHT) for v in(im,a)]; P=[np.array((z[0]-v[0],v[1])) for v in P]; c[0]=z[0]-c[0]
    b=2*int(max(*z)); B=lambda v,md,f:(lambda q_:(q_.paste(v,(round(b/2-c[0]),round(b/2-c[1]))),q_)[1])(Image.new(md,(b,b),f)).rotate(rot,Image.BICUBIC,fillcolor=f); im,a=B(im,'RGB',PAPER),B(a,'L',0); g=a.getbbox(); im,a=im.crop(g),a.crop(g)
    y=rope(x)+drop*m; blit(im,a,x*S-b/2+g[0],y*S-b/2+g[1],halo=10,line=3,**k); r=math.radians(-rot)
    for v in P: u=(v-c)*wide; px,py=x+(u[0]*math.cos(r)-u[1]*math.sin(r))/S,y+(u[0]*math.sin(r)+u[1]*math.cos(r))/S; PEGS.append((px,rope(px)+34,-rot*.6+random.Random(px).uniform(-5,5)))
line_(SX1+0,PW+60,rope)
hung('f',FX0+385,690,rot=3)
hung('e',FX0+1835,690,rot=-4)
hung('l',FX0+1480,650,rot=3)
for q in PEGS: peg(*q,k=.72)
WHO=os.environ.get('SHRIMP','s'); paste(WHO,fc-60,3450,w=1640 if WHO=='s' else 1750,halo=12,line=5)
def tag(xy,L,size,rot,gap=1.0):
    """printed on something that stands at a slant"""
    T=Image.new('L',(900*S,500*S)); g=ImageDraw.Draw(T); [g.text((450*S,(250+(i-(len(L)-1)/2)*size*gap)*S),l,font=font('sfx',size*S),fill=255,anchor='mm') for i,l in enumerate(L)]; T=T.rotate(rot,Image.BICUBIC); sh.paste(Image.new('RGB',T.size,INK),(round(xy[0]*S-T.width/2),round(xy[1]*S-T.height/2)),T)
if WHO=='s': tag((fc-657,2298),TEXT['label'],77,-8.5,1.04)
big((fc,325),TEXT['title'][0],415,'title 1',rot=2,fill=PAPER,edge=INK,halo=RED,seed=5,jit=.05)
big((fc,695),TEXT['title'][1],400,'title 2',rot=2,fill=PAPER,edge=INK,halo=RED,seed=11,jit=.05)
def shape(P,fill,line,halo,hc=PAPER): # a cut-out shape with a paper edge and an ink line, like the letters
    Q=[(x*S,y*S) for x,y in P]
    for w,c in((line+halo,hc),(line,INK)):
        if w: d.line(Q+Q[:2],fill=c,width=round(2*w*S),joint='curve')
    d.polygon(Q,fill=fill)
def burst(cx,cy,r0,r1,n,seed):
    r=random.Random(seed); return [(cx+R*math.cos(a),cy+R*math.sin(a)) for i in range(2*n) for a in[math.pi*(i+r.uniform(-.18,.18))/n] for R in[(r1 if i%2 else r0)*r.uniform(.93,1.07)]]
sy=2490; shape([(SX1+45,sy+185),(SX1+120,sy+92),(SX1+70,sy+45),(PW+60,sy-300),(PW+60,sy+125),(SX1+130,sy+300),(SX1+165,sy+225)],INK,0,16)
big((fc+8,sy+44),TEXT['sub'],182,'subtitle',rot=7.3,fill=PAPER,edge=INK,halo=None,seed=6,jit=.035,grow=.20,squash=1.30)
vx,vy=fc+705,2778; B1=burst(vx,vy,178,226,15,4); shape(B1,RED,11,12)
def centred(x,y,t,size,name,**k):
    """like big(), but it is what you see of the letters that sits on (x,y)"""
    T=Image.new('RGB',sh.size); Pg(T).sfx((x,y),t,size,**{**k,'fill':PAPER,'edge':PAPER,'halo':None}); l,t0,r,b_=[v/S for v in T.getbbox()]; big((2*x-(l+r)/2,2*y-(t0+b_)/2),t,size,name,**k)
bx,by=(min(p[0] for p in B1)+max(p[0] for p in B1))/2,(min(p[1] for p in B1)+max(p[1] for p in B1))/2; K=dict(rot=6,fill=PAPER,edge=INK,halo=None,seed=2)
centred(bx-3,by-88,TEXT['vol'][0],104,'volume',jit=.03,**K); centred(bx+3,by+46,TEXT['vol'][1],255,'volume number',jit=.0,**K)
big((fc-270,2880),TEXT['author'],180,'author',fill=PAPER,edge=INK,halo=RED,seed=4,jit=.03)
if os.environ.get('FRONT'): sh.crop((int(SX1*S),0,sh.width,sh.height)).resize((700,1025),Image.LANCZOS).save(os.environ['FRONT']); sys.exit()
# ---------- back
bc=37.5+1050; L0,L1=37.5+150,SX0-150
BX=(SX0-.25*D-600-38,BOT-.25*D-360-38,SX0,BOT)       # KDP prints its barcode in here: plain ground, no words and no art
rays((bc,1500),1180,2700,125,9,30,-3000,SX0-30,((*BX[:3],PH),(L0+60,2475,L0+980,2830)))
RY=rope(SX1); back=lambda x:1035+(RY-1035)*(x/SX1)+95*math.sin(math.pi*min(1,max(0,x/SX1)))      # the same line, over the spine and on to the other edge
line_(-60,SX1+2,back)
big((bc,300),TEXT['hook'][0],300,'hook 1',rot=-2,fill=PAPER,edge=INK,halo=RED,seed=3,jit=.05); big((bc,580),TEXT['hook'][1],300,'hook 2',rot=-2,fill=PAPER,edge=INK,halo=RED,seed=8,jit=.05)
hx=1872; paste('h',hx,back(hx)+305,w=300,rot=-10,halo=10,line=4); peg(hx-6,back(hx)+30,5,.72)      # he hung it up
paste('w',1610,2150,h=810,halo=12,line=5)
# her list hangs on the line as well, at the line's own slant
def paper(w,h,draw,cx,cy,rot,edge=9):
    p=Image.new('RGBA',((w+60)*S,(h+60)*S),(0,0,0,0)); g=ImageDraw.Draw(p); g.rectangle([30*S,30*S,(w+30)*S,(h+30)*S],fill=PAPER+(255,),outline=INK,width=edge*S); draw(p,g); p=p.rotate(rot,Image.BICUBIC,expand=True); q=(round(cx*S-p.width/2),round(cy*S-p.height/2))
    a=np.asarray(p.getchannel('A')); o=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(18*S+1,)*2)); sh.paste(Image.new('RGB',p.size,PAPER),q,Image.fromarray(o)); sh.paste(p.convert('RGB'),q,p.getchannel('A')); return q[0]/S,q[1]/S,(q[0]+p.width)/S,(q[1]+p.height)/S
LW,LH=1090,860; lx=L0+LW/2+25; rot=-math.degrees(math.atan2(back(lx+400)-back(lx-400),800)); ly=back(lx)+LH/2+34
def todo(p,g):
    o=30; g.rectangle([(o+4)*S,(o+4)*S,(o+LW-4)*S,(o+170)*S],fill=RED); g.line([(o*S,(o+172)*S),((o+LW)*S,(o+172)*S)],fill=INK,width=9*S); g.text(((o+LW/2)*S,(o+88)*S),TEXT['head'],font=font('sfx',132*S),fill=PAPER,anchor='mm',stroke_width=9*S,stroke_fill=INK)
    for i,(t_,on) in enumerate(TEXT['todo']):
        y=o+262+i*142; g.rectangle([(o+62)*S,(y-36)*S,(o+134)*S,(y+36)*S],outline=INK,width=8*S); g.text(((o+185)*S,y*S),t_,font=font('talk',80*S),fill=INK,anchor='lm'); g.line([((o+50)*S,(y+71)*S),((o+LW-50)*S,(y+71)*S)],fill=INK,width=3*S)
        if on: g.line([((o+68)*S,(y-8)*S),((o+94)*S,(y+30)*S),((o+160)*S,(y-66)*S)],fill=RED,width=19*S,joint='curve')
bb=paper(LW,LH,todo,lx,ly,rot); LOG.append(('list',*bb,78)); th=math.radians(-rot); [peg(x,back(x)+30,-rot*.6,.8) for x in(lx-470,lx+470)]
# what became of the vase
def snap(p,g):
    o=30; w,h=470,320; g.rectangle([o*S,o*S,(o+w+60)*S,(o+h+130)*S],outline=INK,width=8*S); g.rectangle([(o+30)*S,(o+30)*S,(o+30+w)*S,(o+30+h)*S],fill=INK); im,a,_=art('v'); k=w*.93*S/im.width; im,a=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS),a.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS); p.paste(im,(round((o+30+w/2)*S-im.width/2),round((o+30+h-16)*S-im.height)),a); g.text(((o+30+w/2)*S,(o+h+82)*S),TEXT['cap'],font=font('sfx',76*S),fill=INK,anchor='mm')
Y0,Y1=2075,2420; d.rectangle([(L0-14)*S,(Y0-3)*S,(L1+14)*S,(Y1+14)*S],fill=PAPER); d.rectangle([L0*S,Y0*S,L1*S,Y1*S],fill=PAPER,outline=INK,width=9*S); words((L0+635,(Y0+Y1)/2),TEXT['blurb'],'talk',66,INK,'blurb',gap=1.3); pb=paper(530,450,snap,L1-235,Y1-205,5,8); LOG.append(('photo',*pb,72))
tx=L0+520; words((tx,2560),TEXT['foot'],'talk',60,INK,'foot',gap=1.15,stroke=12,sfill=PAPER)
words((tx,2745),TEXT['author'],'sfx',110,INK,'back author',stroke=12,sfill=PAPER)
# ---------- spine
sc=(SX0+SX1)/2; safe=SPINE*D-2*.0625*D; z=min(1.45,safe/91); im,_,_=art('p'); fw=min(104*z,safe-4); fh=fw*im.height/im.width          # lettering and figure grow with the spine, up to a point
def side(t,size,edge):
    """a word that reads from top to bottom: its fill, its outline"""
    f=font('sfx',size*S); tr=size*S*.07; adv=[f.getlength(c)+tr for c in t]; m=Image.new('L',(int(sum(adv))+80,int(size*S*2)),0); e=m.copy(); px=40
    for c,v in zip(t,adv): ImageDraw.Draw(m).text((px,m.height/2),c,font=f,fill=255,anchor='lm'); ImageDraw.Draw(e).text((px,m.height/2),c,font=f,fill=255,anchor='lm',stroke_width=int(edge*S)); px+=v
    bb=e.getbbox(); return m.crop(bb).rotate(-90,expand=True),e.crop(bb).rotate(-90,expand=True)
W=[side(t,95*z,7*z) for t in TEXT['spine']]; y0,y1=335,PH-470; gap=(y1-y0-fh-sum(m.height/S for m,_ in W))/3; assert gap>50,'the spine words are too long'
paste('p',sc,y0+fh,w=fw,line=1.5); LOG.append(('spine figure',sc-fw/2,y0,sc+fw/2,y0+fh,99)); y=y0+fh+gap
for t,(m,e) in zip(TEXT['spine'],W):
    x=round(sc*S-m.width/2); LOG.append(('spine '+t,x/S,y,(x+m.width)/S,y+m.height/S,95*z)); o=np.pad(np.asarray(e),12*S); o=cv2.dilate(o,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(14*S+1,)*2)); sh.paste(Image.new('RGB',o.shape[::-1],PAPER),(x-12*S,round(y*S)-12*S),Image.fromarray(o))
    for M_,c in((e,INK),(m,RED)): sh.paste(Image.new('RGB',M_.size,c),(x,round(y*S)),M_)
    y+=m.height/S+gap
# ---------- checks
bad=[]; say=lambda ok,t:(print('ok   ' if ok else 'FAIL ',t),ok or bad.append(t))
for n,l,t,r,b,z_ in LOG:
    lo,hi=(37.5,SX0) if r<SX0 else (SX0,SX1) if r<SX1+2 else (SX1,PW-37.5); g=(min(l-lo,hi-r)/D,min(t-TOP,BOT-b)/D); need=.0615 if n.startswith('spine') else .125; say(g[0]>=need and g[1]>=.125 and z_*72/D>=7,f'{n}: {g[0]:.3f} in from the sides, {g[1]:.3f} in from top/bottom, {z_*72/D:.0f} pt')
say(all(r<=BX[0] or b<=BX[1] or l>=BX[2] for _,l,t,r,b,_z in LOG),'no words where KDP prints the barcode')
say([c for _,c in sh.crop([round(v*S) for v in BX]).getcolors(1<<24)]==[GROUND],'plain ground where KDP prints the barcode')
print(f'{PAGES} pages: spine {SPINE:.3f} in, cover {WIN:.3f} x {HIN} in, {sh.size[0]} x {sh.size[1]} px')
out=os.path.join(sys.argv[2] if len(sys.argv)>2 else HERE,'shrimp-detective-volume-3-cover'); os.makedirs(os.path.dirname(out),exist_ok=True); sh.resize((PW//2,PH//2),Image.LANCZOS).save(out+'-preview.jpg',quality=90)
if os.environ.get('PRINT'):      # CMYK pdf, one flat picture, no profile. every colour is a mix of paper, ink and red
    import pikepdf
    x=np.asarray(sh).astype('f4'); M=np.linalg.pinv(np.array([[a-255 for a in INK],[a-255 for a in RED]],'f4').T); w=np.clip((x-255)@M.T,0,1); k,r=w[...,0:1],w[...,1:2]; s=np.maximum(k+r,1); k/=s; r/=s
    cm=np.clip((k*np.array([.4,.3,.3,1.],'f4')+r*np.array([0,.93,.95,0],'f4'))*255+.5,0,255).astype('u1'); h,w_,_=cm.shape
    pdf=pikepdf.new(); pdf.docinfo['/Title']='Shrimp Detective, Volume 3, cover'; pdf.docinfo['/Author']='Ken Wheadon'; pt=(WIN*72,HIN*72); pg=pdf.add_blank_page(page_size=pt)
    im=pikepdf.Stream(pdf,zlib.compress(cm.tobytes(),9)); im.stream_dict=pikepdf.Dictionary(Type=pikepdf.Name.XObject,Subtype=pikepdf.Name.Image,Width=w_,Height=h,ColorSpace=pikepdf.Name.DeviceCMYK,BitsPerComponent=8,Filter=pikepdf.Name.FlateDecode)
    pg.Resources=pikepdf.Dictionary(XObject=pikepdf.Dictionary(I=im)); pg.Contents=pikepdf.Stream(pdf,f'q {pt[0]:.4f} 0 0 {pt[1]:.4f} 0 0 cm /I Do Q'.encode())
    pdf.save(out+'.pdf'); say(os.path.getsize(out+'.pdf')<40e6,f"pdf {os.path.getsize(out+'.pdf')/1e6:.1f} MB")
print('PASS' if not bad else bad); sys.exit(bool(bad))
