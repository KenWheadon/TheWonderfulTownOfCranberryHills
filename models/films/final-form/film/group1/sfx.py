"""sfx.py c0|titles|b3 : effects and room tone, no speech, no music"""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
W=sys.argv[1];SR=48000;rng=np.random.default_rng(5);ED={n:(a,k) for n,a,k in json.load(open('~/w/edit.json'))}
TOT=dict(c0=1920,titles=480,b3=505-4)[W]/24
if W=='b3':TOT=sum(ED[n][1] for n in('p_a','p_b','p_c'))/24
if W=='c0':TOT=sum(k for n,(a,k) in ED.items() if n[:2]=='c_')/24
N=int(round(TOT*SR));B=np.zeros((N+SR*4,2))
def flt(x,lo,hi,o=2):
    return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f):return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
def put(t,x,g=1,pan=0):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,len(B)-i)];B[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.4;B[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.4
noise=lambda s:rng.standard_normal(int(s*SR));E=lambda n:np.arange(n)/SR
def ring(fs,ds,gs,s=1.5):t=E(int(s*SR));return sum(g*np.sin(2*np.pi*f*t)*np.exp(-t/d) for f,d,g in zip(fs,ds,gs))
def thud(t,f=80,d=.09,g=.4,pan=0):e=E(int(.4*SR));put(t,np.sin(2*np.pi*(f*e+f*.04*(1-np.exp(-e/.02))))*np.exp(-e/d)+.25*flt(noise(.4),200,1800)*np.exp(-e/.015),g,pan)
def burst(t,d,lo,hi,g,a=.02,dec=.35,pan=0):x=flt(noise(d),lo,hi);e=E(len(x));put(t,x*np.minimum(1,e/a)*np.exp(-e/(d*dec))*np.minimum(1,(d-e)/.04),g,pan)
def swell(t,d,lo,hi,g,p=1.4,pan=0):x=flt(noise(d),lo,hi);e=E(len(x))/d;put(t,x*e**p*np.minimum(1,(1-e)*15),g,pan)
def crisp(t,d,g,rate=60,lo=1500,hi=9000):
    for _ in range(int(d*rate)):x=flt(noise(.014),lo,hi);put(t+rng.uniform(0,d),x*np.exp(-E(len(x))/.0022),g*min(3,rng.exponential(1)),rng.uniform(-.4,.4))
def paper(t,d=.35,g=.10,pan=0):
    burst(t,d,1800,9000,g*.6,.03,.4,pan);crisp(t,d*.8,g*.8,70,2500,11000)
def click(t,g=.2,f=2300,pan=0):x=ring((f,f*1.52),(.008,.006),(.6,.4),.08)+flt(noise(.08),2000,8000)*np.exp(-E(int(.08*SR))/.002)*.3;put(t,x,g,pan)
def tone(g=.006):
    x=np.stack([lp(rng.standard_normal(len(B)),420) for _ in(0,1)],1);B[:]+=x*g/ x.std()
def fire(t0,t1,gf,sc=1.):
    """soft roar with crackle; gf(t) level"""
    n=int((t1-t0)*SR);e=t0+E(n);k=np.array([gf(x) for x in np.arange(t0,t1+.05,.02)]);k=np.interp(e,np.arange(t0,t1+.05,.02)[:len(k)],k);fl=lp(rng.standard_normal(n),7);fl/=fl.std()
    for c,p in((0,-.4),(1,.4)):
        x=flt(rng.standard_normal(n),60,700);x/=x.std();i=int(t0*SR);B[i:i+n,c]+=(x*(1+.35*np.clip(fl,-2,2))*k*.022*sc)[:len(B)-i]
    for _ in range(int((t1-t0)*9)):
        t=rng.uniform(t0,t1);d=rng.uniform(.002,.009);x=flt(noise(.03),700,6500);put(t,x*np.exp(-E(len(x))/d),gf(t)*.05*sc*min(4,rng.exponential(1.2)),rng.uniform(-.6,.6))
if W=='c0':
    S=lambda n,o=0:ED[n][0]/24+o;tone();near={'c_me','c_im','c_less','c_ifi','c_out','c_light','c_toast'};mid={'c_door','c_note','c_est'}
    sh=[(a/24,(a+k)/24,n) for n,(a,k) in ED.items() if n[:2]=='c_']
    def lv(t):
        n=next((n for a,b,n in sh if a<=t<b),'c_light');return 1. if n in near else .7 if n in mid else .35
    fire(0,TOT,lv)
    for t in(.5,1.4,2.3):burst(t,.5,300,900,.012,.2,.6,-.5)
    for i in range(5):t=S('c_rail',.3)+i*.61;x=ring((3300+rng.uniform(-300,300),4200),(.05,.04),(.4,.3),.3);put(t,x,.012,-.5)   # rail rings stir
    burst(S('c_est',2.4),.25,400,3000,.05);click(S('c_est',2.75),.05,3800);crisp(S('c_toast',1.2),3.2,.035,70,2500,9000);swell(S('c_toast',1.2),2.8,2500,7000,.022,1.2);click(S('c_toast',4.35),.04,1500)
    for t,f in((6.5,659),(6.95,523)):put(S('c_toast',t),ring((f,f*2,f*3.01,f*4.2),(.55,.35,.18,.08),(.6,.25,.10,.05),1.8),.20,.45)
    click(S('c_door',.18),.22,1200,.2);click(S('c_door',.28),.16,900,.2);n=int(.8*SR);e=E(n);x=np.sign(np.sin(2*np.pi*np.cumsum(70+45*np.sin(e*4)+8*rng.standard_normal(n).cumsum()/900)/SR));put(S('c_door',.38),flt(x,500,2600)*np.hanning(n),.045,.3);thud(S('c_door',1.25),90,.05,.10,.4)
    for t in(.5,3.2):burst(S('c_long',t),.3,300,2200,.04)
    paper(S('c_long',.75),.3,.05);x=ring((1450,2260,3400),(.10,.07,.04),(.5,.3,.2),.5);put(S('c_us',3.35),x,.08,.35);burst(S('c_us',3.3),.6,200,1600,.05,.1,.5,.35);burst(S('c_us',5.0),.35,300,2000,.04,.1,.5,-.2);put(S('c_us',6.35),x,.05,.35);thud(S('c_us',6.4),120,.05,.08,.3)
    for a,b in((.4,1.55),(4.0,5.05)):
        paper(S('c_note',a),.5,.09,-.1);paper(S('c_note',b-.35),.2,.07);burst(S('c_note',b),1.25,200,2600,.16,.05,.3,.1);crisp(S('c_note',b),1.1,.06,90)
    paper(S('c_note',7.0),.4,.08,-.1);paper(S('c_read',.1),.4,.07);paper(S('c_read',5.6),.25,.05);put(S('c_just',2.0),x,.05,.35);burst(S('c_just',1.9),.6,200,1600,.04,.1,.5,.35)
    burst(S('c_light',.3),.5,300,2200,.04);crisp(S('c_light',1.45),.5,.07,140,2500,10000);swell(S('c_light',1.4),.45,1500,7000,.09,.8);swell(S('c_light',2.95),.75,900,5000,.10);crisp(S('c_light',3.0),.7,.05,150,3000,10000);burst(S('c_light',3.92),.75,400,3400,.12,.06,.4)
if W=='b3':
    tone(.007);T1=ED['p_a'][1]/24;T2=T1+ED['p_b'][1]/24
    fire(0,TOT,lambda t:1.4 if T1<t<T2 else .7)
    burst(4.85,.5,300,2200,.035);crisp(6.1,.5,.06,140,2500,10000);swell(6.05,.45,1500,7000,.08,.8);burst(7.6,.5,300,1800,.03);swell(T1+.7,4.3,700,5200,.13,1.1);crisp(T1+.8,4.0,.05,130,3000,10000);burst(T1+5.45,1.3,350,3200,.14,.08,.4)
    cg=lambda t:np.interp(t,[7.2,9,12,17.3,T2+2.5,T2+4.6,T2+5.6],[0,.5,1.6,2.8,4.0,1.0,0]);fire(7.2,TOT,cg,.55);crisp(T1,T2+4-T1,.03,30,600,5000)
    for t in(T2+2.2,T2+2.9,T2+3.6):burst(t,.5,200,1500,.07,.03,.3,rng.uniform(-.6,.6))
    for i in range(3):put(T2+5.0+i*.23,ring((3100+i*240,4700),(.09,.05),(.5,.3),.5),.025*(1-.25*i),.5)       # rings settle on the bare rail
if W=='titles':
    tone(.004);t=0
    def flash(q,g=1):burst(q,.10,900,9000,.42*g,.001,.18);thud(q,150,.03,.24*g);n=int(.9*SR);e=E(n);put(q+.08,np.sin(2*np.pi*np.cumsum(2600+5200*(1-np.exp(-e*1.6)))/SR)*np.minimum(1,e/.1)*np.exp(-e/.35),.016*g)
    sys.argv=['x','/tmp'];src=open('~/w/tcomp.py').read();CARDS=eval(src.split('CARDS=')[1].split('\n')[0])
    for c in CARDS:
        n=c[0];q=t+22/24;burst(t,.22,900,6000,.07,.02,.4);thud(t+.05,140,.025,.09);flash(q)
        s=t+(22+(20 if n=='t_sewer' else 9))/24;thud(s,75,.06,.42);burst(s,.10,400,3500,.12,.001,.2)
        if n=='t_fin':burst(q+.2,1.2,150,2400,.24,.12,.4);crisp(q+.25,.95,.09,110)
        if n=='t_eel':paper(q+.0,.6,.26);crisp(q+.02,.7,.14,130,2500,11000)
        if n=='t_sewer':[flash(q+i*4/24,.7) for i in(1,2,3)]
        if n=='t_clerk':
            e=E(int(.1*SR));put(q+.95,np.sin(2*np.pi*(260*e+900*e*e))*np.hanning(len(e))*np.exp(-e/.05),.24);burst(q+.42,.5,200,1500,.09,.05,.4)
        if n=='t_gnome':[(burst(q+.42+i*.075,.08,900,7000,.24,.001,.25),crisp(q+.42+i*.075,.06,.12,120)) for i in range(10)]
        t+=c[1]/24
    paper(t-.02,.3,.16);thud(t+.03,65,.14,.42)
ir=noise(.5)*np.exp(-E(int(.5*SR))/.09);ir=flt(ir,250,4500);ir/=np.sqrt((ir**2).sum());B+=.16*np.stack([fftconvolve(B[:,c],np.roll(ir,c*37))[:len(B)] for c in(0,1)],1);O=B[:N];pk=abs(O).max();O=np.tanh(O*1.1/.48)*.48 if pk>.4 else O;f=int(.01*SR);O[:f]*=np.linspace(0,1,f)[:,None];O[-f:]*=np.linspace(1,0,f)[:,None]
sf.write(f'~/w/{W}_sfx.wav',O,SR,subtype='PCM_16');print(W,round(TOT,3),'raw peak',round(pk,3),'peak dB',round(20*np.log10(abs(O).max()),1),'rms dB',round(20*np.log10(O.std()),1))
