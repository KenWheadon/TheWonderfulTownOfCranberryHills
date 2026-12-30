"""cover.py [PAGES or BOOK.pdf] [OUTDIR] : the Amazon KDP paperback wrap (back, spine, front) in one PDF.
The page count alone sets the spine and the width; everything else follows. Change the words in TEXT. See README.md."""
import sys,os,math,random,zlib,numpy as np,cv2
import pikepdf
from PIL import Image,ImageDraw
from lettering import Pg,INK,PAPER,RED,font
HERE=os.path.dirname(os.path.abspath(__file__))
Image.MAX_IMAGE_PIXELS=None
TEXT=dict(
  title=('SHRIMP','DETECTIVE'), sub='EVERYTHING IS A CRIME.', vol=('VOLUME','1'), author='KEN WHEADON',
  spine=('SHRIMP DETECTIVE','1','WHEADON'),
  hook=('EVERYTHING','IS A CRIME.'),
  blurb=["He\u2019s a shrimp. He\u2019s a detective. He has one gun, one trench\ncoat and one solution, and it comes with meatballs.",
         "Then somebody turns his wife into spaghetti, and\nfor once it wasn\u2019t him."],
  foot='Six cases from the wonderful\ntown of Cranberry Hills.')
arg=sys.argv[1] if len(sys.argv)>1 else '190'
PAGES=int(arg) if arg.isdigit() else len(pikepdf.open(arg).pages); PAGES+=PAGES%2      # a book always has an even number of pages
if not 80<=PAGES<=600: sys.exit(f'{PAGES} pages: KDP prints 7 x 10 standard color from 72 to 600 pages, and words on the spine need 80')
D=300; SPINE=PAGES*.002252          # standard color on white paper, KDP help G201953020
WIN,HIN=.25+14+SPINE,10.25; PW,PH=round(WIN*D),round(HIN*D); S=2     # drawn and saved at 600 dpi, placed in 300ths
SX0=(.125+7)*D; SX1=SX0+SPINE*D; FX0=SX1; TOP=37.5; BOT=PH-37.5
sh=Image.new('RGB',(PW*S,PH*S),RED); C=Pg(sh); d=C.d; LOG=[]
def art(n): im=Image.open(f'{HERE}/art/{n}.png'); return im.convert('RGB'),im.getchannel('A')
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
        d.polygon(P,fill=INK)
def words(xy,t,fn,size,fill,name,**k):
    w,h=C.size(t,fn,size,k.get('gap',1.02)); st=k.get('stroke',0); LOG.append((name,xy[0]-w/2-st,xy[1]-h/2-st,xy[0]+w/2+st,xy[1]+h/2+st,size)); C.text(xy,t,fn,size,fill,**k)
def big(xy,t,size,name,rot=0,**k):
    C.sfx(xy,t,size,rot=rot,**k); T=Image.new('RGB',sh.size,(0,0,0)); c=Pg(T); c.sfx(xy,t,size,rot=rot,**{**k,'fill':PAPER,'edge':PAPER,'halo':None}); b=T.getbbox(); LOG.append((name,*[v/S for v in b],size))
# ---------- front
fc=FX0+1050; cy=1690; R0=900
rays((fc,cy),1010,2700,125,7,34,SX1+30,PW+3000)
d.ellipse([(fc-R0-11)*S,(cy-R0-11)*S,(fc+R0+11)*S,(cy+R0+11)*S],fill=INK); d.ellipse([(fc-R0)*S,(cy-R0)*S,(fc+R0)*S,(cy+R0)*S],fill=PAPER)
paste(*art('shrimp'),fc+140,2968,w=2230)
big((fc,325),TEXT['title'][0],415,'title 1',rot=2,fill=PAPER,edge=INK,halo=RED,seed=5,jit=.05)
big((fc,695),TEXT['title'][1],400,'title 2',rot=2,fill=PAPER,edge=INK,halo=RED,seed=11,jit=.05)
def shape(P,fill,line,halo): # a cut-out shape with a paper edge and an ink line, like the letters
    Q=[(x*S,y*S) for x,y in P]
    for w,c in((line+halo,PAPER),(line,INK)):
        if w: d.line(Q+Q[:2],fill=c,width=round(2*w*S),joint='curve')
    d.polygon(Q,fill=fill)
