"""titles: puts the booth pictures on ID cards. tcomp.py out_dir [frame ...]"""
import sys,os,math,random,numpy as np,cv2,glob,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
ED={n:(a,k) for n,a,k in json.load(open('~/w/edit.json'))};OUT=sys.argv[1];ONLY=[int(x) for x in sys.argv[2:]]
F='/usr/share/fonts/truetype/';B_=F+'dejavu/DejaVuSans-Bold.ttf';R_=F+'dejavu/DejaVuSans.ttf';M_=(glob.glob(F+'**/LiberationMono-Bold.ttf',recursive=True)+glob.glob(F+'**/DejaVuSansMono-Bold.ttf',recursive=True)+[B_])[0]
if not os.path.exists(B_):B_=R_=sorted(glob.glob(F+'**/*Bold.ttf',recursive=True))[0]
ft=lambda p,s:ImageFont.truetype(p,s)
ss=lambda a,b,t:(lambda u:u*u*(3-2*u))(max(0,min(1,(t-a)/(b-a))))
W,H=1280,720;rg=np.random.default_rng(3);FL=22
CARDS=[('t_fin',55,'FINLEY, MR.','UNDETERMINED','OVEREXPOSED','0001'),('t_eel',50,'EEL, DRY EYE','FRIED','BLINKED','0002'),('t_puddle',50,'CRAB, TRACKSUIT','LIQUID','REFORM','0003'),('t_clerk',50,'WITHHELD','STAFF','APPROVED','0004'),('t_notary',50,'HANDS, SPAGHETTI','NOTARY','REMOVE HANDS','0005'),('t_anchor',48,'ANCHOR, NEWS','PRONE','PLEASE STAND','0006'),('t_sewer',62,'MAN, SEWER','LONG','1 OF 1','0007'),('t_gnome',49,'GNOME','HUNGRY','VOID','0008')]
TITLE=480-sum(c[1] for c in CARDS)
def grain(h,w,s,k):
    a=rg.standard_normal((h//s+1,w//s+1)).astype(np.float32);return cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC)*k
# a green blotter under a desk lamp
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);lampl=np.exp(-(((xx-420)/820)**2+((yy-250)/560)**2));DESK=np.array([44,60,50],np.float32)*(1+grain(H,W,1,.10)+grain(H,W,3,.07))[...,None]*(.35+.85*lampl[...,None])
PAP=1+grain(H,W,1,.012)+grain(H,W,40,.012)
LIGHT=(.72+.34*lampl)[...,None]*np.array([1.02,1.0,.95],np.float32)
CW,CH=1060,600;CX,CY=(W-CW)//2,(H-CH)//2
def rmask(w,h,r):
    im=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(im).rounded_rectangle((0,0,w*2-1,h*2-1),r*2,fill=255);return np.asarray(im.resize((w,h),Image.LANCZOS),np.float32)/255
CMASK=rmask(CW,CH,22)
def face(c):
    n,k,name,form,st,no=c;im=Image.new('RGB',(CW,CH),(226,221,206));d=ImageDraw.Draw(im);d.rectangle((0,0,CW,78),fill=(34,52,58));d.text((36,39),'BUREAU OF FORMS',font=ft(B_,34),fill=(232,226,208),anchor='lm');d.text((CW-36,39),'IDENTIFICATION',font=ft(R_,24),fill=(190,200,196),anchor='rm')
    if n!='t_sewer':
        x=500
        for y,l,v,s in((128,'NAME',name,42 if len(name)<15 else 38),(240,'FORM',form,42),(352,'CARD NO.',no,34)):d.text((x,y),l,font=ft(R_,19),fill=(110,108,98));d.line((x,y+80,CW-40,y+80),fill=(150,146,132),width=2);d.text((x,y+74),v,font=ft(M_,s),fill=(30,32,38),anchor='ls')
        d.text((x,470),'If found, return to a form.',font=ft(R_,19),fill=(120,117,106));q=random.Random(int(no));bx=x
        while bx<CW-60:w=q.choice((2,3,5));d.rectangle((bx,512,bx+w,560),fill=(40,40,42));bx+=w+q.choice((3,4,7))
    else:
        for x,l,v in((36,'NAME',name),(420,'FORM',form),(760,'CARD NO.',no)):d.text((x,506),l,font=ft(R_,17),fill=(110,108,98));d.text((x,566),v,font=ft(M_,34),fill=(30,32,38),anchor='ls')
    return np.asarray(im,np.float32)
def stamp(txt):
    f=ft(B_,46);w=int(f.getlength(txt))+44;im=Image.new('L',(w,84),0);d=ImageDraw.Draw(im);d.rounded_rectangle((3,3,w-4,80),8,outline=255,width=6);d.text((w/2,42),txt,font=f,fill=255,anchor='mm');a=np.asarray(im,np.float32)/255;a*=np.clip(.86+cv2.resize(rg.standard_normal((30,w//3)).astype(np.float32),(w,84))*.30,0,1);return np.asarray(Image.fromarray((a*255).astype(np.uint8)).rotate(-9 if len(txt)%2 else 8,expand=True,resample=Image.BICUBIC),np.float32)/255
def photo(n,i):
    a,k=ED[n];return cv2.imread(f'~/w/fr/{a+min(i,k-1):05d}.jpg')[...,::-1].astype(np.float32)
def noise2(h,w,s,seed):r=np.random.default_rng(seed);return cv2.resize(r.random((h//s+2,w//s+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
def drip(im,t):
    """bean sauce runs down over the card; a bean arrives"""
    h,w=im.shape[:2];Y,X=np.mgrid[0:h,0:w].astype(np.float32);D=np.full((h,w),99,np.float32)
    for x,s,l,r in((250,0,330,15),(292,.25,170,10),(212,.4,120,8),(330,.55,70,7)):
        u=ss(s*.6,s*.6+1.1,t);y1=-10+l*u;xc=x+5*np.sin(Y*.03+x);D=np.minimum(D,np.where(Y<y1,abs(X-xc)-r*(.75+.25*np.sin(Y*.05)),np.hypot(X-xc,(Y-y1)*.8)-r*1.25))
    D=np.minimum(D,Y-(10+9*np.sin(X*.045)+5*np.sin(X*.11))*(ss(0,.4,t)) + 90*np.clip(abs(X-262)/110-.8,0,1)+(0 if t>0 else 99));a=np.clip(.5-D,0,1)[...,None];sh=np.clip(1-abs(D+5)/9,0,1)[...,None];out=im*(1-.35*np.clip(1-(np.roll(D,5,0))/8,0,1)[...,None]*(1-a));c=np.array([188,74,22],np.float32)*(1-.25*sh)+np.array([90,60,40],np.float32)*(np.exp(-((D+4)/2.4)**2)*(np.sin(X*.2+Y*.05)>0))[...,None];out=out*(1-a)+c*a
    y=-30+290*ss(.25,1.05,t);q=Image.fromarray(np.clip(out,0,255).astype(np.uint8));o=Image.new('RGBA',(120,120),(0,0,0,0));d=ImageDraw.Draw(o);d.ellipse((22,38,98,84),fill=(172,92,44,255));d.arc((28,42,92,80),200,300,fill=(226,160,110,255),width=5);o=o.resize((84,84),Image.LANCZOS).rotate(28,resample=Image.BICUBIC);q.paste(o,(212,int(y)),o);return np.asarray(q,np.float32)
def burnmask(h,w,t):
    Y,X=np.mgrid[0:h,0:w].astype(np.float32);n=noise2(h,w,26,5)*.6+noise2(h,w,8,6)*.4;return np.hypot((X-235),(Y-215))/330+(n-.5)*.35-(.05+.95*t)
def bites(h,w,t):
    D=np.full((h,w),99,np.float32);Y,X=np.mgrid[0:h,0:w].astype(np.float32);q=random.Random(4);L=[(w-20,40),(w-130,30),(w-40,160),(w-190,120),(w-300,30),(w-90,290),(w-260,220),(w-420,110),(w-180,400),(w-380,300)]
    for i,(x,y) in enumerate(L):
        if t<i*.075:break
        for j in range(7):a=j/7*6.28+i;D=np.minimum(D,np.hypot(X-x-62*math.cos(a),Y-y-62*math.sin(a))-46)
        D=np.minimum(D,np.hypot(X-x,Y-y)-80)
    return D
FACES={};ST={}
def frame(g):
    f=g
    for c in CARDS:
        if f<c[1]:break
        f-=c[1]
    else:return title(f)
    n,k,name,form,st,no=c
    if n not in FACES:FACES[n]=face(c);ST[n]=stamp(st)
    im=FACES[n].copy();fz=f>=FL;p=photo(n,min(f,FL));t=(f-FL)/24
    if fz:p=np.clip(p*(1+.9*math.exp(-t*7))+60*math.exp(-t*5),0,255)
    if n!='t_sewer':
        h,w=462,410;q=cv2.resize(p[:,320:960][:, 320-319:320+319],(w,h),interpolation=cv2.INTER_AREA);im[104:104+h,44:44+w]=q;cv2.rectangle(im,(43,103),(44+w,104+h),(120,118,108),2)
    else:
        w=238;h=372
        for i in range(4):
            q=cv2.resize(p[180-90:180-90+500,i*320:i*320+320],(w,h),interpolation=cv2.INTER_AREA)
            on=f>=FL+i*4 if fz else True;x=36+i*(w+12)
            if fz and not on:q=q*.0+np.array([40,44,46])
            elif fz:q=np.clip(q+150*math.exp(-(f-FL-i*4)/24*9),0,255)
            im[98:98+h,x:x+w]=q;cv2.rectangle(im,(x-1,97),(x+w,98+h),(120,118,108),2);lb=Image.new('RGB',(70,22),(226,221,206));ImageDraw.Draw(lb).text((35,11),f'{i+1} OF 4',font=ft(R_,15),fill=(60,60,58),anchor='mm');im[98+h-26:98+h-4,x+w-74:x+w-4]=np.asarray(lb,np.float32)
    s0=FL+(9 if n!='t_sewer' else 20);sh=[0,0]
    if f>=s0:
        a=ST[n];z=1+.5*max(0,1-(f-s0)/2);a=cv2.resize(a,None,fx=z,fy=z) if z>1 else a;h,w=a.shape;cx,cy=(815,408) if n!='t_sewer' else (640,520);y0,x0=max(0,int(cy-h/2)),max(0,int(cx-w/2));a=a[:CH-y0,:CW-x0];r=im[y0:y0+a.shape[0],x0:x0+a.shape[1]];r[:]=r*(1-a[...,None]*.86)+np.array([170,34,26])*a[...,None]*.86
        if f-s0<4:sh=[(3,-2),(-2,2),(1,-1),(0,0)][f-s0]
    al=CMASK.copy()
    if n=='t_clerk' and f>FL+10:im=drip(im,(f-FL-10)/24)
    em=0
    if n=='t_fin' and t>.25:
        D=burnmask(CH,CW,(t-.25)/1.15);al=al*(D>0);im=im*np.clip(.05+D*7,0,1)[...,None];e=np.exp(-((D-.012)/.010)**2);im+=e[...,None]*np.array([255,120,30],np.float32);em=e*(D>-.01)
    if n=='t_gnome' and t>.42:D=bites(CH,CW,t-.42);al=al*np.clip(D+.5,0,1);im=im*(1-.25*np.clip(1-D/4,0,1))[...,None]
    im=im*PAP[:CH,:CW,None]
    # lay on the desk with a slow push and a small tilt
    i=[c_[0] for c_ in CARDS].index(n);an=[-1.6,1.3,-.8,1.8,-1.2,1.0,-.6,1.5][i]+.25*f/k;z=1.0+.022*f/k;return lay(im,al,an,z,sh,f,fz)
def lay(im,al,an,z,sh,f,fz,bg=None):
    h,w=al.shape;M=cv2.getRotationMatrix2D((w/2,h/2),an,z);M[:,2]+=[(W-w)/2+sh[0],(H-h)/2+sh[1]];c=cv2.warpAffine(im.astype(np.float32),M,(W,H),flags=cv2.INTER_LINEAR);a=cv2.warpAffine(al.astype(np.float32),M,(W,H),flags=cv2.INTER_LINEAR);s=cv2.GaussianBlur(np.roll(a,(16,11),(0,1)),(0,0),13);o=(DESK if bg is None else bg)*(1-.62*s)[...,None];o=o*(1-a[...,None])+c*LIGHT*a[...,None]
    if fz:
        t=(f-FL)/24;b=math.exp(-t*11);o=o+(255-o)*b*.93
    elif f==FL-1:o=o*1.0
    return o
def title(f):
    """Form 9, Box 1 empty"""
    if 'T' not in FACES:
        S=2;w,h=1000,1414;im=Image.new('RGB',(w,h),(238,234,222));d=ImageDraw.Draw(im);d.rectangle((0,0,w,8),fill=(238,234,222));d.rectangle((50,70,950,330),fill=(24,24,26));d.text((500,135),'FORM 9',font=ft(B_,54),fill=(238,234,222),anchor='mm');d.text((500,245),'FINAL FORM',font=ft(B_,118),fill=(238,234,222),anchor='mm');d.rectangle((50,360,950,600),outline=(24,24,26),width=4);d.text((74,392),'1.  What are you?',font=ft(B_,34),fill=(24,24,26),anchor='lm');d.line((74,560,926,560),fill=(150,146,132),width=2);FACES['T']=np.asarray(im,np.float32)
    im=FACES['T'];z=1.02+.05*f/TITLE;h=720;return lay(im[:800]*(1+0*PAP[0,0]),np.ones((800,1000),np.float32),-.8,z*1.0,(0,48),FL+f+(3 if f else 0),True)
def save(g):
    o=frame(g);n=np.random.default_rng(g).standard_normal((H,W,1)).astype(np.float32)*2.2;o=np.clip(o+n,0,255).astype(np.uint8);cv2.imwrite(f'{OUT}/{g:05d}.jpg',o[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,97])
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    from multiprocessing import Pool
    L=ONLY or range(480)
    with Pool(4) as p:p.map(save,L,chunksize=12)
