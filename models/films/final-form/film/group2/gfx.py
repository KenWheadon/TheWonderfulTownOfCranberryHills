"""fire, smoke, sparks and grading over the rendered EXR frames. fx.py shot...   |  fx.py still name_u ..."""
import sys,os,json,numpy as np,cv2,OpenEXR,glob,PyOpenColorIO as OC,importlib.util
from scipy.fft import dctn,idctn
cv2.setNumThreads(1);W_='~/w/'+os.environ['SCN']+'/'
bp_=importlib.util.find_spec('bpy').submodule_search_locations[0];cfg=OC.Config.CreateFromFile(glob.glob(bp_+'/**/colormanagement/config.ocio',recursive=True)[0])
def lin():
    for n in('Linear Rec.709','Linear Rec.709 (sRGB)','lin_rec709_scene','Linear'):
        if cfg.getColorSpace(n):return n
    return [c.getName() for c in cfg.getColorSpaces() if '709' in c.getName()][0]
LK=[l.getName() for l in cfg.getLooks() if 'Medium High' in l.getName() and 'AgX' in l.getName()][0]
dv=OC.LookTransform(src=lin(),dst='AgX Base sRGB' if cfg.getColorSpace('AgX Base sRGB') else 'AgX Log',looks=LK) if 0 else None
VT=OC.LegacyViewingPipeline();T_=OC.DisplayViewTransform();T_.setSrc(lin());T_.setDisplay('sRGB');T_.setView('AgX');VT.setDisplayViewTransform(T_);VT.setLooksOverrideEnabled(True);VT.setLooksOverride(LK);CPU=VT.getProcessor(cfg).getDefaultCPUProcessor()
def tone(a,ex=.24):
    a=np.maximum(a,0);l=a@np.array([.2126,.7152,.0722],np.float32);a=l[...,None]+(a-l[...,None])*1.14
    a=np.ascontiguousarray(np.maximum(a,0)*2**ex,np.float32);CPU.applyRGB(a);return (np.clip(a,0,1)*255+.5).astype(np.uint8)
_LC={}
def load(p):
    if p not in _LC:
        if len(_LC)>4:_LC.pop(next(iter(_LC)))
        _LC[p]=even(p) if os.path.exists(p) else between(p)
    return _LC[p]
KS,KU=.20,.17
def even(p):
    """a rendered frame; next to made frames it is softened a little so that sharpness does not pulse"""
    d,n=os.path.split(p)
    if not n[:5].isdigit():return load0(p)     # a test picture has no neighbours
    i=int(n[:5]);r=load0(p)
    if all(os.path.exists(f'{d}/{j:05d}.exr') for j in(i-1,i+1) if j>=0 and j<=max(LAST,i)):return r
    return r[0]*(1-KS)+cv2.GaussianBlur(r[0],(3,3),.85)*KS,r[1],r[2]
LAST=max([int(os.path.basename(q)[:5]) for q in glob.glob(W_+'ex/*.exr')]+[0])
DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def between(p):
    """a frame that was not rendered: its two neighbours moved half way along the optical flow"""
    d,n=os.path.split(p);i=int(n[:5]);A,B=load0(f'{d}/{i-1:05d}.exr'),load0(f'{d}/{i+1:05d}.exr');g=lambda a:(np.clip(a[0]@np.array([.21,.71,.08],np.float32),0,2)/2)**.45*255
    a,b=g(A).astype(np.uint8),g(B).astype(np.uint8);H,W=a.shape;Y,X=np.mgrid[0:H,0:W].astype(np.float32);f=DIS.calc(a,b,None);r=DIS.calc(b,a,None);w=lambda q,F,m=cv2.INTER_LINEAR:cv2.remap(q,X-.5*F[...,0],Y-.5*F[...,1],m,borderMode=cv2.BORDER_REPLICATE)
    c1,c2=w(A[0],f),w(B[0],r);c=(.5*(c1+c2)).astype(np.float32);B_=c-cv2.GaussianBlur(c,(3,3),.85);sh=lambda q:cv2.Laplacian(cv2.cvtColor(tone(q),cv2.COLOR_RGB2GRAY),cv2.CV_32F).std();k_=lambda u:np.clip(c+u*B_,c*.7,c*1.4)
    want=.5*sum(sh(q[0]*(1-KS)+cv2.GaussianBlur(q[0],(3,3),.85)*KS) for q in(A,B));u=0.;s0=sh(c);v=.25      # sharpen until it matches its neighbours
    for _ in range(3):
        s1=sh(k_(v))
        if abs(s1-want)<.004*want or abs(s1-s0)<1e-6:break
        u,s0,v=v,s1,float(np.clip(v+(want-s1)*(v-u)/(s1-s0),-.9,1.5))
    c=k_(v).astype(np.float32);return c,w(A[1],f,cv2.INTER_NEAREST),w(A[2],f,cv2.INTER_NEAREST)