def burst(cx,cy,r0,r1,n,seed):
    r=random.Random(seed); return [(cx+R*math.cos(a),cy+R*math.sin(a)) for i in range(2*n) for a in[math.pi*(i+r.uniform(-.18,.18))/n] for R in[(r1 if i%2 else r0)*r.uniform(.93,1.07)]]
# the subtitle is a black slash that opens to the right and runs off the page; it stays clear of the spine
sy=2092; shape([(SX1+45,sy+185),(SX1+120,sy+92),(SX1+70,sy+45),(PW+60,sy-300),(PW+60,sy+125),(SX1+130,sy+300),(SX1+165,sy+225)],INK,0,16)
big((fc+26,sy+44),TEXT['sub'],215,'subtitle',rot=7.3,fill=PAPER,edge=INK,halo=None,seed=6,jit=.035,grow=.24,squash=1.22)
vx,vy=fc+668,1462; B1=burst(vx,vy,285,370,15,4); shape(B1,RED,12,14)
def centred(x,y,t,size,name,**k):
    """like big(), but it is what you see of the letters that sits on (x,y)"""
    T=Image.new('L',sh.size); T=T.convert('RGB'); Pg(T).sfx((x,y),t,size,**{**k,'fill':PAPER,'edge':PAPER,'halo':None}); l,t0,r,b_=[v/S for v in T.getbbox()]; big((2*x-(l+r)/2,2*y-(t0+b_)/2),t,size,name,**k)
