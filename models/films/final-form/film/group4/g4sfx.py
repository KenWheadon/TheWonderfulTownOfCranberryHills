"""g4sfx.py [scene ...]: effects and room tone for group 4. No speech, no music. 48 kHz stereo, peaks under -6 dB."""
import sys,os,json,math,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def noise(s):return rng.standard_normal(int(s*SR))
env=lambda n,a,d:np.minimum(np.arange(n)/SR/a,1)*np.exp(-np.arange(n)/SR/d)
sm=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
def put(t,x,g=1,pan=0,wet=0):
    i=max(0,int(t*SR));x=x[:max(0,len(B)-i)]
    for b,k in((B,1-wet*.4),(WET,wet)):
        b[i:i+len(x),0]+=x*g*k*math.sqrt((1-pan)/2)*1.2;b[i:i+len(x),1]+=x*g*k*math.sqrt((1+pan)/2)*1.2
def ring(fs,ds,gs,s=1.5):t=np.arange(int(s*SR))/SR;return sum(g*np.sin(2*np.pi*f*t)*np.exp(-t/d) for f,d,g in zip(fs,ds,gs))
def thud(f=80,d=.09,s=.4):t=np.arange(int(s*SR))/SR;return np.sin(2*np.pi*(f*t+f*.04*(1-np.exp(-t/.02))))*np.exp(-t/d)
def tick(t0,g=.2,f=2600,pan=0,wet=.1):n=int(.05*SR);e=np.arange(n)/SR;put(t0,(np.sin(2*np.pi*f*e)*.6+np.sin(2*np.pi*f*1.52*e)*.4)*np.exp(-e/.007)+bp(noise(.05),2000,8000)*np.exp(-e/.002)*.3,g,pan,wet)
def swish(t0,d,lo,hi,g,pan=0,wet=.1):n=int(d*SR);put(t0,bp(noise(d)[:n],lo,hi)*np.hanning(n),g,pan,wet)
def step(t0,g=.16,pan=0,f=150,wet=.15):put(t0,thud(f,.02,.12)+bp(noise(.12),900,4200)*env(int(.12*SR),.001,.010)*.7,g,pan,wet)
def claws(t0,t1,rate,g,pan=0,p1=None,f=(1700,3000)):
    t=t0
    while t<t1:u=(t-t0)/(t1-t0);tick(t,g*rng.uniform(.4,1),rng.uniform(*f),pan if p1 is None else pan+(p1-pan)*u,.2);t+=rng.uniform(.6,1.4)/rate
def chew(t0,n=5,g=.14,pan=0,r=.24):
    for i in range(n):
        m=int(.13*SR);x=bp(noise(.13)[:m],250,1700)*np.hanning(m)*(1+.8*np.sign(np.sin(2*np.pi*45*np.arange(m)/SR)));put(t0+i*r+rng.uniform(-.02,.02),x,g*rng.uniform(.7,1),pan,.1)
        e=np.arange(int(.05*SR))/SR;put(t0+i*r+.09,np.sin(2*np.pi*(320*e+2600*e*e))*np.exp(-e/.012),g*.5,pan)
def squish(t0,d=.25,g=.2,pan=0,up=1):
    n=int(d*SR);e=np.arange(n)/SR;w=np.sin(2*np.pi*(180*e+up*420*e*e/d/2))*(.6+.4*np.sin(2*np.pi*38*e));put(t0,(w*.6+bp(noise(d)[:n],300,2200)*.35)*np.hanning(n),g,pan,.15)
def bird(t0,g=.05,pan=0,kind=0):
    f0=rng.uniform(2600,4200)
    for i in range(rng.integers(2,6)):
        d=rng.uniform(.05,.12);e=np.arange(int(d*SR))/SR;f=f0*(1+rng.uniform(-.1,.15));sl=rng.uniform(-6000,7000);put(t0+i*rng.uniform(.11,.17),np.sin(2*np.pi*(f*e+sl*e*e/2))*np.hanning(len(e)),g*rng.uniform(.6,1),pan,.5)
def air(g,lo=60,hi=900,wob=.25,r=.15):
    n=len(B);t=np.arange(n)/SR
    for c in(0,1):B[:,c]+=bp(rng.standard_normal(n),lo,hi)*g*(1+wob*np.sin(2*np.pi*r*t+c*1.3+rng.uniform(0,6)))
def birds(t0,t1,every,g=.045):
    t=t0+rng.uniform(.1,.6)
    while t<t1-.6:bird(t,g*rng.uniform(.5,1),rng.uniform(-.8,.8));t+=rng.uniform(.6,1.4)*every