def load0(p):
    with OpenEXR.File(p) as f:
        ch={}
        for part in f.parts:
            for k,c in part.channels.items():ch[k]=c.pixels
    ck=[k for k in ch if 'Combined' in k][0];C=ch[ck]
    if C.ndim==2:b=ck.rsplit('.',1)[0];C=np.stack([ch[b+'.'+q] for q in 'RGB'],-1)
    z=ch[[k for k in ch if 'Depth' in k or k.endswith('.Z')][0]];ix=ch[[k for k in ch if 'Index' in k or 'IndexOB' in k][0]]
    g=lambda a:np.asarray(a if a.ndim==2 else a[...,0],np.float32)
    return np.asarray(C[...,:3],np.float32),g(z),g(ix)
GW,GH=640,360
yy,xx=np.mgrid[0:GH,0:GW].astype(np.float32);kx=np.pi*np.arange(GW)/GW;ky=np.pi*np.arange(GH)/GH;K2=(2*np.cos(kx)[None]-2+2*np.cos(ky)[:,None]-2).astype(np.float32);K2[0,0]=1
rng=np.random.default_rng(7)
def tnoise(s,n=512):
    k=np.fft.fftfreq(n)*n;r=np.hypot(k[None],k[:,None]);a=np.fft.ifft2(np.fft.fft2(rng.standard_normal((n,n)))*np.exp(-((r-n/s)/(n/s*.6))**2)).real;a-=a.min();return (a/a.max()).astype(np.float32)