bx,by=(min(p[0] for p in B1)+max(p[0] for p in B1))/2,(min(p[1] for p in B1)+max(p[1] for p in B1))/2; K=dict(rot=6,fill=PAPER,edge=INK,halo=None,seed=2)
centred(bx-4,by-137,TEXT['vol'][0],158,'volume',jit=.03,**K); centred(bx+4,by+72,TEXT['vol'][1],400,'volume number',jit=.0,**K)
def label(cx,cy,w,h,t,size,rot):
    k=2*S; m=Image.new('RGBA',((w+20)*k,(h+20)*k),(0,0,0,0)); g=ImageDraw.Draw(m); g.rounded_rectangle([10*k,10*k,(w+10)*k,(h+10)*k],h*k*.25,fill=RED,outline=INK,width=5*k); g.text((m.width/2,m.height/2),t,font=font('sfx',size*k),fill=PAPER,anchor='mm',stroke_width=3*k,stroke_fill=INK)
    m=m.rotate(rot,Image.BICUBIC,expand=True); m=m.resize((m.width//2,m.height//2),Image.LANCZOS); sh.paste(m.convert('RGB'),(round(cx*S-m.width/2),round(cy*S-m.height/2)),m.getchannel('A'))
paste(*art('plate-client'),fc-560,3120,w=930,line=5); paste(*art('plate-hydrant'),fc+720,3130,w=1010,line=5); paste(*[v.rotate(-13,Image.BICUBIC,expand=True) for v in art('bag')],fc+405,2620,w=300,line=5); BAG=(fc+408,2430)      # Cheato, behind the front plate and off to its right
label(*BAG,180,80,'CHEATO',57,-3)      # the bag's own label is too small to read at this size
paste(*art('plate-clown'),fc+40,3190,w=1130,line=5)
big((fc,2835),TEXT['author'],190,'author',fill=PAPER,edge=INK,halo=RED,seed=4,jit=.03)
# ---------- spine
sc=(SX0+SX1)/2; safe=SPINE*D-2*.0625*D
z=min(1.45,safe/91); fig,fa=art('spine-shrimp'); fw=91*z; fh=fw*fig.height/fig.width          # lettering and figure grow with the spine, up to a point
def side(t,size,edge):
    """a word that reads from top to bottom: its fill, its outline"""
    f=font('sfx',size*S); tr=size*S*.07; adv=[f.getlength(c)+tr for c in t]; m=Image.new('L',(int(sum(adv))+80,int(size*S*2)),0); e=m.copy(); px=40
    for c,v in zip(t,adv): ImageDraw.Draw(m).text((px,m.height/2),c,font=f,fill=255,anchor='lm'); ImageDraw.Draw(e).text((px,m.height/2),c,font=f,fill=255,anchor='lm',stroke_width=int(edge*S)); px+=v
    bb=e.getbbox(); return m.crop(bb).rotate(-90,expand=True),e.crop(bb).rotate(-90,expand=True)
W=[side(t,95*z,7*z) for t in TEXT['spine']]; y0,y1=335,PH-470; gap=(y1-y0-fh-sum(m.height/S for m,_ in W))/3; assert gap>60,'the spine words are too long'
paste(fig,fa,sc,y0+fh,w=fw); LOG.append(('spine figure',sc-fw/2,y0,sc+fw/2,y0+fh,99)); y=y0+fh+gap
for t,(m,e) in zip(TEXT['spine'],W):
    x=round(sc*S-m.width/2); LOG.append(('spine '+t,x/S,y,(x+m.width)/S,y+m.height/S,95*z))
    for M,c in((e,INK),(m,PAPER)): sh.paste(Image.new('RGB',M.size,c),(x,round(y*S)),M)
    y+=m.height/S+gap
# ---------- back
bc=37.5+1050; L0,L1=37.5+150,SX0-150
BX=(SX0-.25*D-600-38,BOT-.25*D-360-38,SX0,BOT)       # KDP prints its 2 x 1.2 in barcode somewhere in here: plain red, no words and no art
rays((bc,1500),1180,2700,125,9,34,-3000,SX0-30,(*BX[:3],PH))
big((bc,300),TEXT['hook'][0],300,'hook 1',rot=-2,fill=PAPER,edge=INK,halo=RED,seed=3,jit=.05); big((bc,580),TEXT['hook'][1],300,'hook 2',rot=-2,fill=PAPER,edge=INK,halo=RED,seed=8,jit=.05)
py0,py1=800,1800; q=[(L0,py0+18),(L1,py0-18),(L1,py1+10),(L0,py1-10)]; Q=[(x*S,y*S) for x,y in q]
wall=sh; pan=Image.new('RGB',sh.size,PAPER); sh=pan; C=Pg(sh); d=C.d          # the line-up
for i in range(9): y=py0+90+i*100; d.line([(0,y*S),(SX0*S,y*S)],fill=INK,width=(5 if i%2 else 3)*S); 
for i in range(0,9,2): y=py0+90+i*100; [d.text(((x)*S,(y-6)*S),str(7-i//2)+"'",font=font('talk',44*S),fill=INK,anchor=an) for x,an in((L0+22,'ls'),(L1-22,'rs'))]
fl=(py1-120)*S; d.rectangle([0,fl,SX0*S,sh.height],fill=INK)
B=py1-60; sd=(26,10,INK)
paste(*art('moth'),bc+590,B,h=770,shadow=sd); paste(*art('clown'),bc-265,B,h=760,shadow=sd); paste(*art('client'),bc-585,B,h=720,shadow=sd)
paste(*art('frog'),bc+170,B+190,h=790,shadow=sd)
paste(*art('hydrant'),bc-770,B+35,h=470,shadow=sd); paste(*art('stool'),bc-75,B+45,h=240,shadow=sd)
m=Image.new('L',sh.size,0); ImageDraw.Draw(m).polygon(Q,fill=255); wall.paste(pan,(0,0),m); sh=wall; C=Pg(sh); d=C.d; d.line(Q+Q[:2],fill=INK,width=9*S,joint='curve')
z=58; y=1875; bh=C.size('\n'.join(TEXT['blurb']),'talk',z,1.18)[1]+30+90; d.rectangle([L0*S,y*S,L1*S,(y+bh)*S],fill=PAPER,outline=INK,width=6*S); y+=45
for t in TEXT['blurb']:
    w,h=C.size(t,'talk',z,1.18); words((bc,y+h/2),t,'talk',z,INK,'blurb',gap=1.18); y+=h+30
tx=L0+490; words((tx,2560),TEXT['foot'],'talk',60,PAPER,'foot',gap=1.15,stroke=9,sfill=INK)
words((tx,2745),TEXT['author'],'sfx',110,PAPER,'back author',stroke=9,sfill=INK)
# ---------- checks
bad=[]; say=lambda ok,t:(print('ok   ' if ok else 'FAIL ',t),ok or bad.append(t))
for n,l,t,r,b,z in LOG:
    lo,hi=(37.5,SX0) if r<SX0 else (SX0,SX1) if r<SX1+2 else (SX1,PW-37.5); g=(min(l-lo,hi-r)/D,min(t-TOP,BOT-b)/D); need=.0615 if n.startswith('spine') else .125; say(g[0]>=need and g[1]>=.125 and z*72/D>=7,f'{n}: {g[0]:.3f} in from the sides, {g[1]:.3f} in from top/bottom, {z*72/D:.0f} pt')
say(all(r<=BX[0] or b<=BX[1] or l>=BX[2] for _,l,t,r,b,_z in LOG),'no words where KDP prints the barcode')
say([c for _,c in sh.crop([round(v*S) for v in BX]).getcolors(1<<24)]==[RED],'plain red where KDP prints the barcode')
print(f'{PAGES} pages: spine {SPINE:.3f} in, cover {WIN:.3f} x {HIN} in, {sh.size[0]} x {sh.size[1]} px')
out=os.path.join(sys.argv[2] if len(sys.argv)>2 else HERE,'shrimp-detective-cover'); os.makedirs(os.path.dirname(out),exist_ok=True); sh.resize((PW//2,PH//2),Image.LANCZOS).save(out+'-preview.jpg',quality=90)
# ---------- CMYK pdf, one flat picture, no profile. every colour is a mix of paper, ink and red
x=np.asarray(sh).astype('f4'); M=np.linalg.pinv(np.array([[a-255 for a in INK],[a-255 for a in RED]],'f4').T); w=np.clip((x-255)@M.T,0,1); k,r=w[...,0:1],w[...,1:2]; s=np.maximum(k+r,1); k/=s; r/=s
cm=np.clip((k*np.array([.4,.3,.3,1.],'f4')+r*np.array([0,.93,.95,0],'f4'))*255+.5,0,255).astype('u1'); h,w_,_=cm.shape
pdf=pikepdf.new(); pdf.docinfo['/Title']='Shrimp Detective cover'; pdf.docinfo['/Author']='Ken Wheadon'; pt=(WIN*72,HIN*72); pg=pdf.add_blank_page(page_size=pt)
im=pikepdf.Stream(pdf,zlib.compress(cm.tobytes(),9)); im.stream_dict=pikepdf.Dictionary(Type=pikepdf.Name.XObject,Subtype=pikepdf.Name.Image,Width=w_,Height=h,ColorSpace=pikepdf.Name.DeviceCMYK,BitsPerComponent=8,Filter=pikepdf.Name.FlateDecode)
pg.Resources=pikepdf.Dictionary(XObject=pikepdf.Dictionary(I=im)); pg.Contents=pikepdf.Stream(pdf,f'q {pt[0]:.4f} 0 0 {pt[1]:.4f} 0 0 cm /I Do Q'.encode())
pdf.save(out+'.pdf'); say(os.path.getsize(out+'.pdf')<40e6,f"pdf {os.path.getsize(out+'.pdf')/1e6:.1f} MB"); print('PASS' if not bad else bad); sys.exit(bool(bad))
