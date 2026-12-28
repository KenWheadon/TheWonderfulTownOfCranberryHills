"""sfx.py scene : effects and room tone for one scene -> scene/scene_sfx.wav, plus scene/scene.json with the line starts"""
import sys,json,math,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
S=sys.argv[1];SR=48000;ED=json.load(open(f'~/w/{S}/edit.json'));A={n:a/24 for n,a,k in ED};E={n:(a+k)/24 for n,a,k in ED};N=int(round((ED[-1][1]+ED[-1][2])/24*SR));r=np.random.default_rng(5);B=np.zeros((N,2))
LINES=dict(s7a=[('s7_01','ask',.5),('s7_02','ask',2.35),('s7_03','paper',4.45),('s7_04','box1',.9)],
 s9=[('s9_01','paws',2.95),('s9_02','mine',2.65),('s9_03','bite',2.35),('s9_04','bite',4.35),('s9_05','notice',1.6),('s9_06','vision',.35)],
 s11=[('s11_01','eatme',2.9),('s11_02','eye',1.5),('s11_03','eye',8.9),('s11_04','close',2.65),('s11_05','walk',3.55),('s11_06','cherry',2.45),('s11_07','tear',2.25)])[S]
json.dump({'lines':[[k,round(A[n]+o,3)] for k,n,o in LINES]},open(f'~/w/{S}/{S}.json','w'))
T=lambda n,t=0:A[n]+t
nz=lambda d:r.standard_normal(max(1,int(d*SR)));tt=lambda d:np.arange(max(1,int(d*SR)))/SR
def bp(x,a,b,o=2):return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2):return sosfilt(butter(o,a,'low',fs=SR,output='sos'),x)
def nrm(x):return x/(abs(x).max()+1e-9)
def put(t,x,g=.3,pan=0,verb=0):
    if verb:
        n=int(.9*SR);ir=r.standard_normal(n)*np.exp(-np.arange(n)/SR*7);x=np.r_[x,np.zeros(n)]+verb*nrm(lp(fftconvolve(np.r_[x,np.zeros(n)],ir)[:len(x)+n],3800))*abs(x).max()
    i=int(t*SR);x=x[max(0,-i):];i=max(i,0);x=x[:max(0,N-i)]
    if len(x):B[i:i+len(x),0]+=x*g*math.cos((pan+1)*math.pi/4)*1.2;B[i:i+len(x),1]+=x*g*math.sin((pan+1)*math.pi/4)*1.2
def env(d,a,dc):e=tt(d);return np.minimum(1,e/a)*np.exp(-e/dc)
def thud(f=70,dc=.12,d=.6):e=tt(d);return nrm(np.sin(2*np.pi*(f*e+f*.5*.03*(1-np.exp(-e/.03))))*np.exp(-e/dc)+.25*lp(nz(d),500)*np.exp(-e/.03))
def ring(fs,dc,d=1.2,att=.001):e=tt(d);return nrm(sum(np.sin(2*np.pi*f*e+i)*np.exp(-e/(dc/(1+.35*i)))/(1+.4*i) for i,f in enumerate(fs))*np.minimum(1,e/att))
def clunk(t,g=.35,pan=0):put(t,.8*thud(82,.09)+.35*np.pad(ring([260,415,690],.06,.4),(0,int(.6*SR)-int(.4*SR))),g,pan,.35)
def slide(t,d,g,a=300,b=2500,pan=0):put(t,nrm(bp(nz(d),a,b)*(.6+.4*lp(nz(d),12)/.02).clip(0,2)*np.minimum(1,np.minimum(tt(d)/.05,(d-tt(d))/.08).clip(0))),g,pan,.2)
def step(t,g=.12,pan=0,f=95):put(t,thud(f,.03,.2)+.3*nrm(bp(nz(.2),800,3500)*env(.2,.001,.02)),g,pan,.3)
def squish(t,d=.22,g=.2,pan=0,f=420):e=tt(d);put(t,nrm(np.sin(2*np.pi*np.cumsum(f*(1+.8*np.sin(e/d*np.pi))+90*lp(nz(d),40)*8)/SR)*.4+bp(nz(d),300,1800))*np.sin(np.pi*e/d)**1.5,g,pan,.15)
def creak(t,d,g,f0=70,f1=110,res=(520,1150,2100),pan=0):
    e=tt(d);f=np.linspace(f0,f1,len(e))*(1+.25*lp(nz(d),6)*30);p=np.diff(np.floor(np.cumsum(f)/SR),prepend=0);x=sum(bp(p,q*.94,q*1.06)/(1+i*.5) for i,q in enumerate(res));put(t,nrm(x)*np.minimum(1,np.minimum(e/.08,(d-e)/.1).clip(0)),g,pan,.3)