N1,N2,N3=tnoise(48),tnoise(26),tnoise(90)
def samp(N,x,y):return cv2.remap(N,np.mod(x,511).astype(np.float32),np.mod(y,511).astype(np.float32),cv2.INTER_LINEAR)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
class Sim:
    def __init__(s):s.u=np.zeros((GH,GW),np.float32);s.v=s.u.copy();s.T=s.u.copy();s.S=s.u.copy();s.t=0;s.P=[]
    def disc(s,x,y,r):
        r=max(r,.8);return np.exp(-(((xx-x)**2+(yy-y)**2)/(r*r)))
    def step(s,A,mask,occ,sub=3):
        dt=1/24/sub;ext_=any(e['k']=='ext' for e in A['fx']);fire=[e for e in A['fx'] if e['k']=='fire'];mm=np.median([e['m'] for e in A['fx']])*GW if A['fx'] else 300
        if fire:mm=fire[0]['m']*GW
        if fire:
            e=fire[0];hy=e['p'][1]*GW;hx=e['p'][0]*GW;dy=(yy-hy)/mm;w=1-.74*ss(.10,.36,dy)-.20*ss(.45,.95,dy);M=(mask>.5).astype(np.uint8)
            q=max(2,int(.055*mm));er=cv2.erode(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*q+1,2*q+1)));edge=(M-er).astype(np.float32);inn=er.astype(np.float32)*ss(.16,.34,dy)*.8;src0=(edge*1.0+inn*.5)*w*(1-e.get('cut',0));src0=cv2.GaussianBlur(src0.astype(np.float32),(0,0),1.1)
        for _ in range(sub):
            s.t+=dt;t=s.t;u,v=s.u,s.v
            if fire:
                g=130/mm;n=.6*samp(N1,xx*g+37*np.sin(t*.7),yy*g+t*170)+.4*samp(N2,xx*g*1.3-t*60,yy*g*1.3+t*260)
                f=ss(.50-.28*min(1.6,e['s']),.80-.28*min(1.6,e['s']),n)*src0;s.T=np.maximum(s.T,np.minimum(1,f*1.1));v-=f*mm*3.2*dt*8*.35
            for e2 in A['fx']:
                k=e2['k'];x,y=e2['p'][0]*GW,e2['p'][1]*GW;m=e2['m']*GW;d=e2.get('d',[0,-1]);a=e2['s']
                if a<=0:continue
                if k=='smoke':b=s.disc(x,y,max(.006*m,1.1));s.S=np.maximum(s.S,b*.75*min(1.5,a));v-=b*m*.30*dt*30;u+=b*m*.10*np.sin(t*3.1+x)*dt*20
                elif k=='gill':
                    b=s.disc(x+d[0]*.02*m,y+d[1]*.02*m,.020*m);s.S+=b*a*dt*5*(.35+1.3*samp(N2,xx*1.5+t*200*d[0],yy*1.5+t*90));q=e2.get('v',1);bb=np.minimum(1,b*1.5)*min(1,dt*14);u+=(d[0]*q*.75*m-u)*bb;v+=(d[1]*q*.75*m-.12*m-v)*bb
                elif k=='haze':b=s.disc(x,y,.16*m)*samp(N1,xx+t*40,yy-t*30);s.S+=b*a*dt*1.6;u+=(d[0]*.35*m-u)*b*dt*4;v+=(-.12*m-v)*b*dt*4
                elif k=='burp':
                    for j in range(5):q=j*.022;b=s.disc(x+d[0]*q*m,y+d[1]*q*m,(.016+.35*q)*m);s.T=np.maximum(s.T,b);w_=np.minimum(1,b*2);u+=(d[0]*3.4*m-u)*w_*.7;v+=(d[1]*3.4*m-v)*w_*.7
                elif k=='boom':
                    r=np.hypot(xx-x,yy-y)+1e-3;b=np.exp(-(r/(.27*m))**4)*(.45+.9*samp(N2,xx+t*300,yy+t*500));s.T=np.maximum(s.T,np.minimum(1,b));u+=(xx-x)/r*b*m*34*dt;v+=((yy-y)/r-.6)*b*m*34*dt
                elif k=='pfire':
                    b=np.exp(-((xx-x)/(e2['w']*m))**2-((yy-y)/(.018*m))**2)*ss(.35,.6,samp(N2,xx*1.4+t*90,yy+t*300));s.T=np.maximum(s.T,b*a);v-=b*m*18*dt
                elif k=='ext':
                    for j in range(4):q=j*.035;b=s.disc(x+d[0]*q*m,y+d[1]*q*m,(.014+.32*q)*m);s.S+=b*dt*48*(.7+.6*samp(N1,xx+t*500,yy+t*90));w_=np.minimum(1,b*2)*.8;u+=(d[0]*7*m-u)*w_;v+=(d[1]*7*m-v)*w_
            # turbulence: curl noise carried upwards, stronger where it is hot
            h=samp(N3,xx*1.1+t*25,yy*1.1+t*120);hx_=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3);hy_=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3);am=(1.1*s.T+(.55 if any(q['k']=='ext' for q in A['fx']) else .26)*np.minimum(1,s.S))*mm*dt*150;u+=hy_*am;v-=hx_*am
            v-=(8.5*s.T+.55*np.minimum(1.2,s.S))*mm*dt
            wz=cv2.Sobel(v,cv2.CV_32F,1,0,ksize=3)/8-cv2.Sobel(u,cv2.CV_32F,0,1,ksize=3)/8;aw=np.abs(wz);gx=cv2.Sobel(aw,cv2.CV_32F,1,0,ksize=3);gy=cv2.Sobel(aw,cv2.CV_32F,0,1,ksize=3);l=np.hypot(gx,gy)+1e-3;ep=(5.0 if fire else 1.6)*dt;u+=ep*gy/l*wz*3;v-=ep*gx/l*wz*3
            dg=1-dt*(2.6 if fire else .9);u*=dg*(1-dt*(3.0 if fire and not ext_ else .2));v*=dg;lm=(7.5 if ext_ else 4.5)*mm;np.clip(u,-lm,lm,out=u);np.clip(v,-lm,lm,out=v)
            div=np.zeros_like(u);div[:,1:-1]+=(u[:,2:]-u[:,:-2])/2;div[1:-1]+=(v[2:]-v[:-2])/2;div-=2.6*s.T*(1 if fire else .8)
            div-=div.mean();p=idctn(dctn(div,type=2,norm='ortho')/K2,type=2,norm='ortho').astype(np.float32);u[:,1:-1]-=(p[:,2:]-p[:,:-2])/2;v[1:-1]-=(p[2:]-p[:-2])/2
            mx,my=xx-u*dt,yy-v*dt;R=lambda a,i=cv2.INTER_LINEAR:cv2.remap(a,mx,my,i,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
            s.u,s.v=R(u),R(v);s.T=np.clip(R(s.T,cv2.INTER_CUBIC),0,1);s.S=np.maximum(0,R(s.S,cv2.INTER_CUBIC))
            s.T=np.maximum(0,s.T-dt*((1.0+1.2*s.T)*(.25+2.6*ss(.30,.72,.55*samp(N1,xx*260/mm,yy*95/mm+s.t*330)+.45*samp(N2,xx*330/mm+90,yy*130/mm+s.t*430)))+ (3.5*np.minimum(1,s.S*.6) if any(q['k']=='ext' for q in A['fx']) else 0)));s.S*=1-dt*.55;s.S=cv2.GaussianBlur(s.S,(0,0),.42)
        # sparks
        if fire or any(e['k'] in('spark','boom') for e in A['fx']):
            for e in A['fx']:
                n,sp=(0,0)
                if e['k']=='fire':n,sp=rng.poisson(.9*e['s']),.2
                elif e['k']=='embers':n,sp=rng.poisson(1.6),.2
                elif e['k']=='boom':n,sp=26,2.2
                elif e['k']=='spark':n,sp=9,.6
                m=e['m']*GW
                for _ in range(n):
                    r=.16 if e['k'] in('fire','embers') else .02;a=rng.uniform(0,6.28);s.P.append([e['p'][0]*GW+rng.normal()*r*m,e['p'][1]*GW+rng.normal()*r*m,math_c(a)*sp*m,math_s(a)*sp*m-.5*m*(e['k']!='spark'),0,rng.uniform(.12,.28) if e['k']=='spark' else rng.uniform(.5,1.6),m,rng.uniform(.4,1)])
        Q=[]
        for q in s.P:
            q[4]+=1/24
            if q[4]>q[5] or not(0<q[0]<GW-1 and 1<q[1]<GH-1):continue
            i,j=int(q[1]),int(q[0]);q[2]+=(s.u[i,j]*.5-q[2])*.18+rng.normal()*.12*q[6];q[3]+=(s.v[i,j]*.45-.45*q[6]-q[3])*.18+rng.normal()*.08*q[6];q[0]+=q[2]/24;q[1]+=q[3]/24;Q.append(q)
        s.P=Q
import math;math_c,math_s=math.cos,math.sin
RT=np.array([0,.10,.24,.42,.62,.82,1.]);RC=np.array([(0,0,0),(.02,.002,0),(.24,.032,.001),(1.15,.27,.008),(2.7,.95,.025),(4.1,2.05,.08),(5.2,3.5,.42)],np.float32)
lut=np.stack([np.interp(np.linspace(0,1,1024),RT,RC[:,c]) for c in range(3)],1).astype(np.float32)
def comp(img,z,ix,A,s):
    H,W=img.shape[:2];up=lambda a:cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC);T=np.clip(up(s.T),0,1);S=np.maximum(0,up(s.S));fire=[e for e in A['fx'] if e['k']=='fire'];any_=T.max()>.05
    fz=A['fz'][2];occ=cv2.GaussianBlur((((z<fz-.42)&(np.abs(ix-1)>.5))|(ix>1.5)).astype(np.float32),(0,0),W/900)
    out=img.copy()
    if any_:    # hot air bends the view a little
        h=cv2.GaussianBlur(T,(0,0),W/70);Y,X=np.mgrid[0:H,0:W].astype(np.float32);n=samp(N1,X*512/W*2,Y*512/W*2+s.t*420)-.5;n2=samp(N2,X*512/W*2+90,Y*512/W*2+s.t*380)-.5;k=np.minimum(1,h*3)*(1-cv2.GaussianBlur((np.abs(ix-1)<.5).astype(np.float32),(0,0),3)*.9)*W/150;out=cv2.remap(out,X+n*k,Y+n2*k,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    a=1-np.exp(-1.15*S);amb=cv2.resize(cv2.GaussianBlur(cv2.resize(img,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),W/8/14),(W,H));amb=np.minimum(amb,1.2);wh=any(e['k']=='ext' for e in A['fx']) or getattr(s,'white',0)
    if wh:s.white=1
    sc=(amb*.45+.75*amb.mean((0,1),keepdims=True)+(.30 if wh else .10))*np.array([.97,.985,1.0],np.float32);a=(a*(.97 if wh else .80))[...,None];out=out*(1-a)+sc*a
    if any_ or s.P:
        g=1.0
        if fire:
            m=fire[0]['m']*W;q=max(1,int(.009*m));body=cv2.erode((np.abs(ix-1)<.5).astype(np.uint8),np.ones((2*q+1,2*q+1),np.uint8)).astype(np.float32);Yy=(np.arange(H,dtype=np.float32)[:,None]/W-fire[0]['p'][1])*W/m;g=1-cv2.GaussianBlur(body,(0,0),q*1.3)*(.93-.03*ss(.2,.4,Yy))
        Tb=cv2.GaussianBlur(T,(0,0),W/1400)
        if fire:
            Y,X=np.mgrid[0:H,0:W].astype(np.float32);k=GW/W*300/(fire[0]['m']*GW);nn=.5*samp(N1,X*k*1.5,Y*k*.55+s.t*380)+.5*samp(N2,X*k*1.9+40,Y*k*.8+s.t*520);Tb=np.clip(Tb*(.52+.80*ss(.28,.72,nn))*g,0,1)
        F=lut[(Tb*1023).astype(np.int32)]
        if fire:F=F*(1-occ)[...,None]
        for q in s.P:
            x,y=q[0]*W/GW,q[1]*W/GW;b=(1-q[4]/q[5])*q[7];l=max(1,int(round(.0035*q[6]*W/GW)));cv2.line(F,(int(x*8),int(y*8)),(int((x-q[2]*W/GW/60)*8),int((y-q[3]*W/GW/60)*8)),(9*b,2.2*b,.15*b),l,cv2.LINE_AA,3)
        lo=cv2.resize(np.minimum(F,12),(W//4,H//4),interpolation=cv2.INTER_AREA);gl=.10*cv2.GaussianBlur(lo,(0,0),W/4/90)+.045*cv2.GaussianBlur(lo,(0,0),W/4/22);out=out*(1-.45*np.minimum(1,F[...,:1]/5))+F+cv2.resize(gl,(W,H),interpolation=cv2.INTER_LINEAR)*(1-.65*(1-g))[...,None] if fire else out*(1-.45*np.minimum(1,F[...,:1]/5))+F+cv2.resize(gl,(W,H))
    for e in A['fx']:
        if e['k']=='glow':
            m=e['m']*W;x,y=e['p'][0]*W,e['p'][1]*W;q=int(.05*m);x0,x1,y0,y1=max(0,int(x)-q),min(W,int(x)+q),max(0,int(y)-q),min(H,int(y)+q)
            if x1>x0 and y1>y0:Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32);out[y0:y1,x0:x1]+=(np.exp(-((X-x)**2+(Y-y)**2)/(.013*m)**2)*.22*e['s'])[...,None]*np.array([1,.30,.03],np.float32)
        if e['k']=='jet':      # gas flame on a burner: blue, with a faint warm tip
            m=e['m']*W;x,y=e['p'][0]*W,e['p'][1]*W;hh=.040*m*e['s'];x0,x1=max(0,int(x-.03*m)),min(W,int(x+.03*m));y0,y1=max(0,int(y-hh*1.15)),min(H,int(y+.01*m))
            if x1>x0 and y1>y0:
                Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32);h=(y-Y)/hh;xo=(X-x-.0012*m*np.clip(h,0,1)**2*math.sin(s.t*23+x))/(.0062*m);wd=np.clip(np.sqrt(np.clip(h*6,0,1))*(1-np.clip(h,0,1))**.6,1e-3,1);r=np.abs(xo)/wd;a=np.clip(1.15-r,0,1)*(h>0)*(h<1);rim=np.exp(-((r-.8)/.28)**2)*(h>0)*(h<1);core=np.exp(-(xo/.45)**2-((h-.18)/.16)**2);tip=np.clip(1-r,0,1)*ss(.55,.95,h)*(h<1)
                q=(.35*a+.9*rim)[...,None]*np.array([.10,.38,1.9],np.float32)+core[...,None]*np.array([.35,1.0,2.4],np.float32)+tip[...,None]*np.array([1.2,.42,.10],np.float32);out[y0:y1,x0:x1]+=cv2.GaussianBlur(q.astype(np.float32),(0,0),W/1100)
        if e['k']=='lflame':
            m=e['m']*W;x,y=e['p'][0]*W,e['p'][1]*W;Y,X=np.mgrid[0:H,0:W].astype(np.float32);h=(y-Y)/(.030*m*(1+.08*math.sin(s.t*31)));xo=(X-x-.0022*m*np.clip(h,0,1)**2*math.sin(s.t*19))/(.0052*m);wd=np.sqrt(np.clip(h,0,1))*(1-np.clip(h,0,1))**.75*2.1;q=np.clip(1-np.abs(xo)/np.maximum(wd,1e-3),0,1)*(h>0)*(h<1);q=cv2.GaussianBlur(q.astype(np.float32),(0,0),W/900);out+=q[...,None]*(np.array([5,2.6,.5],np.float32)*ss(.12,.5,h)[...,None]+np.array([.15,.5,2.4],np.float32)*(1-ss(.1,.45,h))[...,None]);gg=np.exp(-(((X-x)**2+(Y-y+.015*m)**2)/(.035*m)**2));out+=gg[...,None]*np.array([.5,.2,.04],np.float32)
    return out
def grid(ix):return cv2.resize((np.abs(ix-1)<.5).astype(np.float32),(GW,GH),interpolation=cv2.INTER_AREA)
def run(A,ims,outs,pre):
    s=Sim()
    for i,(a,p) in enumerate(zip(A,ims)):
        img,z,ix=load(p);m=grid(ix)
        if i==0:
            a0=dict(a,fx=[e for e in a['fx'] if e['k'] not in('boom','burp','ext','spark')])
            for _ in range(pre):s.step(a0,m,None)
        s.step(a,m,None)
        if outs[i]:cv2.imwrite(outs[i],tone(comp(img,z,ix,a,s))[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,96])
if __name__=='__main__':
    if sys.argv[1]=='still':
        for n in sys.argv[2:]:
            p=f'{W_}t/{n}.exr'
            if not os.path.exists(p):print('missing',n);continue
            a=json.load(open(p[:-4]+'.json'));k=14;run([a]*k,[p]*k,[None]*(k-1)+[p[:-4]+'.jpg'],14)
    else:
        ED={n:(a,k) for n,a,k in json.load(open(W_+'edit.json'))}
        for n in sys.argv[1:]:
            a,k=ED[n];fs=range(a,a+k);A=[json.load(open(f'{W_}ex/{f:05d}.json')) for f in fs];run(A,[f'{W_}ex/{f:05d}.exr' for f in fs],[f'{W_}fr/{f:05d}.jpg' for f in fs],40 if n!='cool' else 60);print('FX',n,flush=True)
