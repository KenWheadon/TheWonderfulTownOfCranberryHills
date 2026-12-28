"""effects and room tone for the group 2 scenes: gsfx.py s1|s2|b1 -> <scene>_sfx.wav, 48 kHz stereo, no speech, no music"""
import json,sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;rng=np.random.default_rng(3);SC=sys.argv[1];P=f'~/w/{SC}/'
ED={n:(a/24,k/24) for n,a,k in json.load(open(P+'edit.json'))} if SC!='b1' else {'ad':(0,25.)}
TOT=max(a+k for a,k in ED.values());N=int(round(TOT*SR));M=N+SR*4;B={k:np.zeros((M,2)) for k in('fx','amb')}
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def put(t,x,g=1,pan=0,b='fx'):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,M-i)];B[b][i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.2;B[b][i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.2
noise=lambda s:rng.standard_normal(int(s*SR));tt=lambda s:np.arange(int(s*SR))/SR
env=lambda n,a,d:np.minimum(np.arange(n)/SR/a,1)*np.exp(-np.arange(n)/SR/d)
T=lambda n,o=0:ED[n][0]+o
end=lambda n:sum(ED[n])
def ring(fs,ds,gs,s):e=tt(s);return sum(g*np.sin(2*np.pi*f*e)*np.exp(-e/d) for f,d,g in zip(fs,ds,gs))
def thud(f=80,d=.09,s=.4):e=tt(s);return np.sin(2*np.pi*(f*e+f*.04*(1-np.exp(-e/.02))))*np.exp(-e/d)
def tick(t,g=.2,f=2600,pan=0):e=tt(.05);put(t,(np.sin(2*np.pi*f*e)*.6+np.sin(2*np.pi*f*1.52*e)*.4)*np.exp(-e/.007)+bp(noise(.05),2000,8000)*np.exp(-e/.002)*.3,g,pan)
def swish(t,d,lo,hi,g,pan=0):x=noise(d);put(t,bp(x,lo,hi)*np.hanning(len(x)),g,pan)
def puff(t,d=.8,g=.1,pan=0):e=tt(d);put(t,bp(noise(d),500,3800)*np.minimum(1,e/.06)*np.exp(-e/(d*.35)),g,pan)
def whoosh(t,d,g,lo=60,hi=900,pan=0):e=tt(d);put(t,bp(noise(d),lo,hi)*np.minimum(1,e/.03)*np.exp(-e/(d*.3)),g,pan)
def crisp(t,d,g,rate=60,pan=0):
    for _ in range(int(d*rate)):n=int(.012*SR);put(t+rng.uniform(0,d),bp(noise(.012),1800,9000)*env(n,.0004,.002),g*rng.exponential(1),np.clip(pan+rng.uniform(-.3,.3),-1,1))
def fire(a,b,g,pan=0):
    d=b-a;e=tt(d);n=len(e);s=lp(rng.standard_normal(n),5);s=1+.45*s/np.abs(s).max();put(a,(lp(noise(d)[:n],220)*5.5+bp(noise(d)[:n],250,1100)*.55)*s*np.minimum(1,np.minimum(e/.04,(d-e)/.04)),g,pan);crisp(a,d-.02,g*.55,26,pan)
def step(t,g=.3,pan=0,f=75):put(t,thud(f,.05,.2)+.5*bp(noise(.2),300,1800)*env(int(.2*SR),.002,.02),g,pan)
def claw(t,g=.12,pan=0):tick(t,g,rng.uniform(1300,2100),pan);put(t,thud(rng.uniform(140,200),.02,.1),g*.8,pan)
def clang(t,g,f=310,d=.5,pan=0):put(t,ring([f,f*2.32,f*3.87,f*5.1,f*7.3],[d,d*.6,d*.4,d*.2,d*.1],[.5,.45,.35,.3,.2],2.2)+bp(noise(2.2),1500,8000)*env(int(2.2*SR),.0005,.012)*.6,g,pan)
def bubble(t,g=.2,f=None,pan=0):f=f or rng.uniform(280,760);n=int(.09*SR);e=np.arange(n)/SR;put(t,np.sin(2*np.pi*(f*e+f*3.2*e*e))*np.hanning(n)**.6*np.exp(-e/.04),g,pan)
def creak(t,d,g,f=420,pan=0):
    e=tt(d);x=np.zeros(len(e));q=0
    while q<d-.03:
        n=int(.02*SR);i=int(q*SR);k=f*(1+.5*q/d+rng.uniform(-.08,.08));y=np.arange(n)/SR;x[i:i+n]+=(np.sin(2*np.pi*k*y)+.6*np.sin(2*np.pi*k*2.7*y))[:len(x)-i]*np.exp(-y/.004)*rng.uniform(.4,1);q+=rng.uniform(.012,.034)
    put(t,x*np.hanning(len(x))**.5,g,pan);crisp(t,d,g*.7,90,pan)
def sizzle(a,b,g,pan=0):d=b-a;e=tt(d);put(a,bp(noise(d)[:len(e)],2500,11000)*np.minimum(1,np.minimum(e/.05,(d-e)/.05))*(1+.25*lp(rng.standard_normal(len(e)),9)*20),g,pan);crisp(a,d-.02,g*.9,70,pan);[bubble(rng.uniform(a,b),g*rng.uniform(.3,1.1),rng.uniform(180,520),rng.uniform(-.3,.3)) for _ in range(int(d*12))]
def tone_(a,b,lo,g,hum=0,f=120):d=b-a;e=tt(d);n=len(e);w=np.minimum(1,np.minimum(e/.03,(d-e)/.03));x=lp(rng.standard_normal(n),lo)*g+hum*(np.sin(2*np.pi*f*e)+.4*np.sin(2*np.pi*2*f*e)+.2*np.sin(2*np.pi*5*f*e));y=lp(rng.standard_normal(n),lo)*g+hum*np.sin(2*np.pi*f*e+.4);i=int(a*SR);B['amb'][i:i+n,0]+=x*w;B['amb'][i:i+n,1]+=y*w
def keys(a,b,g=.02,pan=.5):
    t=a
    while t<b:
        tick(t,rng.uniform(.6,1.2)*g,rng.uniform(1200,1900),pan);t+=rng.uniform(.07,.2) if rng.random()<.92 else rng.uniform(.4,1.)
if SC=='s1':
    tone_(0,TOT,420,.011,.003);K=T('two',1.9);keys(.1,K);keys(T('clock'),T('b4',2.8));whoosh(0,.4,.02)
    for i in range(7):step(.95+3.3*(i+.3)/7,.16+.02*i,.6-.09*i)
    for n in ED:
        if n=='ext':continue
        g={'est':.05,'clock':.04,'b1':.05,'b2':.045,'b3':.045,'two':.08,'b4':.09,'d':.05,'f3':.17,'push':.18}.get(n,.12);fire(T(n),end(n),g)
    puff(T('f1',3.0),1.0,.16);tick(T('clock',1.1),.16,1700);tick(T('clock',.1),.10,1700);tick(T('clock',1.1)+.02,.08,900)
    creak(T('f2',.45),.35,.05,300);x=T('ext');fire(x,x+1.5,.10,-.2);fire(x+1.5,x+3.5,.04,-.2);fire(x+3.5,end('ext'),.16,-.2)
    for o in(.15,.55):step(x+o,.2,.4)
    tick(x+1.05,.25,2900,.3);tick(x+1.30,.4,900,.3);e=tt(2.0);put(x+1.35,bp(noise(2.0),700,9000)*np.minimum(1,e/.03)*np.minimum(1,(2.0-e)/.12)*(1+.12*np.sin(2*np.pi*23*e)),.34,.15);tick(x+3.35,.3,800,.3);whoosh(x+3.6,1.0,.75,60,900,-.2);crisp(x+3.7,.8,.15,90,-.2)
    for k in range(3):tick(T('d',.3+.37*k),.03,700,.1);puff(T('d',.25+.5*k),.3,.02)
    whoosh(T('push',.6),1.9,.5,50,700)
elif SC=='s2':
    tone_(0,TOT,300,.010,.0045,100);b=T('burn');whoosh(b,.7,.5,60,1100);e=tt(ED['burn'][1]);put(b,(bp(noise(ED['burn'][1])[:len(e)],180,900)*.5+bp(noise(ED['burn'][1])[:len(e)],2500,7000)*.12)*np.minimum(1,(e[-1]-e)/.02),.22)
    r=T('rise');sizzle(r,r+2.6,.13);sizzle(r+2.5,end('rise'),.06);[clang(r+o,.02,rng.uniform(700,1200),.08) for o in(.4,1.2,2.1,3.0)];creak(r+.3,3.2,.035,900);clang(r+3.75,.10,820,.16)
    for i in range(16):tick(r+3.8+i*.18+rng.uniform(0,.08),.03,rng.uniform(1500,3000),rng.uniform(-.4,.4));bubble(r+3.85+i*.18,.05)
    for n in list(ED)[2:]:sizzle(T(n),end(n),.030 if n in('port','e1') else .016)
    crisp(T('port',4.5),.5,.10,60);crisp(T('port',6.0),.7,.12,50);creak(T('port',4.5),.4,.05,520)
    x=T('enter')
    for i in range(15):claw(x+.05+i*.195,.10+.004*i,.8-.05*i)
    for i in range(22):claw(x+.6+i*.135,.045,.9-.02*i)
    for i in range(5):tick(x+.4+i*.5,.05,2300,.5)
    clang(x+3.72,.42,290,.45,.1);put(x+3.72,thud(95,.09,.4),.35,.1);tick(x+4.25,.12,1900,.1);tick(x+4.3,.08,2500,.1)
    crisp(T('e1',1.0),.3,.06,50);x=T('w3',3.75);creak(x,.55,.07,700,.1);clang(x+.02,.10,520,.5,.1);swish(x,.6,2000,9000,.02);x=T('w3',4.0);e=tt(1.6)
    put(x,sum(np.sin(2*np.pi*f*e)*np.exp(-e/.7)*np.minimum(1,e/.15) for f in(1318,1975,2637))*.3,.05)
    x=T('lid');[bubble(x+o,.16,rng.uniform(140,300)) for o in(.9,1.15,1.3,1.5,1.62,1.85,2.05)];swish(x+1.1,1.0,200,900,.10);bubble(x+4.95,.08,200)
    x=T('e2');creak(x+.4,1.7,.14,360,-.2);crisp(x+.8,1.4,.10,45,-.1);[tick(x+1.1+o,.06,2600,.1) for o in(.0,.25,.6,.9)];bubble(x+3.0,.05,210)
    crisp(T('e3',1.75),.35,.07,50);x=T('kid');[claw(x+.2+i*.17,.05,.3) for i in range(5)];swish(x+1.1,.7,900,4000,.03,.1);swish(x+2.2,.35,1500,7000,.06);put(x+2.27,bp(noise(.05),700,3000)*env(int(.05*SR),.001,.008),.25)
    x=T('lint');swish(x+2.65,.35,1200,6000,.06,.2);put(x+3.0,thud(190,.03,.15),.10,.2)
    x=T('take');creak(x+.3,.7,.06,400,-.2);tick(x+.95,.15,1800);clang(x+1.4,.12,340,.3);creak(x+1.45,.6,.05,650);bubble(x+1.8,.10,200);bubble(x+2.05,.08,260);clang(x+1.55,.05,1500,.12,-.4)
    for o in(2.42,2.66):tick(x+o,.32,2700,-.3);clang(x+o,.10,1650,.10,-.3)
    x=T('clang',.70);swish(x-.42,.42,500,3000,.08);clang(x,1.0,255,.75);put(x,thud(70,.12,.5),.6)
    for i,o in enumerate((.13,.22,.285,.33)):clang(x+o,.30*.55**i,262+6*i,.3)
else:
    def zip_(t,g=.10):swish(t,.32,900,7000,g)
    tone_(0,19.5,500,.004);tone_(19.5,25,260,.010,.0055,100)
    for t in(.30,.85,3.0+.45,6.4+.25,9.8+.2,15.05,18.1):whoosh(t-.10,.25,.25,300,4000);put(t+.04,thud(85,.10,.4),.55)
    for t in(1.6,7.4,10.7,18.6):put(t,ring([1568,2349,3136],[.30,.2,.12],[.5,.35,.25],.9),.16,.2)
    for c in(3.0,6.4,9.8,12.6,15.0):zip_(c-.16,.13)
    put(13.75,ring([2093,4210,5630],[.8,.4,.2],[.5,.25,.15],2.),.22,-.2);tick(13.75,.15,3000,-.2)
    for i in range(7):t=16.35+.27*i;e=tt(.12);put(t,np.sin(2*np.pi*(420+40*i)*e*(1+1.2*e))*np.exp(-e/.035),.20,(-.2,.2,.4,-.5,0,-.6,.6)[i])
    x=noise(.10);put(19.47,bp(x,200,5000)*env(len(x),.001,.02),.5)      # the tape stops
    for t in(19.5,19.58,20.35,20.42,20.50,22.9,22.98,23.9,23.95):tick(t,.13,3300,.0);e=tt(.09);put(t,np.sign(np.sin(2*np.pi*100*e))*np.exp(-e/.03),.03)
    e=tt(3.0);put(20.9+1.6,bp(np.sign(np.sin(2*np.pi*np.cumsum(172+9*np.sin(2*np.pi*.7*e))/SR)),150,2500)*np.sin(np.pi*e/3.)**2,.018,.5);e=tt(.5);creak(24.0,.7,.03,500,-.5)
ir=np.stack([noise(.45)*np.exp(-tt(.45)/.10) for _ in range(2)],1);ir=np.stack([bp(ir[:,c],250,5000) for c in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));x=B['fx']
m=x+(.22 if SC=='s2' else .15)*np.stack([fftconvolve(x[:,c],ir[:,c])[:M] for c in(0,1)],1)+B['amb'];m=m[:N];f=int(.01*SR);m[-f:]*=np.linspace(1,0,f)[:,None];m[:f]*=np.linspace(0,1,f)[:,None]
L=.46;m=np.where(np.abs(m)<.3,m,np.sign(m)*(.3+(L-.3)*np.tanh((np.abs(m)-.3)/(L-.3))));sf.write(P+f'{SC}_sfx.wav',m,SR,subtype='PCM_24')
print(SC,len(m)/SR,'peak dB',round(20*np.log10(np.abs(m).max()),1),[(k,round(20*np.log10(np.sqrt((m[int(a*SR):int((a+d)*SR)]**2).mean())+1e-9))) for k,(a,d) in ED.items()])
