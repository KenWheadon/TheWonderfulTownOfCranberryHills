"""mix.py OUT.wav : AN ARM AND A LEG soundtrack. Voices from vo/, every effect and all the music is made here, from nothing."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL
SR=44100; END=3.6; N=int((TOTAL+END)*SR); rng=np.random.default_rng(3); T=lambda s,t=0.:START[s]+t; D={s['id']:s['s'] for s in SHOTS}; E=lambda s:START[s]+D[s]; pi=np.pi
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/../{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
fx,mu,vo=(np.zeros((N,2)) for _ in range(3))
def put(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR)); a=a[-i:] if i<0 else a; i=max(i,0); a=a[:max(0,N-i)]*g; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.004,o=.05): a=np.array(a,float); n,m=max(1,int(i*SR)),max(1,int(o*SR)); n=min(n,len(a)); m=min(m,len(a)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def filt(a,lo=0,hi=20000): X_=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X_/(1+(q/hi)**4)*(1-1/(1+(q/max(lo,1))**4)),len(a))
def band(a,f,w): X_=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X_*np.exp(-((q-f)/w)**2),len(a))
noise=lambda d:rng.normal(size=int(d*SR)); X=lambda d:np.arange(int(d*SR))/SR; hz=lambda m:440*2**((m-69)/12)
def ring(freqs,d,k=6.,amps=None): t=X(d); return sum((amps[i] if amps else 1/(i+1))*np.sin(2*pi*f*t)*np.exp(-t*k*(1+.35*i)) for i,f in enumerate(freqs))
def room(a,d=1.1,g=.25,lo=200,hi=5000):
    """a short tail"""
    n=int(d*SR); ir=filt(rng.normal(size=n)*np.exp(-np.arange(n)/SR*5.5/d),lo,hi); ir/=np.sqrt((ir**2).sum()); L=len(a)+n; w=np.fft.irfft(np.fft.rfft(a,L)*np.fft.rfft(ir,L),L); o=np.zeros(L); o[:len(a)]=a; return o+g*w
def loud(a): k=int(.08*SR); c=np.cumsum(np.pad(a**2,(k,k))); return np.sqrt((c[k:]-c[:-k]).max()/k)+1e-9
def lay(a,t,g,pan=0.): put(fx,a/loud(a),t,g,pan)       # g is the loudness of its loudest moment
def gulp(t,g):
    """down it goes: two round drops, the second lower"""
    for q,f0,f1,k in((0,210,520,.8),(.13,420,150,1.)): d=.13; x=X(d); f=f0*(f1/f0)**(x/d); lay(fade(np.sin(2*pi*np.cumsum(f)/SR)*np.sin(pi*x/d)**.7+.15*band(noise(d),900,300),.01,.03),t+q,g*k)
def flop(t,g): d=.3; x=X(d); lay(fade(room(filt(noise(d),120,1900)*np.exp(-x*22)+1.3*np.sin(2*pi*np.cumsum(150*np.exp(-x*12)+55)/SR)*np.exp(-x*15),.4,.15),.001,.06),t,g)
def impact(t,g): d=.45; x=X(d); lay(fade(room(np.tanh(2.5*(np.sin(2*pi*np.cumsum(120*np.exp(-x*20)+48)/SR)*np.exp(-x*11)+.6*filt(noise(d),300,5200)*np.exp(-x*45))),.6,.2),.0006,.1),t,g)
def blorf(t,g,pan=0.):
    """a jar giving up"""
    d=.42; x=X(d); f=150-70*x/d+22*np.sin(2*pi*17*x); s_=2*((np.cumsum(f)/SR)%1)-1; lay(fade(room(band(s_,330+260*x.mean(),170)+.5*band(s_,800,200)*(x<.2)+.35*filt(noise(d),200,1500)*(.5+.5*np.sin(2*pi*21*x)),.3,.1)*1.,.006,.15),t,g,pan)
# ---- voices
LV=dict(g1=1.05,g3=1.08,p7=1.08,p3=1.05,n1=.92,n2=.95,n3=.95,n4=.95,n5=1.0); SP=[]
WET={'S12','S14'}                                                       # the lines he says under water
def wet(a): n=np.arange(len(a))/SR; return filt(a,110,1500)*(1+.20*np.sin(2*pi*7.5*n))*1.35+.30*filt(a,1500,3600)
FAR={'S26':.72,'S22':1.}
for s in SHOTS:
    for n,t in s.get('vo',[]):
        a=load('vo/'+n)
        if s['id'] in WET: a=wet(a)
        a=a/np.sqrt(np.mean(a[abs(a)>.03*abs(a).max()]**2))*.16; k=.55 if s['id'] in('S26','S16','S06') else .05; SP.append((T(s['id'],t),T(s['id'],t)+len(a)/SR)); put(vo,fade(room(a,.9 if k>.1 else .4,k*.5 if k>.1 else k,300,4000),.004,.05),T(s['id'],t),LV.get(n,1.)*FAR.get(s['id'],1.),{'n':.14,'g':-.08}.get(n[0],0.))
# ---- effects
def tok(t,g=.4,f=520,pan=0.): d=.16; x=X(d); put(fx,fade(room(np.sin(2*pi*f*x)*np.exp(-x*55)+.5*np.sin(2*pi*f*2.7*x)*np.exp(-x*90)+.4*filt(noise(d),500,4000)*np.exp(-x*120),.4,.15),.0006,.03),t,g*.5,pan)
def ding(t,g=.4,f=2090,pan=.1): put(fx,fade(room(ring((f,f*2.74,f*5.3),1.8,3.2,[1,.5,.2]),1.2,.25),.0008,.3),t,g*.5,pan)
def shing(t,g=.3,d=.7,pan=.1): x=X(d); put(fx,fade(room(sum(np.sin(2*pi*f*x*(1+.012*x/d))*np.exp(-x*(5+i))/(1+.4*i) for i,f in enumerate((2950,4180,5630,7400)))+.5*filt(noise(d),3500,9000)*np.exp(-x*14),.8,.2),.02,.15),t,g*.3,pan)
def swish(t,g=.3,d=.16,pan=0.): x=X(d); put(fx,fade(filt(noise(d),1200,7000)*np.sin(pi*x/d)**2,.01,.02),t,g*.4,pan)
def step(t,g=.3,pan=0.): d=.18; x=X(d); put(fx,fade(room(np.sin(2*pi*np.cumsum(90*np.exp(-x*9)+45)/SR)*np.exp(-x*28)+.35*filt(noise(d),250,1800)*np.exp(-x*60),.6,.2),.001,.04),t,g*.6,pan)
def grass(t,g=.2,pan=0.): d=.14; x=X(d); put(fx,fade(filt(noise(d),700,4200)*np.exp(-x*30)*(.6+.4*np.sin(2*pi*55*x))+.5*np.sin(2*pi*80*x)*np.exp(-x*40),.004,.03),t,g*.4,pan)
def nut(t,g=.3,pan=0.): [tok(t+q,g*k,900+60*i,pan) for i,(q,k) in enumerate(((0,1.),(.21,.55),(.36,.35),(.45,.2)))]
def rub(t,d,g=.2,r=5.,pan=0.): x=X(d); put(fx,fade(filt(noise(d),700,4500)*np.abs(np.sin(pi*r*x))**1.5,.02,.05),t,g*.35,pan)
def under(a): return filt(a,40,420)
def cash(t,g=.42,pan=.2,wet=False):
    """the register: a bell and a drawer"""
    d=1.6; x=X(d); b=ring((2090,2090*2.74,2090*5.3),d,3.4,[1,.5,.2]); w=noise(.16)*np.exp(-X(.16)*26); w=filt(w,250,3200); b[int(.05*SR):int(.05*SR)+len(w)]+=.55*w; b=room(b,1.0,.2)
    if wet: b=filt(b,60,700)*2.2*(1+.5*np.sin(2*pi*9*np.arange(len(b))/SR))
    put(fx,fade(b,.0008,.3),t,g*.5,pan)
def fwop(t,g=.5,pan=0.): d=.32; x=X(d); lay(fade(room(filt(noise(d),90,1500)*np.exp(-x*20)*1.6+np.sin(2*pi*np.cumsum(120*np.exp(-x*14)+60)/SR)*np.exp(-x*16)+.35*filt(noise(d),2500,8000)*np.exp(-x*70),.5,.18),.004,.06),t,g*.40,pan)
def patter(t,d,g=.12,n=24): [put(fx,fade(filt(noise(.07),300,1800)*np.exp(-X(.07)*70)+np.sin(2*pi*(170+90*rng.random())*X(.07))*np.exp(-X(.07)*60),.001,.02),t+d*rng.random(),g*rng.uniform(.5,1.),rng.uniform(-.4,.4)) for i in range(n)]
def drip(t,g=.2,pan=0.): d=.12; x=X(d); f=700+900*(x/d)**1.5+rng.uniform(-120,160); put(fx,fade(room(np.sin(2*pi*np.cumsum(f)/SR)*np.exp(-x*26),.6,.3),.002,.03),t,g*.5,pan)
def creak(t,d,g=.12): x=X(d); f=60+130*(x/d)**2; s_=np.sin(2*pi*np.cumsum(f*.5)/SR)>.92; put(fx,fade(room(filt(s_*rng.normal(size=len(x)),400,3000)*np.linspace(.3,1,len(x)),.4,.15),.05,.03),t,g)
def wind(t,d,g=.2,f0=350,f1=900,pan=0.): x=X(d); n_=noise(d); u=x/d; put(fx,fade((band(n_,f0,160)*(1-u)+band(n_,f1,300)*u)*2.2*(.75+.25*np.sin(2*pi*.8*x)),.25,.3),t,g,pan)
def rumble(t,d,g=.3,env=None): x=X(d); e_=np.interp(x,*(env or ([0,d*.2,d*.8,d],[0,1,1,0]))); a=filt(noise(d),28,170)*3+.35*filt(noise(d),170,900)*(.5+.5*np.sin(2*pi*13*x)); put(fx,fade(a*e_/np.percentile(np.abs(a),99),.02,.1),t,g)
def surge(t,d,g=.4,pan=0.):
    """a great deal of water arriving"""
    x=X(d); w=filt(noise(d),60,1500)*np.exp(-x*1.7/d*1.3)+.8*filt(noise(d),1500,8000)*np.exp(-x*3./d)+.9*np.sin(2*pi*np.cumsum(95*np.exp(-x*6)+34)/SR)*np.exp(-x*5); put(fx,fade(room(w/np.percentile(np.abs(w),99.6),1.1,.25),.004,.3),t,g,pan)
def shower(t,d,g=.2,pan=0.): x=X(d); w=filt(noise(d),2200,9500)*np.interp(x,[0,d*.15,d*.5,d],[0,1,.6,0]); put(fx,fade(w/np.percentile(np.abs(w),99.5),.05,.2),t,g*.6,pan)
def whoosh(t,d,g=.4,p0=-.5,p1=.5): x=X(d); u=x/d; w=(band(noise(d),260,140)+.5*filt(noise(d),500,2600)*np.sin(pi*u)**2)*np.sin(pi*u)**1.3; w/=np.abs(w).max(); n_=int(t*SR); p=p0+(p1-p0)*u; e_=min(N,n_+len(w)); w=w[:e_-n_]; p=p[:e_-n_]; fx[n_:e_,0]+=w*g*(1-np.maximum(0,p)); fx[n_:e_,1]+=w*g*(1+np.minimum(0,p))
def bubble(t,g=.12,pan=0.): d=.10; x=X(d); f=rng.uniform(260,620); put(fx,fade(np.sin(2*pi*np.cumsum(f*(1+1.5*x/d))/SR)*np.sin(pi*x/d),.01,.02),t,g,pan)
def under_room(t,d,g=.22):
    """under water: a low hum, and bubbles going past"""
    x=X(d); w=filt(noise(d),35,260)*(.8+.2*np.sin(2*pi*.5*x)); put(fx,fade(w/np.percentile(np.abs(w),99),.05,.05),t,g*.55); [bubble(t+q,g*rng.uniform(.25,.7),rng.uniform(-.6,.6)) for q in np.sort(rng.uniform(.02,d-.12,int(d*7)))]
def creakw(t,d=.5,g=.2,f0=210,f1=330,pan=0.): x=X(d); f=f0+(f1-f0)*(x/d)**1.5+14*np.sin(2*pi*9*x); s_=2*((np.cumsum(f)/SR)%1)-1; put(fx,fade(room(band(s_,900,500)*(.4+.6*(np.sin(2*pi*31*x)>0)),.4,.2),.04,.08),t,g*.6,pan)
def flap(t,n,p0,p1,g=.3,pan=0.):
    """the price board going round"""
    q=t; 
    for i in range(n): tok(q,g*(1-.4*i/n),700+25*(i%3),pan); swish(q-.02,g*.5,.07,pan); q+=p0+(p1-p0)*(i/n)**1.6
def bird(t,g=.05,pan=.4):
    for i in range(int(rng.integers(3,6))): d=.09; x=X(d); f=rng.uniform(3000,3900); put(fx,fade(room(np.sin(2*pi*np.cumsum(f*(1+.18*np.sin(2*pi*11*x)))/SR)*np.sin(pi*x/d),1.1,.3),.01,.02),t+.13*i,g,pan)
def hammer_(t,g=.5): d=.3; x=X(d); lay(fade(room(np.sin(2*pi*240*x)*np.exp(-x*30)+.7*np.sin(2*pi*610*x)*np.exp(-x*45)+.8*filt(noise(d),900,6000)*np.exp(-x*90)+.7*np.sin(2*pi*np.cumsum(120*np.exp(-x*20)+50)/SR)*np.exp(-x*16),.5,.2),.0006,.05),t,g,-.1)
def cork(t,g=.3,pan=0.): d=.12; x=X(d); put(fx,fade(room(np.sin(2*pi*np.cumsum(420+700*np.exp(-x*60))/SR)*np.exp(-x*42)+.5*filt(noise(d),800,5000)*np.exp(-x*100),.5,.2),.0006,.03),t,g,pan)
def pourw(t,d,g=.14,pan=0.): x=X(d); f=480+520*(x/d); w=band(noise(d),700,260)*1.5+.6*np.sin(2*pi*np.cumsum(f*(1+.10*np.sign(np.sin(2*pi*19*x))))/SR)*(.5+.5*np.sin(2*pi*13*x)); put(fx,fade(w/np.abs(w).max(),.03,.06),t,g,pan)
def pop_(t,g=.4,pan=0.):
    """a ham joint letting go: a cork and a snap"""
    cork(t,g,pan); d=.16; x=X(d); put(fx,fade(room(filt(noise(d),900,6500)*np.exp(-x*75)+np.sin(2*pi*180*x)*np.exp(-x*32),.4,.15),.0006,.03),t+.01,g*.8,pan)
def cloth(t,d=.25,g=.2,pan=0.): x=X(d); put(fx,fade(filt(noise(d),900,6000)*np.sin(pi*x/d)**1.5*(.6+.4*np.sin(2*pi*28*x)),.01,.03),t,g*.4,pan)
def mackerel(t,g=.22,pan=0.): d=.12; x=X(d); put(fx,fade(room(filt(noise(d),500,3600)*np.exp(-x*50)+.7*np.sin(2*pi*np.cumsum(230*np.exp(-x*14)+90)/SR)*np.exp(-x*34),.3,.12),.001,.03),t,g,pan)
def cutfx(t):
    """a new place: whatever was still ringing stops"""
    i=int(t*SR); k=int(.05*SR); fx[i-k//2:i+k//2]*=np.linspace(1,0,2*(k//2))[:,None]**1.0; fx[i+k//2:]*=0
# the garden: air, and a bird now and then
t=np.arange(N)/SR; amb=filt(noise(N/SR+.01)[:N],180,1400)*(.8+.2*np.sin(2*pi*.13*t)); amb[int(TOTAL*SR):]=0
for a_,b_ in(('S12','S13'),('S14','S15'),('S16','S17')): amb[int(T(a_)*SR):int(T(b_)*SR)]=0
def steps(sid,t0,t1,p,g=.22,pan=0.):
    q=t0
    while q<t1: step(T(sid,q),g,pan); grass(T(sid,q+.01),g*.7,pan); q+=p
FXL=[]
# ---- effects, shot by shot (things that must not run on into the next shot come first)
under_room(T('S12'),D['S12'],.30); under_room(T('S14'),D['S14'],.30); under_room(T('S16'),D['S16'],.30)
[mackerel(T('S12',q),.42,.2*(-1)**i) for i,q in enumerate((1.02,1.10,1.75,2.5,3.1))]; mackerel(T('S12',1.0),.5)
x=X(2.0); w_=filt(noise(2.0),60,420)*np.sin(pi*x/2.0)**1.5; put(fx,w_/np.abs(w_).max(),T('S14',.02),.40); put(fx,filt(ring((410,655,980),1.6,2.5),100,900),T('S14',.35),.18,.2)
rumble(T('S16'),2.9,.22); [ (tok(T('S16',q),.55,260+90*(i%3),.4*(-1)**i),mackerel(T('S16',q+.08),.3)) for i,q in enumerate((.35,.8,1.2,1.55,1.95,2.4))]
for a_,b_ in(('S12','S13'),('S14','S15'),('S16','S17')):                 # the three kitchen shots stop dead at the cut
    i,j=int(T(b_)*SR),int((T(b_)+1.5)*SR); fx[i:j]=0
put(fx,amb,0,.0055)
[bird(T(s_,q),g,p) for s_,q,g,p in(('S01',.3,.10,.4),('S01',2.6,.08,-.4),('S04',1.9,.07,.5),('S11',.1,.05,-.4),('S23',1.6,.06,.4),('S28',.05,.05,-.4))]
creakw(T('S01',.05),.45,.22); steps('S01',.5,4.2,.52,.20)
swish(T('S02',.22),.35,.18,.3); cloth(T('S02',.42),.12,.5,.2); [cloth(T('S02',q),.08,.35,.2) for q in(.62,.95)]
cloth(T('S03',1.55),.2,.25); swish(T('S03',1.6),.4,.16,-.2)
cloth(T('S04',.62),.3,.2)
steps('S05',.05,3.0,.27,.34,-.1); whoosh(T('S05',.85),.45,.16,-.5,.1); tok(T('S05',1.05),.8,430,-.2); flap(T('S05',1.10),22,.045,.20,.36,-.15); cash(T('S05',2.72),.50,-.1)
creakw(T('S06',.72),.6,.35,120,190); rumble(T('S06',.7),3.1,.42,([0,.6,.75,1.6,3.1],[0,.6,1,.7,.25])); impact(T('S06',1.35),.20); [nut(T('S06',1.7+.28*i),.13,rng.uniform(-.4,.4)) for i in range(7)]; whoosh(T('S06',1.3),2.4,.28,0,0)
x=X(2.2); put(fx,fade(np.sin(2*pi*np.cumsum(260*2**(2.0*(x/2.2)**1.2))/SR)*.6*(1+.2*np.sin(2*pi*6*x)),.1,.2),T('S06',1.4),.055)
wind(T('S07',-.1),2.95,.60,320,520); creakw(T('S07',.6),.7,.12,150,170); x=X(1.7); put(fx,fade(np.sin(2*pi*np.cumsum(1150*2**(-1.9*x/1.7))/SR)*(1-.5*x/1.7),.05,.2),T('S07',.85),.045,.1)
tok(T('S08',1.55),.55,340,.2); ding(T('S08',1.56),.10,1500,.2)
tok(T('S09',2.2),.35,900); swish(T('S09',2.2),.6,.3); tok(T('S09',2.52),.7,430); creakw(T('S09',2.6),.5,.14,400,330); cash(T('S09',2.62),.36,-.1)
x=X(.95); put(fx,fade(np.sin(2*pi*np.cumsum(1500*2**(-2.3*x/.95))/SR)*np.linspace(.5,1,len(x)),.05,.01),T('S10',0),.075); impact(T('S10',.95),.40); surge(T('S10',.95),2.6,.62); shower(T('S10',1.7),1.9,.30); [bubble(T('S10',q),.16,.1) for q in np.linspace(1.9,3.0,7)]
shower(T('S11'),1.3,.26); [drip(T('S11',q),.30,p) for q,p in((.3,.3),(.8,-.1),(1.3,.2),(2.0,.1),(2.45,-.2),(2.75,.3))]; [mackerel(T('S11',.92+.9*i-.02),.20,.15) for i in range(2)]; mackerel(T('S11',.1),.4,.1)
rumble(T('S13',.1),2.0,.18); shing(T('S13',.15),.55,1.2,-.2); surge(T('S13',.5),1.3,.16); steps('S13',.2,2.0,.42,.26,-.3); creakw(T('S13',2.2),.6,.30,90,150)
impact(T('S15',.52),.34); shing(T('S15',.5),.5,1.0,-.2); surge(T('S15',.55),2.4,.52); whoosh(T('S15',.6),1.3,.42,-.3,.2); whoosh(T('S15',1.6),1.3,.36,.2,.0); shower(T('S15',1.2),2.0,.28)
impact(T('S17',.62),.46); rumble(T('S17',.62),1.3,.40,([0,.05,.4,1.3],[0,1,.5,0])); [nut(T('S17',1.0+.16*i),.17,rng.uniform(-.5,.5)) for i in range(6)]; creakw(T('S17',1.1),.6,.22,260,180); mackerel(T('S17',2.05),.40,-.2)
creakw(T('S18',.0),.35,.18,300,240); [drip(T('S18',q),.24,rng.uniform(-.4,.4)) for q in(.4,1.1,1.9,2.4,2.8)]; tok(T('S18',.32),.3,220)
cork(T('S19',.10),.24,.2); pourw(T('S19',.35),.75,.13,.1); [drip(T('S19',q),.13,-.4) for q in(.7,1.9)]; tok(T('S19',1.5),.18,1500,.1)
[hammer_(T('S20',q),.26) for q in(.36,.86)]
grass(T('S21',.05),.2,-.2); cloth(T('S21',1.55),.45,.6,-.2); creakw(T('S21',1.68),.34,.24,170,330,-.2); pop_(T('S21',2.05),.52,-.2); ding(T('S21',2.07),.12,2600)
cloth(T('S22',.85),.3,.5); cash(T('S22',1.02),.40)
for i in range(6): step(T('S22',1.95+.38*i),.55,-.1+.05*i); grass(T('S22',1.96+.38*i),.45,-.1+.05*i)
[cloth(T('S23',q),.10,.45,.1) for q in(.1,.4,.75)]; shing(T('S23',1.45),.22,.5,.2)
shing(T('S24',1.75),.34,.9,.35)
cloth(T('S25',.20),.12,.5,.2); [cloth(T('S25',q),.08,.35,.2) for q in(.42,.70)]; cloth(T('S25',2.75),.25,.35); flap(T('S25',1.95),7,.045,.10,.28,-.5); rumble(T('S25',2.15),1.85,.30,([0,.3,1.3,1.85],[0,1,.8,.8])); creakw(T('S25',2.2),.6,.18,110,170,-.3)
rumble(T('S26'),3.0,.24); wind(T('S26'),3.0,.30,300,520); flap(T('S26',.05),2,.12,.16,.26,-.4); cash(T('S26',.62),.20,-.5); [drip(T('S26',q),.18,rng.uniform(-.4,.4)) for q in(.8,1.5,2.2)]
shing(T('S27',2.52),.16,.5,.3); cloth(T('S27',2.6),.2,.25)
cloth(T('S28',.45),.2,.5); pop_(T('S28',.55),.44); ding(T('S28',.60),.34,2350); 
i=int(TOTAL*SR); k=int(.35*SR); fx[i:i+k]*=np.linspace(1,0,k)[:,None]; fx[i+k:]=0
def pluck(m,d=1.6,br=.55,g=1.):
    """a steel string"""
    f=hz(m); P=int(SR/f); b=rng.uniform(-1,1,P); b=np.convolve(b,np.ones(3)/3,'same')*(1-br)+b*br; n=int(d*SR); o=np.empty(n); prev=0.; damp=.996 if m<55 else .993
    buf=b.copy()
    k=0
    while k<n:
        e=min(P,n-k); o[k:k+e]=buf[:e]; buf=damp*(.5*buf+.5*np.roll(buf,1)); k+=P
    return fade(o,.001,.12)*g
def twang(m,d=1.6,g=1.):
    a=pluck(m,d,.8); t=X(d)[:len(a)]; return (a*(1+.28*np.sin(2*pi*5.8*t)))*g
def whistle(m,d,g=1.,bend=.0): t=X(d); f=hz(m)*2**((bend*np.exp(-t*7))/12)*(1+.008*np.sin(2*pi*5.4*t)*np.minimum(1,t*3)); return fade(np.sin(2*pi*np.cumsum(f)/SR)+.05*filt(noise(d),1500,5000)[:len(t)],.05,.12)*g
def harp(m,d,g=1.): t=X(d); f=hz(m)*(1+.007*np.sin(2*pi*5*t)*np.minimum(1,t*2))*(1-.02*np.exp(-t*9)); p=2*pi*np.cumsum(f)/SR; return fade(filt(sum(np.sin(k*p)/k**.7 for k in range(1,14)),250,3800)*(1+.35*np.sin(2*pi*6.1*t)),.06,.14)*g*.35
def low(m,d,g=1.,a=.4): t=X(d); f=hz(m); p=2*pi*f*t; return fade(sum(np.sin(k*p+k)/k**1.4 for k in range(1,7)),min(a,d/3),min(.4,d/3))*g
def drum(g=1.,f=62,d=.7): t=X(d); return fade(np.sin(2*pi*np.cumsum(f*(1+1.1*np.exp(-t*30)))/SR)*np.exp(-t*6)+.15*filt(noise(d),100,900)*np.exp(-t*40),.001,.1)*g
def bellt(m,d=3.,g=1.): f=hz(m); return fade(room(ring((f,f*2.0,f*2.76,f*4.1,f*5.4),d,1.3,[1,.6,.45,.25,.12]),1.5,.3),.002,.6)*g
def strum(ms,g=1.,d=2.4): n=int((d+.2)*SR); o=np.zeros(n); [o.__setitem__(slice(int(.018*i*SR),int(.018*i*SR)+int(d*SR)),o[int(.018*i*SR):int(.018*i*SR)+int(d*SR)]+pluck(m,d,.6)) for i,m in enumerate(ms)]; return o*g
M=lambda a,t,g=1.,p=0.: put(mu,a,t,g,p)

def koto(m,d=2.2,g=1.,bend=0.):
    a=pluck(m,d,.72); x=X(d)[:len(a)]; a=a+.25*np.sin(2*pi*hz(m)*2*x)*np.exp(-x*6)*abs(a).max()
    if bend: a=np.interp(np.cumsum(2**(bend*np.clip((x-.18)/.22,0,1)/12)),np.arange(len(a)),a,right=0)
    return room(a,1.6,.30)*g
def shaku(m,d,g=1.,b=-1.2): x=X(d); f=hz(m)*2**(b*np.exp(-x*8)/12)*(1+.011*np.sin(2*pi*4.8*x)*np.clip((x-.35)*2,0,1)); p=2*pi*np.cumsum(f)/SR; a=np.sin(p)+.16*np.sin(2*p)+.10*np.sin(3*p)+.35*band(noise(d),hz(m),160)[:len(x)]+.10*filt(noise(d),1500,5000)[:len(x)]; return room(fade(a,.09,min(.3,d/3)),2.0,.4)*g
def reed(m,d,g=1.): x=X(d); f=hz(m)*(1+.006*np.sin(2*pi*5.2*x)*np.clip(x*4-1,0,1)); p=2*pi*np.cumsum(f)/SR; a=sum(np.sin(k*p)*w for k,w in((1,.55),(2,1.),(3,.8),(4,.45),(5,.3),(6,.15))); return room(fade(filt(a,90,2200),.03,min(.09,d/3)),.8,.18)*g*.42
def pizz(m,g=1.): return room(pluck(m,.42,.25),.7,.22)*g
def strings(ms,d,g=1.,a=.5,trem=0.): x=X(d); y=sum(sum(np.sin(2*pi*hz(m)*(1+s)*k*x+7*s*1e3+k)/k**1.5 for k in range(1,8)) for m in ms for s in(-.0022,.0017)); y=y*(1-.45*trem*(.5+.5*np.sin(2*pi*11*x))); return room(fade(filt(y,100,3800),min(a,d/2),min(.5,d/3)),1.6,.35)*g/len(ms)**.7
def taiko(g=1.,f=58,d=1.2): x=X(d); return room(fade(np.tanh(1.5*(np.sin(2*pi*np.cumsum(f*(1+1.0*np.exp(-x*34)))/SR)*np.exp(-x*4.6)+.5*filt(noise(d),150,2400)*np.exp(-x*55))),.001,.2),1.4,.3)*g
def gong(d=3.2,g=1.): x=X(d); return fade(sum(np.sin(2*pi*f*x+i)*np.exp(-x*(1.0+.33*i)) for i,f in enumerate((131,196,262,349,440,587)))/3*np.minimum(1,x/.006),.002,.8)*g
def vibe(m,d=1.6,g=1.): x=X(d); f=hz(m); return room(fade((np.sin(2*pi*f*x)+.30*np.sin(2*pi*4*f*x)*np.exp(-x*9)+.10*np.sin(2*pi*10*f*x)*np.exp(-x*22))*np.exp(-x*2.6)*(1+.22*np.sin(2*pi*5.4*x)),.002,.2),.9,.22)*g*.5
def kick(g=1.): d=.34; x=X(d); return fade(np.tanh(2.2*np.sin(2*pi*np.cumsum(46+130*np.exp(-x*38))/SR)*np.exp(-x*9))+.3*filt(noise(d),1500,6000)*np.exp(-x*160),.0008,.04)*g
def clap(g=1.): d=.26; x=X(d); e=sum(np.where(x>q,np.exp(-(x-q)*(120 if q<.02 else 24)),0) for q in(0,.010,.021)); return room(fade(filt(noise(d),900,6500)*e,.0005,.05),.5,.2)*g*.45
def hat(g=1.,o=0): d=.22 if o else .05; x=X(d); return fade(filt(noise(d),6500,16000)*np.exp(-x*(14 if o else 70)),.0006,.02)*g*.5
def bass(m,d,g=1.): x=X(d); p=2*pi*hz(m)*x; s=sum(np.sin(k*p)/k for k in range(1,12)); return fade(np.tanh(1.3*filt(s,30,220+520*1.0)*np.exp(-x*3.2)),.004,.03)*g
def stab(ms,d,g=1.): x=X(d); s=sum(sum(np.sin(2*pi*hz(m)*(1+q)*k*x)/k for k in range(1,14)) for m in ms for q in(-.004,.004)); return room(fade(filt(s,250,4200)*np.exp(-x*9),.003,.05),.7,.22)*g/len(ms)*.5
def lead(m,d,g=1.): x=X(d); f=hz(m)*(1+.006*np.sin(2*pi*5.6*x)*np.clip(x*5-1,0,1)); p=2*pi*np.cumsum(f)/SR; return room(fade(filt(np.sign(np.sin(p))*.6+np.sin(p)+.4*np.sin(2*p),200,3000),.012,min(.07,d/3)),.8,.2)*g*.35
# ---- music: three tunes. HOME (a little ukulele strut), GOLD (his sixteen beats of slap bass and brass), and NELSON'S TABLE, a slow waltz that gets one more player every time he lays something on it
def cut(t):
    i=int(t*SR); k=int(.012*SR); mu[max(0,i-k):i]*=np.linspace(1,0,k)[:,None][-(i-max(0,i-k)):]; mu[i:]=0
def uke(ms,g=1.,d=.9): n=int((d+.1)*SR); o=np.zeros(n); [o.__setitem__(slice(int(.012*i*SR),int(.012*i*SR)+int(d*SR)),o[int(.012*i*SR):int(.012*i*SR)+int(d*SR)]+pluck(m,d,.45)[:int(d*SR)]) for i,m in enumerate(ms)]; return o*g*.5
def horn(m,d,g=1.): x=X(d); f=hz(m)*(1-.03*np.exp(-x*22)); p=2*pi*np.cumsum(f)/SR; b=.35+.65*np.minimum(1,x/.05); return room(fade(sum(np.sin(k*p)/k**(1.5-.65*b) for k in range(1,12)),.015,min(.10,d/3)),.8,.2)*g*.30
UC=((60,64,67,72),(57,60,64,69),(62,65,69,72),(59,62,65,67)); HT=((0,.5,76),(.5,.5,79),(1.,.75,81),(1.75,.25,79),(2.,.5,76),(2.5,.5,74),(3.,.9,72),(4.,.5,74),(4.5,.5,76),(5.,.75,77),(5.75,.25,76),(6.,.5,74),(6.5,.5,71),(7.,.9,72))
def home(t,d,at=0.,g=1.,b=.46,up=0,wh=1):
    """whistled, over a ukulele"""
    n0=int(np.floor(at)); 
    for k in range(n0,int(at+d/b)+1):
        q=(k-at)*b
        if 0<=q<d-.05:
            c=UC[(k//2)%4]; M(uke([m+up for m in c]),t+q,.30*g,-.15); 
            if q+b*.5<d-.05: M(uke([m+up for m in c[1:]]),t+q+b*.5,.17*g,-.15)
            if k%2==0: M(pizz(c[0]-24+up),t+q,.30*g,.1)
    if wh:
        for q0,l,m in HT:
            q=(q0-at)*b
            if 0<=q<d-.1: M(whistle(m+up,min(l*b*.95,d-q),1.,-1.),t+q,.085*g,.15)
W3=((45,57,60,64),(50,57,62,65),(52,56,62,64),(45,57,60,64)); WT=((0,2,76),(2,1,77),(3,2,81),(5,1,77),(6,1,76),(7,1,74),(8,1,71),(9,3,72))
def table(t,d,lv,at=0.,b=.36,g=1.,end=0):
    """the waltz at Nelson's table, lv players"""
    for k in range(int(at),int(at+d/b)+1):
        q=(k-at)*b
        if not 0<=q<d-.06: continue
        c=W3[(k//3)%4]
        if k%3==0: M(pizz(c[0]-0),t+q,.30*g,-.1)
        elif lv>1: M(pizz(c[1]+12) if lv<4 else uke(c[1:]),t+q,.15*g,.2)
        if k%3==0 and lv>3: M(strings(c[1:],min(3*b,d-q),1.,.12),t+q,.050*g)
    for q0,l,m in WT:
        q=(q0-at)*b
        if 0<=q<d-.1:
            l_=min(l*b*.97,d-q)
            if lv==1: M(pizz(m),t+q,.24*g,.1)
            else:
                M(vibe(m,1.4),t+q,.13*g,.15)
                if lv>2: M(reed(m,l_),t+q,.13*g,.05)
                if lv>3: M(strings((m,),l_,1.,.08),t+q,.075*g,-.1); M(vibe(m+12,1.2),t+q,.06*g,-.2)
GL=((0,.25,57),(.5,.25,60),(1.,.25,62),(1.5,.40,63),(2.,.25,62),(2.5,.25,60),(3.,.7,57),(4.,.25,57),(4.5,.25,60),(5.,.25,62),(5.5,.40,67),(6.,.25,64),(6.5,.25,62),(7.,.7,69))
def goldie(t,d,at=0.,g=1.,up=0,b=.40):
    """his: bass, drums and brass, very pleased with itself"""
    for k in range(int(np.floor(at)),int(at+d/b)+1):
        q=(k-at)*b
        if 0<=q<d-.04: 
            M(kick(),t+q,.42*g); M(bass(33+up+(0,0,3,5)[k%4],b*.45),t+q,.24*g)
            if k%2: M(clap(),t+q,.32*g)
        for h_ in(.5,): 
            if 0<=q+b*h_<d-.04: M(hat(1.,k%2),t+q+b*h_,.17*g,.2); M(bass(45+up+(0,0,3,5)[k%4],b*.3),t+q+b*h_,.17*g)
    for q0,l,m in GL:
        q=(q0-at)*b
        if 0<=q<d-.08: l_=min(l*b*1.6,d-q); [M(horn(m+up+u,l_),t+q,w_*g,p) for u,w_,p in((0,.30,-.1),(7,.15,.2),(12,.13,.1))]
def sting(t,g=1.,up=0): [M(horn(m+up,.55),t,.20*g,p) for m,p in((57,-.2),(64,.2),(69,0),(72,.1))]; M(kick(),t,.5*g); M(bass(33+up,.6),t,.25*g); M(clap(),t,.25*g)
# S01 home
home(T('S01',.10),T('S02',.40)-T('S01',.10)); M(strings((62,63),.5,1.,.2,1.),T('S02',.42),.07); M(taiko(1.,60,.8),T('S02',.42),.28); M(low(38,3.2,1.,.4),T('S02',.45),.06); M(pizz(50),T('S02',1.5),.16); M(pizz(49),T('S02',2.7),.16)
home(T('S03',1.55),1.75,0.,.8,.40,2,0); M(strings((62,66,69,74),1.9,1.,.08),T('S03',1.55),.075); [M(horn(m,.8),T('S03',1.55),.10) for m in(62,69,74)]                 # MORTGAGE is a word with trumpets
table(T('S04',.45),2.1,1)
goldie(T('S05'),T('S06')-T('S05')-.02,0.,1.); sting(T('S05',2.72),.0)
d=2.5; x=X(d); M(strings((45,46),1.35,1.,.9,1.),T('S06',.02),.07); [M(strings((48+4*i,55+4*i,60+4*i),.62,1.,.08,1.),T('S06',1.35+.60*i),.075) for i in range(4)]; M(taiko(1.,50,1.2),T('S06',1.35),.45); [M(horn(m,.28),T('S06',1.35+.30*i),.13) for i,m in enumerate((48,52,55,60,64,67,72,76))]
M(strings((60,67,72,76,79),2.7,1.,.4),T('S07',.02),.075); [M(vibe(m,2.),T('S07',.25+.30*i),.10,.4*(-1)**i) for i,m in enumerate((84,79,76,72,67,64,60))]
table(T('S08',.25),2.3,2)
goldie(T('S09'),2.15,8.,.62); cut(T('S09',2.18)); 
M(taiko(1.3,42,2.0),T('S10',.95),.70); [M(horn(m,1.2),T('S10',.95),.14) for m in(33,45,51)]
table(T('S11',.35),2.5,3)
# under water the home tune is still playing somewhere
i0,i1=int(T('S12')*SR),int(T('S13')*SR); keep=mu[i0:i1].copy(); mu[i0:i1]=0; home(T('S12',.05),D['S12']-.15,0.,1.5,.56,-3); z_=mu[i0:i1].copy(); mu[i0:i1]=keep*.0+np.stack([filt(z_[:,c],60,520) for c in(0,1)],1)*(1+.12*np.sin(2*pi*2.2*np.arange(i1-i0)/SR))[:,None]*1.5; mu[i1:]=0
goldie(T('S13'),D['S13']-.02,0.,.95,2)
M(strings((50,51,57),2.3,1.,1.6,1.),T('S14',.05),.07); M(low(38,2.2,1.,1.),T('S14',.1),.08); cut(T('S14',2.36))
x=X(.5); M(low(38,.5,1.,.3),T('S15',.0),.08); M(taiko(1.3,46,1.6),T('S15',.55),.65); [M(horn(m,1.0),T('S15',.55),.14) for m in(45,57,64,69)]; [M(strings((57+i*2,64+i*2),.34,1.,.04,1.),T('S15',.62+.30*i),.075) for i in range(8)]
b=.30; WZ=((0,64),(1,67),(2,72),(3,71),(4,67),(5,62),(6,65),(7,69),(8,74),(9,72),(10,69))
[M(pizz((45,43)[i%2]),T('S16',.02+3*b*i),.36) for i in range(4)]; [M(uke((60,64,67)),T('S16',.02+b*q),.22) for q in(1,2,4,5,7,8)]; [M(reed(m,b*.9),T('S16',.02+b*q),.17) for q,m in WZ if b*q<2.8]; cut(T('S17',.0))
M(strings((74,75),.6,1.,.5,1.),T('S17',.0),.05); cut(T('S17',.61)); M(taiko(1.4,40,2.0),T('S17',.62),.80); M(vibe(84,2.),T('S17',1.55),.16); M(vibe(88,2.),T('S17',1.75),.12)
M(pizz(48),T('S18',.12),.24); M(low(36,2.3,1.,.6),T('S18',.4),.07); M(pizz(45),T('S18',2.5),.2)
table(T('S19',.10),2.4,3,3.)
[M(kick(),T('S20',q),.30) for q in(.36,.86)]; M(strings((50,57,62,65),1.7,1.,.5,1.),T('S20',1.3),.06); M(clap(),T('S20',2.75),.3)
goldie(T('S21'),2.0,8.,.62); cut(T('S21',2.05)); M(strings((62,63,69),.8,1.,.05,1.),T('S21',2.12),.07)
[M(vibe(m,1.6),T('S22',1.0+.09*i),.12,.2) for i,m in enumerate((72,76,79,84))]
for i in range(6): M(bass(33+(0,3,5,7,10,12)[i],.24),T('S22',1.95+.38*i),.40); M(clap(),T('S22',2.14+.38*i),.16); M(horn(57+(0,3,5,7,10,12)[i],.22),T('S22',1.95+.38*i),.20)
table(T('S23',.05),2.1,4)
a=T('S24',.62); M(strings((48,55,60,64,67,72,76),2.4,1.,.25),a,.10); [M(horn(m,1.5),a,.11) for m in(60,64,67,72)]; [M(vibe(m,2.),a+.10*i,.10,.4*(-1)**i) for i,m in enumerate((72,76,79,84,88,91,96))]; M(taiko(1.,50,1.4),a,.35)
cut(T('S25',.18)); M(taiko(1.,60,.8),T('S25',.22),.28); M(low(38,1.7,1.,.4),T('S25',.3),.06)
x=X(1.5); M(low(36,1.7,1.,.5),T('S25',2.35),.09)
[M(harp(m,d_),T('S26',q),.30,.1) for q,d_,m in((.05,.45,76),(.52,.45,79),(1.0,.75,81),(1.8,.9,76))]; M(strings((57,60,64),2.8,1.,.5),T('S26',.1),.045)
M(uke((60,64,67,72)),T('S27',.12),.16); M(low(36,1.6,1.,.6),T('S27',1.0),.07); table(T('S27',2.45),2.35,4,0.,.36,1.05); cut(T('S28',.40))
sting(T('S28',.55),1.25); goldie(T('S28',.95),T('S28')+D['S28']-T('S28',.95),0.,1.)
# the end card
e=TOTAL; goldie(e,2.42,(TOTAL-T('S28',.95))/.40,1.); sting(e+2.45,1.5); cash(e+2.62,.42,0.)
# ---- together
def follow(a,att,rel):
    """how loud the voices are, seen a moment ahead, so the rest is already down when they speak"""
    k=441; n=len(a)//k+1; q=np.pad(np.abs(a).sum(1),(0,n*k-len(a))).reshape(n,k).max(1); q=np.array([q[i:i+att].max() for i in range(n)]); o=np.empty(n); y=0.
    for i,x in enumerate(q): y=max(x,y*np.exp(-1/rel)); o[i]=y
    return np.interp(np.arange(len(a))/k,np.arange(n),np.convolve(np.pad(o,3,'edge'),np.ones(7)/7,'valid'))
talk=np.clip(follow(vo,9,22)/.17,0,1)
def carve(b,d):
    """room for the words: everything else gets softer, most of all between 700 and 5000 Hz"""
    mid=np.stack([filt(b[:,c],700,5000) for c in(0,1)],1); return b-mid*(1-d*.55)*talk[:,None]-(b-mid)*(1-d)*talk[:,None]
mu=carve(mu*float(os.environ.get('MU','1.0')),.32); fx=carve(fx*float(os.environ.get('FX','1.0')),.26); out=vo+mu+fx
def limit(a,top):
    """turns peaks down without bending them"""
    k=44; n=len(a)//k+1; q=np.pad(np.abs(a).max(1),(0,n*k-len(a))).reshape(n,k).max(1); g=np.minimum(1,top/np.maximum(q,1e-9)); g=np.array([g[max(0,i-5):i+6].min() for i in range(n)]); o=np.empty(n); y=1.
    for i,x in enumerate(g): y=x if x<y else y+(x-y)*.012; o[i]=y
    o=np.convolve(np.pad(o,3,'edge'),np.ones(7)/7,'valid'); return a*np.interp(np.arange(len(a))/k,np.arange(n)+.5,o)[:,None]
pk=np.abs(out).max(); out=limit(out*float(os.environ.get('GAIN','1.16')),.84)
q=int(.25*SR); out[-q:]*=np.linspace(1,0,q)[:,None]
import wave
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes()); w.close()
r=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9); print('length',N/SR,'peak',pk)
for s in SHOTS:
    i,j=int(T(s['id'])*SR),int(E(s['id'])*SR); print(s['id'],'mix %.1f  voice %.1f  fx %.1f  music %.1f'%(r(out[i:j]),r(vo[i:j]),r(fx[i:j]),r(mu[i:j])))
