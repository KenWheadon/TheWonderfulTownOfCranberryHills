"""cover.py [PAGES] [OUTDIR] : the KDP paperback wrap of Shrimp Detective, Volume 3 (back, spine, front) in one PDF.
Without a number it takes the page count from ../build/plan.py, and that sets the spine. The words are in TEXT. The drawing helpers and the
checks come from Volume 1's ../../cover/cover.py, which is not changed; the lettering is imported from there.
It is Volume 2's cover.py with other words, colours and figures. The figures in art/ are the panels cv_s, cv_f and cv_w of ../build/book_panels.py, cut out by ../build/pull_art.py. See ../TODO.md."""
import sys,os,math,random,zlib,numpy as np,cv2
import pikepdf
from PIL import Image,ImageDraw
HERE=os.path.dirname(os.path.abspath(__file__)); MG=HERE+'/../..'; sys.path[:0]=[MG+'/cover',HERE+'/../build']
from lettering import Pg,INK,PAPER,RED,font
import plan
Image.MAX_IMAGE_PIXELS=None
TEXT=dict(
  title=('SHRIMP','DETECTIVE'), sub='NOBODY\u2019S EVER ASKED.', vol=('VOLUME','3'), author='KEN WHEADON',
  spine=('SHRIMP DETECTIVE','3','WHEADON'), hook=('NOBODY\u2019S','EVER ASKED.'),
  form=[('DRIVER:','A man in a go-kart.'),('ON FIRE:',None),('WHAT HAPPENED:','A shrimp in a trench coat pulled him over.\nHe took one look at the flames.\nThen he arrested him for them.'),('FINE:','Yes, thank you. And you?')],
  loud=(('no',0),('a little',0),('it\u2019s quite cozy',1)),
  foot='Six more cases from the\nwonderful town of Cranberry Hills.')
GROUND=PAPER; LINES=RED      # Volume 1 is black on red, Volume 2 red on black, this one red on white
PAGES=int(sys.argv[1]) if len(sys.argv)>1 else plan.TOTAL; PAGES+=PAGES%2
D=300; SPINE=PAGES*.002252          # standard color on white paper, KDP help G201953020
WIN,HIN=.25+14+SPINE,10.25; PW,PH=round(WIN*D),round(HIN*D); S=2     # drawn and saved at 600 dpi, placed in 300ths
SX0=(.125+7)*D; SX1=SX0+SPINE*D; FX0=SX1; TOP=37.5; BOT=PH-37.5
sh=Image.new('RGB',(PW*S,PH*S),GROUND); C=Pg(sh); d=C.d; LOG=[]
def art(n): im=Image.open(n if '/' in n else f'{HERE}/art/{n}.png'); return im.convert('RGB'),im.getchannel('A')
def paste(im,a,cx,base,h=None,w=None,flip=False,line=0,shadow=None):
    """a cut-out standing on `base`, centred on cx"""
    k=(h*S/im.height) if h else (w*S/im.width); sz=(round(im.width*k),round(im.height*k)); im=im.resize(sz,Image.LANCZOS); a=a.resize(sz,Image.LANCZOS)
    if flip: im,a=[v.transpose(Image.FLIP_LEFT_RIGHT) for v in(im,a)]
    x,y=round(cx*S-sz[0]/2),round(base*S-sz[1]); p=60; e=np.pad(np.asarray(a),p)
    if shadow: g=Image.fromarray(e); sh.paste(Image.new('RGB',g.size,shadow[2]),(x-p+round(shadow[0]*S),y-p+round(shadow[1]*S)),g)
    if line: g=cv2.GaussianBlur(cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(line*S)*2+1,)*2)),(0,0),1); sh.paste(Image.new('RGB',g.shape[::-1],INK),(x-p,y-p),Image.fromarray(g))
    sh.paste(im,(x,y),a)