def fire(a,b,g):
    d=b-a;x=nrm(lp(nz(d),380)*(1+.6*nrm(lp(nz(d),5))))*.5;c=np.zeros(len(x))
    for _ in range(int(d*16)):
        i=r.integers(0,max(1,len(x)-900));c[i:i+800]+=bp(nz(800/SR),1200,7000)*np.exp(-np.arange(800)/r.uniform(30,160))*r.uniform(.1,.5)
    x=(x+c)*np.minimum(1,np.minimum(tt(d)/.03,(d-tt(d))/.03).clip(0));put(a,x,g)
def pour(t,d,g):e=tt(d);x=bp(nz(d),350,1500)*(1+.6*np.sin(2*np.pi*np.cumsum(7+3*lp(nz(d),3)*40)/SR));x+=.6*sum(np.sin(2*np.pi*np.cumsum((300+260*e/d)*(1+.1*np.sin(e*50+i)))/SR)*(np.maximum(0,np.sin(e*(23+7*i)))**4) for i in range(2))*abs(x).max()*.4;put(t,nrm(x)*np.minimum(1,np.minimum(e/.15,(d-e)/.3).clip(0)),g,.35,.2)
def rasp(t,d,g,pan=0):e=tt(d);x=bp(nz(d),1800,7000)*(np.maximum(0,np.sin(2*np.pi*(19+6*e/d)*e))**3+.1);put(t,nrm(x)*np.sin(np.pi*e/d)**.7,g,pan,.2)
def chew(t,d,g,per=.21):
    q=t
    while q<t+d:put(q,nrm(bp(nz(.12),500,4200)*env(.12,.01,.04)),g*r.uniform(.6,1),0);q+=per*r.uniform(.85,1.1)
def paper(t,d=.3,g=.12,pan=0):e=tt(d);put(t,nrm(bp(nz(d),2000,9000)*(lp(nz(d),35)*20).clip(0,3))*np.sin(np.pi*e/d),g,pan,.1)
# room tone: hum of the tubes in the basement, a big stone hall in the lobby
e=tt(N/SR);base=nrm(lp(r.standard_normal(N),220))
for c in(0,1):B[:,c]+=base*.022+nrm(bp(r.standard_normal(N),200,1400))*(.005 if S!='s11' else .009)+(.004*np.sin(2*np.pi*120*e)+.0018*np.sin(2*np.pi*240*e+c))*(S!='s11')
if S=='s7a':
    for n in A:fire(A[n],E[n],dict(est=.05,box1=.05,paper=.03,choir=.10,pen=.11,melt=.10).get(n,.075))
    for i in range(7):t=T('est',.15+i*.50);step(t,.13,-.4);step(t+.03,.11,.4,80)
    put(T('est',2.0),ring([780,1240,1910],.09,.5),.05,.5,.3)
    for q,p in((4.35,-.5),(4.95,.5),(5.6,0)):clunk(T('est',q),.42,p)
    h=lambda t:T('hatch',t);clunk(h(.5),.42,.5);clunk(h(1.0),.42,-.5)
    for p in(-.5,.5):slide(h(1.48),.25,.22,200,1800,p);clunk(h(1.72),.25,p);slide(h(4.98),.13,.2,200,1800,p);put(h(5.12),thud(60,.13)+.4*np.pad(ring([210,350],.1,.5),(0,int(.6*SR)-int(.5*SR))),.45,p,.4)
    slide(h(1.75),1.3,.25,180,1300,-.4);creak(h(1.8),1.2,.10,50,80,(310,760,1500),-.4);put(h(3.65),thud(48,.22,.9),.50,-.3,.5);put(h(3.66),ring([131,212,347,561,905],.7,2.2),.24,-.3,.5);slide(h(1.9),.6,.04,2500,8000,.5)
    for i in range(3):creak(h(5.3+i*.48),.2,.05/(1+i*.5),220,260,(1400,2600,3800))
    p=lambda t:T('paper',t);paper(p(.9),.5,.07);put(p(1.72),nrm(bp(nz(.09),1200,8000)*env(.09,.002,.03)),.26);paper(p(1.78),.25,.16);chew(p(1.95),1.1,.12)
    p=lambda t:T('swap',t);creak(p(2.8),1.4,.14,45,70,(290,680,1300));slide(p(2.8),1.4,.18,150,900);put(p(4.25),thud(55,.15),.3,.1,.4);paper(p(3.4),.4,.05,.5)
    p=lambda t:T('choir',t);put(p(.1),ring([1320,2210,3300],.12,.6),.07,-.4,.3);paper(p(.4),.4,.05,-.3);put(p(1.15),ring([610,980,1520],.2,.8),.12,.2,.4);slide(p(2.3),2.3,.07,3000,9000);step(p(4.7),.15,.3);pour(p(6.25),2.6,.24);put(p(8.95),ring([480,760],.15,.6),.08,.3,.3)
    p=lambda t:T('box1',t);paper(p(.3),.4,.05)
    slide(T('melt',.1),2.4,.05,3000,9000);squish(T('melt',1.65),.12,.10,0,300);put(T('melt',1.95),ring([900,1500],.03,.2),.05)
