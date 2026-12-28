"""cuts the 25 s burger ad from the plates: camera moves, cheap TV graphics, then the jingle stops. adcut.py [frame ...] writes test frames, without arguments everything"""
import os,sys;os.environ['SCN']='b1';sys.path.insert(0,'~/w')
import cv2,numpy as np,math,glob
from PIL import Image,ImageDraw,ImageFont
from gfx import load,tone
W,H,FPS=1280,720,24;D='~/w/b1/';F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
if not os.path.exists(F):F=[f for f in glob.glob('/usr/share/fonts/truetype/**/*Bold.ttf',recursive=True)][0]
def fnt(s):return ImageFont.truetype(F,s)
PL={}
def plate(n):
    if n not in PL:
        c=D+f't/P{n}.npy'
        if not os.path.exists(c):
            a=load(D+f't/P{n}.exr')[0];lo=np.minimum(a,8);a=a+.05*cv2.GaussianBlur(lo,(0,0),14);np.save(c,tone(a))
        PL[n]=np.load(c)
    return PL[n]
def view(im,z,cx=.5,cy=.5,dx=0,dy=0):
    """z zoom, centre in 0..1"""
    h,w=im.shape[:2];s=w/W/z;M=np.float32([[s,0,cx*w-s*W/2+dx],[0,s,cy*h-s*H/2+dy]]);M[0,2]=np.clip(M[0,2],0,w-s*W);M[1,2]=np.clip(M[1,2],0,h-s*H);return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA|cv2.WARP_INVERSE_MAP if s>1.3 else cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP)
RED,YEL,CRM=(196,26,16),(255,208,64),(250,240,220)
def text(s,sz,fill,edge=(40,8,4),w=.07,edge2=None,rot=0,shear=0):
    f=fnt(sz);e=max(2,int(sz*w));e2=int(e*2.0) if edge2 else 0;b=f.getbbox(s,stroke_width=e+e2);im=Image.new('RGBA',(b[2]-b[0]+30,b[3]-b[1]+30),(0,0,0,0));d=ImageDraw.Draw(im);p=(15-b[0],15-b[1])
    d.text((p[0]+sz*.05,p[1]+sz*.06),s,font=f,fill=(0,0,0,150),stroke_width=e+e2,stroke_fill=(0,0,0,150))
    if edge2:d.text(p,s,font=f,fill=edge2,stroke_width=e+e2,stroke_fill=edge2)
    d.text(p,s,font=f,fill=fill,stroke_width=e,stroke_fill=edge);return im.rotate(rot,expand=True,resample=Image.BICUBIC) if rot else im
def burst(r,n=18,c1=YEL,c2=RED,k=.80,ph=0):
    S=2;im=Image.new('RGBA',(2*r*S+20,)*2,(0,0,0,0));d=ImageDraw.Draw(im);c=r*S+10
    for q,col in((1,c2),(.91,c1)):d.polygon([(c+(r*S*q)*(1 if i%2==0 else k)*math.cos(math.pi*i/n+ph),c+(r*S*q)*(1 if i%2==0 else k)*math.sin(math.pi*i/n+ph)) for i in range(2*n)],fill=col)
    return im.resize((2*r+10,)*2,Image.LANCZOS)
def badge(lines,r,rot=-10,c1=YEL,c2=RED,ink=RED):
    im=burst(r,c1=c1,c2=c2);d=Image.new('RGBA',im.size,(0,0,0,0));dd=ImageDraw.Draw(d);y=im.size[1]/2-sum(s for _,s in lines)*.55
    for s,z in lines:dd.text((im.size[0]/2,y+z*.55),s,font=fnt(z),fill=ink,anchor='mm');y+=z*1.1
    im.alpha_composite(d);return im.rotate(rot,expand=False,resample=Image.BICUBIC)
C={}
def memo(k,f):
    if k not in C:C[k]=f()
    return C[k]