def rustle(t0,d,g=.12,pan=0,k=26):
    for _ in range(int(k*d)):a=rng.uniform(0,d);m=int(.03*SR);put(t0+a,bp(noise(.03)[:m],2200,9500)*env(m,.001,rng.uniform(.003,.010)),g*rng.uniform(.2,1)*math.sin(math.pi*min(1,max(.05,a/d)))**.4,pan,.05)
def hum(g,f=50):t=np.arange(len(B))/SR;B[:]+=((np.sin(2*np.pi*f*2*t)+.5*np.sin(2*np.pi*f*4*t+1)+.25*np.sin(2*np.pi*f*6*t))*g)[:,None]
def verb(d,g,hi=5000,pre=.012):
    n=int(d*2.2*SR);k=int(pre*SR)
    for c in(0,1):h=lp(rng.standard_normal(n),hi)*np.exp(-np.arange(n)/SR/(d/3));h/=np.sqrt((h**2).sum());y=fftconvolve(WET[:,c],h)[:len(B)-k];B[k:k+len(y),c]+=y*g
def pail(t0,g=.1,pan=0,s=.7):put(t0,ring([412,933,1497,2230,3310],[.10,.08,.06,.05,.03],[.4,.35,.3,.2,.12],s),g,pan,.25)
# ------------------------------------------------------------------ scenes
def b2(S):
    air(.030,120,1400,.4,.12);air(.010,2500,8000,.7,.21);birds(0,25,.75,.05)
    n=len(B);t=np.arange(n)/SR;q=np.sin(2*np.pi*4300*t)*np.clip(np.sin(2*np.pi*17*t),0,1)**3*np.clip(np.sin(2*np.pi*.35*t),0,1)*.006;B[:,1]+=q;B[:,0]+=q*.4
    for i in range(4):          # four children running in grass: 2.5 m/s, a stride of .78 m a foot
        a=.05*i
        while a<6.4:put(a,bp(noise(.11),500,5200)*env(int(.11*SR),.008,.026)+.5*thud(95,.03,.11),.13*(1 if i in(1,2) else .55),(-.4,.15,.5,-.7)[i]);a+=.312+.01*(i-1.5)
    for i in range(4):rustle(.2+1.5*i,1.0,.05,(-.4,.15,.5,-.7)[i])
    s=S('chew')
    for i in range(4):rustle(s+.4+.25*i,.6,.10,-.6+.4*i);chew(s+1.0+.25*i,12,.10,-.6+.4*i,.26+.013*i)
    s=S('stop');chew(s,7,.12,0,.27);chew(s,20,.04,-.5,.28);chew(s,19,.04,.6,.3);rustle(s+2.6,.7,.16);rustle(s+4.9,.3,.05)
    s=S('back');rustle(s,.5,.14);rustle(s+1.4,.5,.07)
    s=S('end');swish(s,1.6,300,1800,.05);tick(s+4.4,.05,900)
    verb(.9,.10,4000)
def train(t0,t1,g):
    n=int((t1-t0)*SR);t=np.arange(n)/SR
    for c in(0,1):
        w=1+.22*np.sin(2*np.pi*.31*t+c)+.12*np.sin(2*np.pi*1.1*t);x=(lp(rng.standard_normal(n),95)*3.0+bp(rng.standard_normal(n),120,520)*.55+bp(rng.standard_normal(n),700,2400)*.10)*w;f=np.minimum(1,np.minimum(t/.02,(t1-t0-t)/.02).clip(0));B[int(t0*SR):int(t0*SR)+n,c]+=x*g*f
    a=t0+.35
    while a<t1-.5:       # rail joints, in pairs
        for d,h in((0,1),(.115,.8),(.52,.55),(.635,.42)):
            if a+d<t1-.05:put(a+d,thud(62,.055,.3)*1.0+bp(noise(.3),500,2600)*env(int(.3*SR),.001,.014)*.35,g*2.0*h,rng.uniform(-.2,.2),.4)
        a+=1.62
    a=t0+.2
    while a<t1-.1:tick(a,g*.30*rng.uniform(.3,1),rng.uniform(1400,2600),rng.uniform(-.8,.8),.3);a+=rng.uniform(.10,.5)