def rays(at,r0,r1,n,seed,wd,lo,hi,clear=None):
    """impact lines, sharp at both ends where they would reach the spine (KDP can shift the fold), open where they leave the page. a line that would touch the box `clear` is left out"""
    r=random.Random(seed)
    for i in range(n):
        a=2*math.pi*(i+r.random()*.8)/n; c,q=math.cos(a),math.sin(a); e=r0*r.uniform(1.,1.45); lim=min([(hi-at[0])/c if c>1e-6 else 9e9,(lo-at[0])/c if c<-1e-6 else 9e9]); w=wd*r.uniform(.3,1.3)
        if lim>r1 or lim*c+at[0]<0 or lim*c+at[0]>PW: Q=[(e,0),(r1,-w),(r1,w)]
        else:
            lim*=r.uniform(.86,1.)
            if lim<e*1.15: continue
            m=e+(lim-e)*.6; ww=w*(m-e)/(r1-e)*1.1; Q=[(e,0),(m,-ww),(lim,0),(m,ww)]
        P=[((at[0]+t*c-u*q)*S,(at[1]+t*q+u*c)*S) for t,u in Q]
        if clear:
            x0,y0,x1,y1=[round(v*S) for v in clear]; m=Image.new('1',(x1-x0,y1-y0)); ImageDraw.Draw(m).polygon([(x-x0,y-y0) for x,y in P],fill=1)
            if m.getbbox(): continue
        d.polygon(P,fill=LINES)
def words(xy,t,fn,size,fill,name,**k):
    w,h=C.size(t,fn,size,k.get('gap',1.02)); st=k.get('stroke',0); LOG.append((name,xy[0]-w/2-st,xy[1]-h/2-st,xy[0]+w/2+st,xy[1]+h/2+st,size)); C.text(xy,t,fn,size,fill,**k)
def big(xy,t,size,name,rot=0,**k):
    C.sfx(xy,t,size,rot=rot,**k); T=Image.new('RGB',sh.size,(0,0,0)); c=Pg(T); c.sfx(xy,t,size,rot=rot,**{**k,'fill':PAPER,'edge':PAPER,'halo':None}); b=T.getbbox(); LOG.append((name,*[v/S for v in b],size))
# ---------- front
fc=FX0+1050; cy=1650; R0=915
rays((fc,cy),1020,2700,125,7,30,SX1+30,PW+3000)
d.ellipse([(fc-R0-34)*S,(cy-R0-34)*S,(fc+R0+34)*S,(cy+R0+34)*S],fill=INK); d.ellipse([(fc-R0-22)*S,(cy-R0-22)*S,(fc+R0+22)*S,(cy+R0+22)*S],fill=RED); d.ellipse([(fc-R0)*S,(cy-R0)*S,(fc+R0)*S,(cy+R0)*S],fill=INK)
def hole():
    """speed lines down the hole they come out of"""
    r=random.Random(5); n=90
    for i in range(n):
        a=2*math.pi*(i+r.uniform(-.3,.3))/n; e=r.uniform(330,640); w=r.uniform(.003,.011); d.polygon([((fc+R*math.cos(b))*S,(cy+R*math.sin(b))*S) for R,b in((e,a),(R0,a-w),(R0,a+w))],fill=PAPER)
hole()
def out(n,cx,cy_,w,rot=0,halo=11):
    """a figure with a white edge, centred on (cx,cy_)"""
    im,a=art(n); k=w*S/im.width; sz=(round(im.width*k),round(im.height*k)); im,a=[v.resize(sz,Image.LANCZOS) for v in(im,a)]
    if rot: im=im.rotate(rot,Image.BICUBIC,expand=True,fillcolor=PAPER); a=a.rotate(rot,Image.BICUBIC,expand=True)
    p=60; e=np.pad(np.asarray(a),p); x,y=round(cx*S-im.width/2),round(cy_*S-im.height/2); g=cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(halo*S*2+1,)*2)); sh.paste(Image.new('RGB',g.shape[::-1],PAPER),(x-p,y-p),Image.fromarray(g)); sh.paste(im,(x,y),a)