if S=='s9':
    p=lambda t:T('seam',t);creak(p(2.15),.5,.12,40,55,(260,610,1200));put(p(2.62),thud(70,.12)+0,.35,0,.5);put(p(2.63),ring([180,295,470,760],.5,1.6),.20,0,.5);creak(p(2.75),1.9,.22,38,75,(280,640,1250,2300),.3);put(p(4.6),ring([150,240,390],.6,1.8),.16,.5,.5);slide(p(2.6),2.4,.10,2500,9000)
    for q in(4.9,5.55,6.05,6.55,7.05,7.4):squish(p(q),.24,.17,0,230);put(p(q+.05),thud(58,.09,.4),.22,0,.3)
    squish(T('paws',.5),.35,.13,-.3,380);squish(T('paws',1.5),.35,.13,.3,430);squish(T('paws',3.1),.3,.08)
    squish(T('mine',.9),.3,.09,.3,350);squish(T('mine',4.7),.3,.09,-.2,360)
    p=lambda t:T('bite',t);squish(p(.45),.3,.12);put(p(1.09),nrm(bp(nz(.12),600,5000)*env(.12,.001,.03))+thud(140,.04,.12),.36);squish(p(1.12),.3,.22,0,520);chew(p(1.35),.85,.13)
    for i in range(6):squish(T('corner',.1+i*.42),.24,.14,.1*i,230);put(T('corner',.16+i*.42),thud(58,.09,.4),.17,.1*i,.3)
    put(T('corner',2.62),thud(66,.12),.26,.5,.4);squish(T('corner',2.65),.4,.18,.5,300)
    rasp(T('notice',.35),1.15,.17);rasp(T('notice',1.95),1.0,.045);rasp(T('vision',3.45),.7,.09)
    for i in range(9):q=T('chase',.35+i*.31);squish(q,.18,.17*(1-i*.07),-.3+.05*i,300);put(q+.03,thud(62,.07,.3),.24*(1-i*.07),-.3+.05*i,.3)
    for i in range(6):step(T('chase',2.75+i*.62),.17,.3-.08*i,80)
if S=='s11':
    p=lambda t:T('jaws',t);squish(p(.45),1.1,.20,.1,170);creak(p(1.45),.6,.10,90,130,(700,1500,2600));rasp(p(2.6),1.6,.08,.1)
    squish(T('eatme',.95),.3,.08);squish(T('eatme',2.25),.3,.08);rasp(T('eatme',.1),.9,.04)
    rasp(T('eye',.2),1.1,.05);creak(T('eye',7.65),.5,.06,160,190,(1500,2700,4000))
    p=lambda t:T('close',t);put(p(.46),nrm(bp(nz(.1),900,5000)*env(.1,.001,.02))+thud(170,.03,.1),.26,0,.4);squish(p(.65),.4,.20,0,200);put(p(1.47),thud(95,.07,.4)+.5*np.pad(nrm(bp(nz(.1),900,4000)*env(.1,.001,.02)),(0,int(.4*SR)-int(.1*SR))),.40,0,.5)
    for i in range(19):t=T('walk',.05+i*.128);put(t,ring([1900+r.uniform(-300,300),3100],.012,.08),.07,-.5+.02*i,.4)
    slide(T('walk',2.7),.5,.06,1500,7000,-.1);rasp(T('lint',1.35),.0,.0) if 0 else None;put(T('lint',1.5),ring([1500,2400],.02,.12),.06);chew(T('cherry',1.15),1.1,.13)
    p=lambda t:T('tear',t);creak(p(.85),1.2,.24,60,38,(480,1020,1900,3100));squish(p(2.0),.16,.08,0,700);squish(p(4.25),.7,.05,0,520)
f=int(.02*SR);B[:f]*=np.linspace(0,1,f)[:,None];B[-f:]*=np.linspace(1,0,f)[:,None];pk=abs(B).max();B=np.where(abs(B)>.34,np.sign(B)*(.34+.13*np.tanh((abs(B)-.34)/.13)),B);sf.write(f'~/w/{S}/{S}_sfx.wav',B,SR,subtype='PCM_16')
print(S,'len',N/SR,'raw peak',round(pk,2),'peak dB',round(20*math.log10(abs(B).max()),1),'nan',np.isnan(B).any(),'rms by shot',{n:round(float(20*np.log10(np.sqrt((B[int(A[n]*SR):int(E[n]*SR)]**2).mean()))),1) for n in A})