def s5(S):
    D=S('doors');train(0,D,.055);hum(.0035)
    q=int(D*SR);n=len(B)-q                                                     # the platform: a big quiet tiled hall
    for c in(0,1):B[q:,c]+=bp(rng.standard_normal(n),70,700)*.022
    s=S('lid');pail(s+1.0,.07);n=int(.8*SR);put(s+1.0,bp(noise(.8),900,3200)*np.hanning(n)*(1+np.sign(np.sin(2*np.pi*70*np.arange(n)/SR))),.035,0,.2);pail(s+1.8,.04)
    for i in range(2):n=int(.16*SR);u=np.arange(n)/n;put(s+2.47+.645*2*i*.5,(bp(noise(.16),900,5200))*u**.6*(1-u)**.35,.22,-.1,.1)
    for k,a in(('pud1',.2),('pud1',2.5),('eel2',2.0),('pud2',.1),('pud2',2.1),('two',.2),('two',2.4)):squish(S(k)+a,.35,.055,0,rng.choice([-1,1]))
    s=S('eel3')
    for a in(1.44,1.62):tick(s+a,.10,1500);squish(s+a,.08,.06)
    s=S('rattle')                                                             # nobody speaks; the train does
    for a in np.arange(.1,4.4,.21):tick(s+a+rng.uniform(-.04,.04),.05*rng.uniform(.3,1),rng.uniform(1700,3600),rng.uniform(-.8,.8),.3)
    pail(s+1.3,.03);pail(s+3.0,.035)
    s=S('red');chew(s-.05,2,.10,0,.5);squish(s+3.1,.3,.05)
    for f,d in((784,0),(622,.34)):put(D+.06+d,ring([f,f*2,f*3.01],[.45,.25,.12],[.7,.2,.08],1.4),.12,0,.8)
    n=int(.95*SR);put(D+1.72,(bp(noise(.95),180,1500)*np.hanning(n)**.5*.8),.10,0,.6);put(D+2.62,thud(70,.10,.5)+.7*bp(noise(.5),200,1800)*env(int(.5*SR),.001,.05),.42,0,.8);put(D+2.70,ring([190,410,730],[.10,.06,.04],[.5,.3,.2],.5),.10,0,.6)
    n=int(.8*SR);put(D+2.85,bp(noise(.8),1800,7000)*env(n,.02,.25),.035,0,.6)                       # brakes let go
    verb(1.3,.34)
def outside(a,b):
    q0,q1=int(a*SR),int(b*SR);n=q1-q0;f=np.minimum(1,np.minimum(np.arange(n),n-np.arange(n))/(.02*SR))
    for c in(0,1):B[q0:q1,c]+=(bp(rng.standard_normal(n),70,650)*.026+bp(rng.standard_normal(n),1500,6000)*.0035)*f
    birds(a,b,1.3,.038)