out('finley',fc-520,1430,820); out('salandra',fc+590,1400,900); out('shrimp',fc+40,1900,1930)
big((fc,325),TEXT['title'][0],415,'title 1',rot=2,fill=PAPER,edge=INK,halo=RED,seed=5,jit=.05)
big((fc,695),TEXT['title'][1],400,'title 2',rot=2,fill=PAPER,edge=INK,halo=RED,seed=11,jit=.05)
def shape(P,fill,line,halo): # a cut-out shape with a paper edge and an ink line, like the letters
    Q=[(x*S,y*S) for x,y in P]
    for w,c in((line+halo,PAPER),(line,INK)):
        if w: d.line(Q+Q[:2],fill=c,width=round(2*w*S),joint='curve')
    d.polygon(Q,fill=fill)
def burst(cx,cy,r0,r1,n,seed):
    r=random.Random(seed); return [(cx+R*math.cos(a),cy+R*math.sin(a)) for i in range(2*n) for a in[math.pi*(i+r.uniform(-.18,.18))/n] for R in[(r1 if i%2 else r0)*r.uniform(.93,1.07)]]
sy=2500; shape([(SX1+45,sy+185),(SX1+120,sy+92),(SX1+70,sy+45),(PW+60,sy-300),(PW+60,sy+125),(SX1+130,sy+300),(SX1+165,sy+225)],INK,0,16)
big((fc+8,sy+44),TEXT['sub'],196,'subtitle',rot=7.3,fill=PAPER,edge=INK,halo=None,seed=6,jit=.035,grow=.20,squash=1.30)
vx,vy=fc+705,2778; B1=burst(vx,vy,178,226,15,4); shape(B1,RED,12,14)
def centred(x,y,t,size,name,**k):
    """like big(), but it is what you see of the letters that sits on (x,y)"""
    T=Image.new('L',sh.size); T=T.convert('RGB'); Pg(T).sfx((x,y),t,size,**{**k,'fill':PAPER,'edge':PAPER,'halo':None}); l,t0,r,b_=[v/S for v in T.getbbox()]; big((2*x-(l+r)/2,2*y-(t0+b_)/2),t,size,name,**k)
bx,by=(min(p[0] for p in B1)+max(p[0] for p in B1))/2,(min(p[1] for p in B1)+max(p[1] for p in B1))/2; K=dict(rot=6,fill=PAPER,edge=INK,halo=None,seed=2)
centred(bx-3,by-88,TEXT['vol'][0],104,'volume',jit=.03,**K); centred(bx+3,by+46,TEXT['vol'][1],255,'volume number',jit=.0,**K)
big((fc-270,2880),TEXT['author'],180,'author',fill=PAPER,edge=INK,halo=RED,seed=4,jit=.03)
# ---------- spine
sc=(SX0+SX1)/2; safe=SPINE*D-2*.0625*D
z=min(1.45,safe/91); fig,fa=art(MG+'/cover/art/spine-shrimp.png'); fw=91*z; fh=fw*fig.height/fig.width          # lettering and figure grow with the spine, up to a point
def side(t,size,edge):
    """a word that reads from top to bottom: its fill, its outline"""
    f=font('sfx',size*S); tr=size*S*.07; adv=[f.getlength(c)+tr for c in t]; m=Image.new('L',(int(sum(adv))+80,int(size*S*2)),0); e=m.copy(); px=40
    for c,v in zip(t,adv): ImageDraw.Draw(m).text((px,m.height/2),c,font=f,fill=255,anchor='lm'); ImageDraw.Draw(e).text((px,m.height/2),c,font=f,fill=255,anchor='lm',stroke_width=int(edge*S)); px+=v
    bb=e.getbbox(); return m.crop(bb).rotate(-90,expand=True),e.crop(bb).rotate(-90,expand=True)