def paste(im,ov,x,y,s=1.,a=1.,rot=0):
    if s<=.02 or a<=0:return
    o=ov
    if abs(s-1)>.004:o=o.resize((max(1,int(o.width*s)),max(1,int(o.height*s))),Image.BILINEAR)
    if rot:o=o.rotate(rot,expand=True,resample=Image.BICUBIC)
    if a<1:o=o.copy();o.putalpha(o.getchannel('A').point(lambda v:int(v*a)))
    im.paste(o,(int(x-o.width/2),int(y-o.height/2)),o)
ss=lambda a,b,t:(lambda u:u*u*(3-2*u))(max(0,min(1,(t-a)/(b-a))))
def pop(t,t0,d=.30):
    u=(t-t0)/d
    return 0 if u<=0 else 1+.22*math.exp(-u*3.2)*math.cos(u*7)-1*max(0,1-u*2.2) if u<2.5 else 1.
pop=(lambda t,t0,d=.30:0. if t<=t0 else max(.03,1-math.exp(-(t-t0)/d*4)*math.cos((t-t0)/d*5.5)))
def slam(t,t0,d=.16):return 0. if t<t0 else 1+2.2*max(0,1-(t-t0)/d)**1.5
yy,xx=np.mgrid[0:H//2,0:W//2].astype(np.float32);ANG=np.arctan2(yy-H/4,xx-W/4);RAD=np.hypot(yy-H/4,xx-W/4)
def rays(t):
    q=np.sin(ANG*12+t*1.5);k=np.clip(q*9,-1,1)[...,None]*.5+.5;c=np.array([214,34,18.])*(1-k)+np.array([250,176,34.])*k;c=c*(1.08-.35*(RAD/420)[...,None]);return cv2.resize(np.clip(c,0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR)
def band(im,s,t,t0,y=622,sub=None):
    """lower third that slides in from the left"""
    def mk():
        T=text(s,58,CRM,edge=(90,8,4),w=.05);o=Image.new('RGBA',(T.width+120,96),(0,0,0,0));d=ImageDraw.Draw(o);d.polygon([(0,0),(o.width,0),(o.width-42,95),(0,95)],fill=(150,14,8,255));d.polygon([(0,8),(o.width-20,8),(o.width-56,87),(0,87)],fill=(206,30,18,255));o.alpha_composite(T,(44,48-T.height//2));return o
    o=memo(('band',s),mk);u=1-(1-min(1,max(0,(t-t0)/.35)))**3
    if t>t0:im.paste(o,(int(-o.width*(1-u)),y-48),o)
def tag(s):
    def mk():
        T=text(s,34,(60,14,8),edge=(255,236,170),w=.02);o=Image.new('RGBA',(T.width+34,56),(0,0,0,0));d=ImageDraw.Draw(o);d.polygon([(0,28),(22,2),(o.width-2,2),(o.width-2,54),(22,54)],fill=(255,214,70,255),outline=(150,30,14,255),width=3);d.ellipse((18,23,28,33),fill=(90,20,10,255));o.alpha_composite(T,(24,28-T.height//2));return o
    return memo(('tag',s),mk)
HF=sorted(glob.glob(D+'ex/*.exr'));HC={}
def hero(i):
    i=min(max(0,i),len(HF)-1)
    if i not in HC:HC.clear();HC[i]=tone(load(HF[i])[0]) if HF else np.zeros((H,W,3),np.uint8)
    return HC[i]
CUT=[0,3.0,6.4,9.8,12.6,15.0,19.5,25.0];LINES=[('b1_01',15.15),('b1_02',21.55)]
rng=np.random.default_rng(5);FL=[t for t in(19.5,19.58,20.35,20.42,20.50,22.9,22.98,23.9,23.95)]
def frame(f):
    t=f/FPS;k=sum(t>=c-1e-6 for c in CUT[1:-1]);u=t-CUT[k]
    if k==0:
        im=Image.fromarray(rays(t));p=memo('lg1',lambda:text('BURGER',190,YEL,edge=(120,10,4),edge2=CRM));q=memo('lg2',lambda:text('CRASH',240,CRM,edge=(150,16,8),edge2=YEL));sh=8*math.exp(-max(0,u-.95)*7)*math.sin(u*70)*(u>.95)
        paste(im,p,640+sh,235+sh,slam(u,.30),1,5);paste(im,q,640-sh,470+sh,slam(u,.85),1,-4+3*math.exp(-max(0,u-.85)*6)*math.cos(u*30));paste(im,memo('nw',lambda:badge([('NOW',46),('SORT OF',40),('OPEN',46)],120,12)),1115,585,pop(u,1.6))
    elif k==1:
        im=Image.fromarray(view(plate('din'),1.04+.055*u,.44+.030*u,.52));band(im,'PLENTY OF SEATING',u,.45)
    elif k==2:
        im=Image.fromarray(view(hero(int(u*FPS)),1.0));paste(im,memo('bg',lambda:text('THE BURGER',92,CRM,edge=(110,12,6),edge2=None)),400,95,slam(u,.25));paste(im,memo('pr',lambda:badge([('ONLY',44),('$0.00',70)],165,-10)),1060,235,pop(u,1.0),1,3*math.sin(u*5))
    elif k==3:
        im=Image.fromarray(view(plate('fries'),1.10-.03*u+.10,.5+.02*u,.50));paste(im,memo('fr',lambda:text('THE FRIES',92,CRM,edge=(110,12,6))),380,95,slam(u,.2));paste(im,memo('pf',lambda:badge([('SOME',46),('ARE HOT',43)],150,9)),1075,250,pop(u,.9),1,3*math.sin(u*5))
    elif k==4:
        im=Image.fromarray(view(plate('cnt'),1.05+.05*u,.46,.55));band(im,'NO WAITING. NO ANYONE.',u,.3)
    elif k==5:
        im=Image.fromarray(view(plate('din'),1.10-.018*u,.47,.52));e=ss(3.1,3.2,u);a=memo('w1',lambda:text('WE CRASHED OUT!',112,YEL,edge=(120,10,4),edge2=CRM));sh=7*math.exp(-u*7)*math.sin(u*70)
        if u<1.12:paste(im,a,640+sh,330,slam(u,.05),1,-3)
        else:
            for i,(s,x,y) in enumerate((('CHAIR: FREE',560,560),('TABLE: FREE',760,395),('BALLOON: FREE',890,500),('FLOOR: FREE',330,610),('LAMP: FREE',650,95),('WALL: FREE',300,215),('SIGN: FREE',1040,640))):
                if not(e and i in(1,5)):paste(im,tag(s),x,y,pop(u,1.35+.27*i,.22),1,(-6,4,-3,5,3,-4,6)[i])
            if e:paste(im,memo('w2',lambda:text('EVERYTHING!',150,YEL,edge=(120,10,4),edge2=CRM)),640,300,slam(u,3.1),1,-3);paste(im,memo('w3',lambda:text('(basically)',52,CRM,edge=(110,12,6))),860,415,pop(u,3.6),1,-3)
    else:
        on=sum(t>=q for q in FL)%2==0;z=1.03+.012*u;a=view(plate('end' if on else 'endoff'),z,.5,.5,1.2*math.sin(t*.9),1.*math.sin(t*1.3));im=Image.fromarray(a)
    a=np.asarray(im)
    if k<6:    # tired broadcast look while the advert is running
        a=a.astype(np.int16);a[:,2:,0]=a[:,:-2,0];a[:,:-1,2]=a[:,1:,2];a[::3]-=a[::3]//24;a=np.clip(a+rng.integers(-5,6,(H,W,1)),0,255).astype(np.uint8)
    return a
if __name__=='__main__':
    os.makedirs(D+'fr',exist_ok=True)
    if len(sys.argv)>1:
        for f in sys.argv[1:]:Image.fromarray(frame(int(f))).save(D+f't/a{f}.jpg',quality=92)
    else:
        for f in range(600):Image.fromarray(frame(f)).save(D+f'fr/{f:05d}.jpg',quality=95)