def s6(S):
    o=S('bean');q=int(o*SR);t=np.arange(q)/SR;f=np.minimum(1,(q-np.arange(q))/(.02*SR))
    for c in(0,1):B[:q,c]+=(bp(rng.standard_normal(q),60,600)*.013+(np.sin(2*np.pi*100*t)+.4*np.sin(2*np.pi*200*t+1)+.3*np.sin(2*np.pi*50*t))*(.0045+.0075*sm(.3,.6,t)*(1-sm(8.9,9.0,t))))*f
    s=S('fridge');put(s+.33,thud(90,.03,.2)+bp(noise(.2),300,2400)*env(int(.2*SR),.001,.018),.22,0,.3);n=int(.35*SR);put(s+.36,bp(noise(.35),1200,5000)*np.hanning(n),.05,0,.2)
    for a in(.55,.75,.95,1.15):tick(s+a,.05,rng.uniform(2500,4200),.1,.3)                          # the bottles that are not there
    n=int(.7*SR);e=np.arange(n)/SR;put(s+.5,np.sin(2*np.pi*(340*e+60*np.sin(e*9)))*np.exp(-((e*19)%1)*6)*np.hanning(n),.025,0,.3);put(s+1.26,thud(120,.03,.2),.12,0,.3)
    s=S('look')
    for a,p in((.7,-.2),(1.9,.2),(2.8,.3),(3.6,0)):tick(s+a,.05,2100,p,.3);tick(s+a+.07,.03,2600,p,.3)
    s=S('pack');rustle(s+.5,.5,.06);swish(s+1.0,1.1,400,2600,.12);put(s+2.1,thud(110,.05,.3)+bp(noise(.3),300,2000)*env(int(.3*SR),.001,.03),.26,0,.3);claws(s+2.1,s+2.35,14,.08);tick(s+3.0,.09,1800);claws(s+3.5,s+4.5,15,.10,0,.6)
    s=S('bean');outside(s,40);claws(s,s+2.05,13,.09,-.2,0);swish(s+2.6,.4,300,1500,.03);tick(s+3.05,.10,1500);squish(s+3.1,.16,.12);chew(s+3.70,4,.17,0,.17)
    s=S('trail');claws(s,s+6,16,.055,.45);claws(s,s+6,11,.07,.1,None,(1300,2200));claws(s,s+6,8,.09,-.35,None,(900,1700))
    for q_,(x0,sc,p) in enumerate(((3.05,.56,.45),(2.30,.86,.1),(1.35,1.05,-.35))):
        for i in range(27):
            if i%3==q_:
                tp=(2.45+.3*i-(x0-.3*sc))/.72
                if 0<tp<5.9:tick(s+tp,.07,1400,p);squish(s+tp+.03,.12,.07,p)
                if -.6<tp<5.2:chew(s+max(0,tp+.65),4,.10,p,.16)
    s=S('news');claws(s,s+.12,16,.07,-.3);swish(s+.5,.5,900,5000,.07,.2);put(s+1.08,thud(130,.02,.15),.10,.2);tick(s+4.7,.03,1900,-.3)
    s=S('ask');tick(s+2.0,.03,2000,-.3);swish(s+5.4,.4,900,4500,.04)
    s=S('arm');claws(s,s+.3,13,.06);swish(s+.5,.55,900,5200,.10);tick(s+1.75,.10,1500);squish(s+1.80,.16,.13);chew(s+2.4,4,.17,0,.17);swish(s+2.6,.5,900,5000,.08);put(s+3.18,thud(105,.05,.3)+bp(noise(.3),400,2500)*env(int(.3*SR),.001,.02),.20,0,.1)
    verb(.45,.22)
def s13a(S):
    air(.012,60,600);hum(.0028);n=len(B)
    for i in range(10):tick(i+.4,.022,2300 if i%2 else 1900,.75,.5)                                # a kitchen clock
    birds(0,10,3.5,.010)
    for a,p in((.1,.5),(1.25,.3),(2.2,-.6)):tick(a,.03,2300,p,.3);squish(a+.05,.25,.03,-.1)
    s=S('snap');squish(s+.15,.75,.10,.1);squish(s+1.0,.5,.17,.1,2)
    for i in range(9):tick(s+1.02+.06*i,.035+.008*i,500+60*i,.1,.1)
    e=np.arange(int(.35*SR))/SR;put(s+1.55,np.sin(2*np.pi*(150*e+900*e*np.exp(-e/.03)))*np.exp(-e/.05)+bp(noise(.35),700,6500)*np.exp(-e/.010)*1.2,.30,.1,.3)     # the ear comes off
    for i,a in enumerate((.10,.24,.38,.52)):e=np.arange(int(.12*SR))/SR;put(s+1.55+a,np.sin(2*np.pi*(95+8*i)*e)*np.hanning(len(e)),.16*.6**i,.1)
    s=S('give');squish(s+.1,.8,.05,.1);put(s+1.13,thud(120,.045,.3)+.6*bp(noise(.3),300,1800)*env(int(.3*SR),.002,.02),.26,.1,.3);squish(s+1.15,.22,.12,.1,-1);squish(s+1.5,.7,.04)
    verb(.45,.25)
if __name__=='__main__':
    for sc in sys.argv[1:]:
        ED={n:a/24 for n,a,k in json.load(open(f'g4/{sc}/edit.json'))};nf=sum(k for _,_,k in json.load(open(f'g4/{sc}/edit.json')));N=nf*SR//24
        rng=np.random.default_rng(11);B=np.zeros((N,2));WET=np.zeros((N,2));globals()[sc](lambda n:ED[n])
        pk=np.abs(B).max();g=min(1.6,.47/pk);B*=g;k=int(.01*SR);B[:k]*=np.linspace(0,1,k)[:,None];B[-k:]*=np.linspace(1,0,k)[:,None];sf.write(f'g4/{sc}/{sc}_sfx.wav',B,SR,subtype='PCM_24')
        w=int(.5*SR);r=[20*math.log10(np.sqrt((B[i:i+w]**2).mean())+1e-9) for i in range(0,N-w,w)];print(sc,N/SR,'peak dB',round(20*math.log10(np.abs(B).max()),1),'gain',round(g,2),'rms per .5s',' '.join('%d'%x for x in r))