W=[side(t,95*z,7*z) for t in TEXT['spine']]; y0,y1=335,PH-470; gap=(y1-y0-fh-sum(m.height/S for m,_ in W))/3; assert gap>60,'the spine words are too long'
paste(fig,fa,sc,y0+fh,w=fw); LOG.append(('spine figure',sc-fw/2,y0,sc+fw/2,y0+fh,99)); y=y0+fh+gap
for t,(m,e) in zip(TEXT['spine'],W):
    x=round(sc*S-m.width/2); LOG.append(('spine '+t,x/S,y,(x+m.width)/S,y+m.height/S,95*z))
    for M,c in((e,INK),(m,RED)): sh.paste(Image.new('RGB',M.size,c),(x,round(y*S)),M)
    y+=m.height/S+gap
# ---------- back
bc=37.5+1050; L0,L1=37.5+150,SX0-150
BX=(SX0-.25*D-600-38,BOT-.25*D-360-38,SX0,BOT)       # KDP prints its barcode in here: plain ground, no words and no art
rays((bc,1500),1180,2700,125,9,30,-3000,SX0-30,(*BX[:3],PH))
big((bc,300),TEXT['hook'][0],300,'hook 1',rot=-2,fill=PAPER,edge=INK,halo=RED,seed=3,jit=.05); big((bc,580),TEXT['hook'][1],300,'hook 2',rot=-2,fill=PAPER,edge=INK,halo=RED,seed=8,jit=.05)
# the town's own complaint form, filled in about him
def left(x,y,t,fn,size,fill,name,gap=1.2): w,h=C.size(t,fn,size,gap); LOG.append((name,x,y,x+w,y+h,size)); [d.text((x*S,(y+(i+.5)*size*gap)*S),l,font=font(fn,size*S),fill=fill,anchor='lm') for i,l in enumerate(t.split('\n'))]
Y0,Y1=815,2290; d.rectangle([L0*S,Y0*S,L1*S,Y1*S],fill=PAPER,outline=INK,width=9*S); d.rectangle([L0*S,Y0*S,L1*S,(Y0+190)*S],fill=RED); words((bc,Y0+98),'PARKING TICKET','sfx',150,PAPER,'form head',stroke=9,sfill=INK)
X=L0+60; H=[215,215,395,215]; y=Y0+215
for (a,b),h in zip(TEXT['form'],H):
    left(X,y,a,'sfx',80,RED,'form'); z=66
    if b: left(X,y+94,b,'talk',z,INK,'form')
    else:
        x=X
        for t,on in TEXT['loud']:
            d.rectangle([x*S,(y+108)*S,(x+52)*S,(y+160)*S],outline=INK,width=6*S); on and d.line([((x+6)*S,(y+130)*S),((x+24)*S,(y+156)*S),((x+72)*S,(y+88)*S)],fill=RED,width=14*S,joint='curve'); left(x+82,y+94,t,'talk',z,INK,'form'); x+=82+C.size(t,'talk',z)[0]+85
    y+=h; d.line([(L0*S,(y-8)*S),(L1*S,(y-8)*S)],fill=INK,width=4*S) if h is not H[-1] or a!=TEXT['form'][-1][0] else None
def photo(n,box,cap,cx,cy,rot,w=560,h=385):
    """a snapshot clipped to the form"""
    a=Image.open(n).convert('RGB'); x,y_,ww=[v*a.width for v in box]; hh=ww*h/w; a=a.crop([round(v) for v in(x-ww/2,y_-hh/2,x+ww/2,y_+hh/2)]).resize((w*S,h*S),Image.LANCZOS)
    p=Image.new('RGBA',((w+60)*S,(h+150)*S),PAPER+(255,)); g=ImageDraw.Draw(p); g.rectangle([0,0,p.width-1,p.height-1],outline=INK,width=7*S); p.paste(a,(30*S,30*S)); g.rectangle([30*S,30*S,(w+30)*S,(h+30)*S],outline=INK,width=5*S); g.text((p.width/2,(h+90)*S),cap,font=font('sfx',72*S),fill=INK,anchor='mm')
    p=p.rotate(rot,Image.BICUBIC,expand=True); q=(round(cx*S-p.width/2),round(cy*S-p.height/2)); LOG.append(('photo',q[0]/S,q[1]/S,(q[0]+p.width)/S,(q[1]+p.height)/S,72)); sh.paste(p.convert('RGB'),q,p.getchannel('A'))
