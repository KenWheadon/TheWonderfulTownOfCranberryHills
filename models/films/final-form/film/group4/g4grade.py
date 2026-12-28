"""g4grade.py SCENE test names... | SCENE film  : the fx.py tone curve without its fire and smoke pass, plus titles"""
import sys,os,json,glob
sys.argv,av=['x'],sys.argv
import numpy as np,cv2,OpenEXR
from fx import tone
from PIL import Image,ImageDraw,ImageFont
from multiprocessing import Pool
S=av[1];O=f'~/w/g4/{S}';LB='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
def rd(p):
    with OpenEXR.File(p) as f:
        ch=f.channels();a=ch['RGB'].pixels if 'RGB' in ch else np.stack([ch[c].pixels for c in 'RGB'],-1)
    return np.asarray(a,np.float32)
DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def between(p):
    """a frame that was not rendered: its two neighbours moved half way along the optical flow (group 1's method)"""
    d,n=os.path.split(p);i=int(n[:5]);A,B=rd(f'{d}/{i-1:05d}.exr'),rd(f'{d}/{i+1:05d}.exr');g=lambda a:((np.clip(a@np.array([.21,.71,.08],np.float32),0,2)/2)**.45*255).astype(np.uint8)
    a,b=g(A),g(B);H,W=a.shape;Y,X=np.mgrid[0:H,0:W].astype(np.float32);f=DIS.calc(a,b,None);r=DIS.calc(b,a,None);w=lambda q,F:cv2.remap(q,X-.5*F[...,0],Y-.5*F[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    m=.5*(np.clip(w(A,f),0,None)+np.clip(w(B,r),0,None));return m+SHP*(m-cv2.GaussianBlur(m,(0,0),1.0))
def load(p):
    a=rd(p) if os.path.exists(p) and not MADE else between(p);H,W=a.shape[:2];q=cv2.resize(np.minimum(a,8),(W//4,H//4),interpolation=cv2.INTER_AREA);hi=np.maximum(q-.9,0);g=cv2.GaussianBlur(hi,(0,0),W/4/40)*.22;return a+cv2.resize(g,(W,H))
OV={};MADE=0;SHP=dict(s5=.12,s6=.055,s13a=.05).get(S,0)      # just enough to match the sharpness of the rendered frames
try:exec(open(f'~/w/g4ov_{S}.py').read())
except FileNotFoundError:pass
def one(a):
    p,o,n,t=a;im=tone(load(p))
    if n in OV:im=np.asarray(OV[n](Image.fromarray(im),t))
    cv2.imwrite(o,im[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,97])
def cmp_(f):
    """a made frame against the rendered one"""
    global MADE
    p=f'{O}/ex/{f:05d}.exr';R=tone(load(p));MADE=1;M=tone(load(p));MADE=0;d=np.abs(R.astype(int)-M).max(-1);s=lambda a:cv2.Laplacian(cv2.cvtColor(a,cv2.COLOR_RGB2GRAY),cv2.CV_64F).var()**.5;x=cv2.GaussianBlur(d.astype(np.float32),(0,0),6);y_,x_=np.unravel_index(x.argmax(),x.shape);y_=min(max(y_,120),600);x_=min(max(x_,200),1080);c=lambda a:a[y_-120:y_+120,x_-200:x_+200]
    cv2.imwrite(f'{O}/cmp_{f:05d}.jpg',np.hstack([c(R),c(M)])[...,::-1]);return f,'pixels off by >12: %.2f%%'%((d>12).mean()*100),'mean %.2f'%d.mean(),'sharp real %.2f made %.2f'%(s(R),s(M)),'worst at',(x_,y_)
if __name__=='__main__':
    if av[2]=='cmp':
        with Pool(4) as p:
            for r in p.map(cmp_,[int(f) for f in av[3:]]):print(*r)
        sys.exit()
    if av[2]=='test':
        fs=av[3:];J=[(f'{O}/t/{n}.exr',f'{O}/t/{n}.jpg',n.split('_')[0],float(n.split('_')[1])) for n in fs]
        for j in J:
            if os.path.exists(j[0]):one(j)
        c=2 if len(fs)<5 else 3;w,h=(800,450) if c==2 else (640,360);im=Image.new('RGB',(c*w,-(-len(fs)//c)*h));d=ImageDraw.Draw(im)
        for i,n in enumerate(fs):
            p=(i%c*w,i//c*h)
            if os.path.exists(f'{O}/t/{n}.jpg'):im.paste(Image.open(f'{O}/t/{n}.jpg').resize((w,h)),p)
            d.text((p[0]+5,p[1]+4),n,fill=(255,255,0))
        im.save(f'{O}/t.jpg',quality=88)
    else:
        os.makedirs(O+'/fr',exist_ok=True);J=[(f'{O}/ex/{a+i:05d}.exr',f'{O}/fr/{a+i:05d}.jpg',n,i/24) for n,a,k in json.load(open(O+'/edit.json')) for i in range(k)]
        with Pool(4) as p:p.map(one,J,chunksize=12)
        print('graded',len(J))