photo(plan.home(plan.CH[13])+'/02.png',(.50,.60,.86),'EXHIBIT A: A CAR',L1-345,Y1-300,4)
tx=L0+520; words((tx,2560),TEXT['foot'],'talk',60,INK,'foot',gap=1.15,stroke=12,sfill=PAPER)
words((tx,2745),TEXT['author'],'sfx',110,RED,'back author',stroke=9,sfill=INK)
# ---------- checks
bad=[]; say=lambda ok,t:(print('ok   ' if ok else 'FAIL ',t),ok or bad.append(t))
for n,l,t,r,b,z in LOG:
    lo,hi=(37.5,SX0) if r<SX0 else (SX0,SX1) if r<SX1+2 else (SX1,PW-37.5); g=(min(l-lo,hi-r)/D,min(t-TOP,BOT-b)/D); need=.0615 if n.startswith('spine') else .125; say(g[0]>=need and g[1]>=.125 and z*72/D>=7,f'{n}: {g[0]:.3f} in from the sides, {g[1]:.3f} in from top/bottom, {z*72/D:.0f} pt')
say(all(r<=BX[0] or b<=BX[1] or l>=BX[2] for _,l,t,r,b,_z in LOG),'no words where KDP prints the barcode')
say([c for _,c in sh.crop([round(v*S) for v in BX]).getcolors(1<<24)]==[GROUND],'plain ground where KDP prints the barcode')
print(f'{PAGES} pages: spine {SPINE:.3f} in, cover {WIN:.3f} x {HIN} in, {sh.size[0]} x {sh.size[1]} px')
out=os.path.join(sys.argv[2] if len(sys.argv)>2 else HERE,'shrimp-detective-volume-3-cover'); os.makedirs(os.path.dirname(out),exist_ok=True); sh.resize((PW//2,PH//2),Image.LANCZOS).save(out+'-preview.jpg',quality=90)
# ---------- CMYK pdf, one flat picture, no profile. every colour is a mix of paper, ink and red
x=np.asarray(sh).astype('f4'); M=np.linalg.pinv(np.array([[a-255 for a in INK],[a-255 for a in RED]],'f4').T); w=np.clip((x-255)@M.T,0,1); k,r=w[...,0:1],w[...,1:2]; s=np.maximum(k+r,1); k/=s; r/=s
cm=np.clip((k*np.array([.4,.3,.3,1.],'f4')+r*np.array([0,.93,.95,0],'f4'))*255+.5,0,255).astype('u1'); h,w_,_=cm.shape
pdf=pikepdf.new(); pdf.docinfo['/Title']='Shrimp Detective, Volume 3, cover'; pdf.docinfo['/Author']='Ken Wheadon'; pt=(WIN*72,HIN*72); pg=pdf.add_blank_page(page_size=pt)
im=pikepdf.Stream(pdf,zlib.compress(cm.tobytes(),9)); im.stream_dict=pikepdf.Dictionary(Type=pikepdf.Name.XObject,Subtype=pikepdf.Name.Image,Width=w_,Height=h,ColorSpace=pikepdf.Name.DeviceCMYK,BitsPerComponent=8,Filter=pikepdf.Name.FlateDecode)
pg.Resources=pikepdf.Dictionary(XObject=pikepdf.Dictionary(I=im)); pg.Contents=pikepdf.Stream(pdf,f'q {pt[0]:.4f} 0 0 {pt[1]:.4f} 0 0 cm /I Do Q'.encode())
pdf.save(out+'.pdf'); say(os.path.getsize(out+'.pdf')<40e6,f"pdf {os.path.getsize(out+'.pdf')/1e6:.1f} MB"); print('PASS' if not bad else bad); sys.exit(bool(bad))
