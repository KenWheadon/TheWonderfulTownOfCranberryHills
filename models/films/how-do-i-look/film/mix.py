"""mix.py OUT.wav : HOW DO I LOOK? soundtrack. Voices from vo/, every effect and all the music is made here, from nothing."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import FILM as SHOTS,START,TOTAL,IN,OUT
SR=44100; END=3.6; N=int((TOTAL+END)*SR); rng=np.random.default_rng(3); T=lambda s,t=0.:START[s]+max(0.,t-IN[s]); E=lambda s:START[s]+OUT[s]-IN[s]   # t is counted in the whole shot, before it was trimmed
inside=lambda s,q:IN[s]<=q<OUT[s]; pi=np.pi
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
LV=dict(w1=1.05,w3=1.25,w6=1.05,w9=1.1); SP=[]
for s in SHOTS:
    for n,t in s.get('vo',[]):
        a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03*abs(a).max()]**2))*.16; SP.append((T(s['id'],t),T(s['id'],t)+len(a)/SR)); put(vo,fade(room(a,.4,.05,300,4000),.004,.05),T(s['id'],t),LV.get(n,1.),{'h':.12}.get(n[0],0.))
# ---- effects
def tok(t,g=.4,f=520,pan=0.): d=.16; x=X(d); put(fx,fade(room(np.sin(2*pi*f*x)*np.exp(-x*55)+.5*np.sin(2*pi*f*2.7*x)*np.exp(-x*90)+.4*filt(noise(d),500,4000)*np.exp(-x*120),.4,.15),.0006,.03),t,g*.5,pan)
def ding(t,g=.4,f=2090,pan=.1): put(fx,fade(room(ring((f,f*2.74,f*5.3),1.8,3.2,[1,.5,.2]),1.2,.25),.0008,.3),t,g*.5,pan)
def shing(t,g=.3,d=.7,pan=.1): x=X(d); put(fx,fade(room(sum(np.sin(2*pi*f*x*(1+.012*x/d))*np.exp(-x*(5+i))/(1+.4*i) for i,f in enumerate((2950,4180,5630,7400)))+.5*filt(noise(d),3500,9000)*np.exp(-x*14),.8,.2),.02,.15),t,g*.3,pan)
def swish(t,g=.3,d=.16,pan=0.): x=X(d); put(fx,fade(filt(noise(d),1200,7000)*np.sin(pi*x/d)**2,.01,.02),t,g*.4,pan)
def slapw(t,g=.5,pan=0.,f=240):
    """something wet and flat arrives"""
    d=.22; x=X(d); put(fx,fade(room(filt(noise(d),250,3400)*np.exp(-x*42)+1.1*np.sin(2*pi*np.cumsum(f*np.exp(-x*17)+60)/SR)*np.exp(-x*24),.35,.12),.0008,.04),t,g*.5,pan)
def step(t,g=.3,pan=0.): d=.18; x=X(d); put(fx,fade(room(np.sin(2*pi*np.cumsum(90*np.exp(-x*9)+45)/SR)*np.exp(-x*28)+.35*filt(noise(d),250,1800)*np.exp(-x*60),.6,.2),.001,.04),t,g*.6,pan)
def hoof(t,g=.3,pan=.4): tok(t,g,760,pan); tok(t+.012,g*.6,1180,pan)
def keys(t,g=.2,pan=.4): [put(fx,fade(ring((3300+310*i,5200+420*i),.35,10),.001,.08),t+.055*i,g*(.85**i)*.35,pan) for i in range(5)]
def nut(t,g=.3,pan=0.): [tok(t+q,g*k,900+60*i,pan) for i,(q,k) in enumerate(((0,1.),(.21,.55),(.36,.35),(.45,.2)))]
def breath(t,g=.5,r=1.): d=.60/r; x=X(d); u=x/d; n_=noise(d); lay(fade((band(n_,900,350)*(1-u)+band(n_,1700,600)*u+.4*filt(n_,2500,7000))*u**1.3,.03,.04),t,g*.085)
def spew(t0,d,land=None,n=6,g=1.,pan=0.):
    """sandwich meat under pressure: air, flaps, and it arrives"""
    x=X(d+.15); w=filt(noise(d+.15),350,4200)*np.interp(x,[0,.05,d,d+.15],[0,1,.7,0])*(.65+.35*np.sin(2*pi*23*x)); put(fx,w/abs(w).max(),t0,.26*g,-pan); lo=band(noise(d+.15),170,70)*np.interp(x,[0,.04,d,d+.15],[0,1,.6,0]); put(fx,lo/abs(lo).max(),t0,.38*g,-pan); blorf(t0+.02,.12*g,-pan)
    for i in range(int(d*16)): slapw(t0+.05+i/16+rng.uniform(-.02,.02),.16*g*rng.uniform(.6,1.2),pan*(.5-i/(d*16)),rng.uniform(200,420))
    if land is not None: [slapw(land+d*i/n,g*rng.uniform(.38,.55),pan,rng.uniform(190,320)) for i in range(n)]
def poof(t,g=1.):
    d=1.3; x=X(d); n_=noise(d); lay(fade(room(filt(n_,60,420)*np.exp(-x*8)*2.2+filt(n_,400,5000)*(np.exp(-x*30)*1.2+.35*np.exp(-x*4))+1.2*np.sin(2*pi*np.cumsum(170*np.exp(-x*16)+45)/SR)*np.exp(-x*9),.9,.25),.002,.3),t,.21*g); [put(fx,fade(ring((1800*1.12**i,3300*1.12**i),.9,5),.001,.2),t+.05+.055*i,.055*g,.4*(-1)**i) for i in range(8)]
def quack(t,g=.3,pan=.4):
    d=.17; x=X(d); f=310*(1-.35*x/d); p=np.cumsum(f)/SR; s=2*(p%1)-1; put(fx,fade(room((band(s,1150,260)*1.3+band(s,2500,420)*.8+.2*band(s,500,150))*np.sin(pi*np.minimum(1,x/d*1.15))**.5,.4,.12),.008,.03),t,g,pan)
def rub(t,d,g=.2,r=5.): x=X(d); put(fx,fade(filt(noise(d),700,4500)*np.abs(np.sin(pi*r*x))**1.5,.02,.05),t,g*.35)

def under(a): return filt(a,40,420)
def cash(t,g=.42,pan=.2,wet=False):
    """the register: a bell and a drawer"""
    d=1.6; x=X(d); b=ring((2090,2090*2.74,2090*5.3),d,3.4,[1,.5,.2]); w=noise(.16)*np.exp(-X(.16)*26); w=filt(w,250,3200); b[int(.05*SR):int(.05*SR)+len(w)]+=.55*w; b=room(b,1.0,.2)
    if wet: b=filt(b,60,700)*2.2*(1+.5*np.sin(2*pi*9*np.arange(len(b))/SR))
    put(fx,fade(b,.0008,.3),t,g*.5,pan)
def squeak(t,g=.3,up=1): d=.17; x=X(d); f=(620+520*np.sin(pi*x/d*.8)**2*up)*(1+.02*np.sin(2*pi*60*x)); s_=2*((np.cumsum(f)/SR)%1)-1; put(fx,fade(room(band(s_,1500,900)+.3*band(s_,3000,900),.25,.12),.01,.03),t,g*.5,-.1)
def fwop(t,g=.5,pan=0.): d=.32; x=X(d); lay(fade(room(filt(noise(d),90,1500)*np.exp(-x*20)*1.6+np.sin(2*pi*np.cumsum(120*np.exp(-x*14)+60)/SR)*np.exp(-x*16)+.35*filt(noise(d),2500,8000)*np.exp(-x*70),.5,.18),.004,.06),t,g*.40,pan)
def patter(t,d,g=.12,n=24): [put(fx,fade(filt(noise(.07),300,1800)*np.exp(-X(.07)*70)+np.sin(2*pi*(170+90*rng.random())*X(.07))*np.exp(-X(.07)*60),.001,.02),t+d*rng.random(),g*rng.uniform(.5,1.),rng.uniform(-.4,.4)) for i in range(n)]
def drip(t,g=.2,pan=0.): d=.12; x=X(d); f=700+900*(x/d)**1.5+rng.uniform(-120,160); put(fx,fade(room(np.sin(2*pi*np.cumsum(f)/SR)*np.exp(-x*26),.6,.3),.002,.03),t,g*.5,pan)
def creak(t,d,g=.12): x=X(d); f=60+130*(x/d)**2; s_=np.sin(2*pi*np.cumsum(f*.5)/SR)>.92; put(fx,fade(room(filt(s_*rng.normal(size=len(x)),400,3000)*np.linspace(.3,1,len(x)),.4,.15),.05,.03),t,g)
def shrug(t,g=.1,pan=0.): rub(t,.35,g,1.,);
# the room: a quiet shop, a street behind glass
t=np.arange(N)/SR; put(fx,filt(noise(N/SR+.01)[:N],50,280)*(.8+.2*np.sin(2*pi*.13*t)),0,.010); i=int(TOTAL*SR); fx[i:]=0
def steps(sid,t0,t1,p,g=.22,pan=0.):
    q=t0
    while q<t1:
        if inside(sid,q): step(T(sid,q),g,pan); tok(T(sid,q+.01),g*.5,300,pan)
        q+=p
# ---- effects, shot by shot
for q in(.25,1.0,1.75,2.5,3.2): inside('S01',q) and tok(T('S01',q),.24,1250,.15+.1*q)
steps('S01',.45,3.9,.74,.26,.3); shing(T('S01',.05),.16)
breath(T('S02',4.0),1.)
spew(T('S03',.4),1.6,T('S03',.95),7,1.,-.1); [nut(T('S03',q),.16,.3) for q in(1.2,1.8)]; [slapw(T('S03',q),.45,.5) for q in(.95,1.15,1.35,1.5,1.7)]
cash(T('S04',2.3)); rub(T('S05',.02),.3,.12,1.)
rub(T('S06',.15),.4,.14,1.); squeak(T('S06',.70),.62); squeak(T('S06',1.25),.62,1.15); shrug(T('S06',1.75))
breath(T('S07',3.0),1.)
spew(T('S08',.0),.42,T('S08',.20),6,1.1,.1); slapw(T('S08',.32),1.1,.1,190); cash(T('S08',1.15),.40)
breath(T('S13',2.38),1.); spew(T('S13',2.5),.75,T('S13',2.72),9,1.1); cash(T('S14',2.25))
steps('S10',.35,3.9,.50,.30); steps('S16',.1,1.4,.50,.3,-.1); steps('S17',.1,1.4,.50,.36,-.1); steps('S22',.2,2.9,.59,.32)
for s_,q in(('S16',1.45),('S17',1.45),('S18',2.45)): spew(T(s_,q),.50,T(s_,q+.12),6,1.1)
for q in(.25,.55,.85): cash(T('S19',q),.34)
rub(T('S19',.35),.7,.24,11.); swish(T('S20',.25),.4,.22); shing(T('S21',.02),.18); squeak(T('S21',1.30),.2,.4)
swish(T('S23',1.12),.6,.4); impact(T('S23',1.60),.24); flop(T('S23',1.62),.16); impact(T('S23',1.80),.15); [nut(T('S23',2.0),.18,.3)]
rub(T('S24',.1),.6,.16,2.); creak(T('S25',1.0),3.0,.34); rub(T('S25',1.6),.5,.20,3.); squeak(T('S25',2.35),.25,.6)
t4=T('S25',4.05); impact(t4,.20); spew(t4,.6,t4+.12,12,1.3); fwop(t4-.01,.5); patter(t4+.3,.6,.12)
[slapw(T('S26',q),.30,.3*(-1)**i,330) for i,q in enumerate((.15,.55))]; [put(fx,fade(filt(noise(.14),300,2600)*np.sin(pi*X(.14)/.14),.01,.03),T('S26',.5+.27*i),.13,.1) for i in range(6)]
for q in(1.0,1.27,1.54): cash(T('S26',q),.34)
[(step(T('S27',.26+.62*i),.55),rub(T('S27',.26+.62*i),.3,.10,2.)) for i in range(2,6) if .25+.62*i<OUT['S27']-.1]
breath(T('S28',1.52),1.); fwop(T('S28',1.25),.62,.1); spew(T('S28',1.9),.75,None); patter(T('S28',2.05),.9,.30,34); [slapw(T('S28',q),.25,0,320) for q in(2.7,2.9,3.1)]
[tok(T('S30',q),.07,2300+200*i,(-1)**i*.3) for i,q in enumerate((.6,.9,1.05,1.3,1.42,1.6,1.75,2.0,2.3,2.6,2.9))]
[rub(T('S31',.5+.25*i),.22,.14,3.) for i in range(7)]; [drip(T('S31',q),.22) for q in(1.3,1.9,2.3)]
[put(fx,fade(filt(noise(.16),900,5000)*np.sin(pi*X(.16)/.16)**2,.01,.03),T('S32',q),.10,-.2) for q in(.12,.34)]
# one tear, and what it does
d=T('S33',1.72)-T('S33'); x=X(d); f=130+260*(x/d)**2; put(fx,fade(room(np.sin(2*pi*np.cumsum(f*(1+.03*np.sin(2*pi*7*x)))/SR)*(x/d)**1.2,.6,.2),.1,.02),T('S33'),.13)
t0=T('S33',1.69); impact(t0,.34); d=T('S35')-t0+.5; x=X(d); w=filt(noise(d),45,1500)*np.interp(x,[0,.05,.6,d-1.0,d],[.2,1,.9,.6,0])*(.8+.2*np.sin(2*pi*.9*x))+.5*filt(noise(d),1500,7000)*np.interp(x,[0,.08,1.2,d-.8,d],[0,1,.45,.2,0]); w/=np.percentile(np.abs(w),99.5); put(fx,w,t0,.42)
[slapw(t0+.02+.05*i,.6,.3*(-1)**i,130+20*i) for i in range(6)]; swish(T('S34',.5),.7,.5,-.2); [drip(T('S34',.2+.2*i),.2,rng.uniform(-.5,.5)) for i in range(10)]
[drip(T('S35',q),.34*k,p) for q,k,p in((.15,1.,-.3),(.50,.8,.3),(.78,.6,0),(1.75,.4,.4),(2.9,.35,-.4),)]; rub(T('S35',3.7),.4,.12,2.)
rub(T('S36',.05),.4,.14,2.); [drip(T('S36',q),.25,p) for q,p in((.4,.3),(1.3,-.3))]; breath(T('S36',1.74),1.15)
spew(T('S37',.10),.50,T('S37',.24),9,1.25,-.1); [slapw(T('S37',q),.9-.15*i,-.2,170+40*i) for i,q in enumerate((.26,.36,.47))]; slapw(T('S37',.34),.55,.3,420); [nut(T('S37',q),.16,-.2) for q in(.75,.95)]; [drip(T('S37',q),.32,p) for q,p in((1.05,.3),(1.55,-.3),(2.2,.1))]; squeak(T('S37',1.80),.30,.8)
[drip(T('S38',q),.24,p) for q,p in((.12,.2),(2.08,-.3))]; cash(T('S38',2.20),.62,.2)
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
B=.5                                     # one beat: 120 to the minute
CH=((45,(57,60,64,67)),(50,(57,60,62,65)),(43,(55,59,62,65)),(48,(55,59,60,64)))     # Am7 Dm7 G7 Cmaj7
TUNE=((0,.5,76),(.75,.25,74),(1.0,.5,72),(1.75,.25,72),(2.,.5,74),(2.5,.5,76),(3.,.75,69),(4.,.5,77),(4.75,.25,76),(5.,.5,74),(5.75,.25,74),(6.,.5,76),(6.5,.5,77),(7.,.9,79))
def runway(t,d,at=0.,up=0,g=1.,tune_=1,b=B,full=1):
    """strut music from beat number `at`, d seconds of it, cut dead at the end"""
    n=int(d*SR); L=np.zeros((n+SR*3,2))
    def m_(a,q,g_=1.,p=0.):
        i=int(q*SR)
        if i<0 or i>=n: return
        a=a[:len(L)-i]; L[i:i+len(a),0]+=a*g_*(1-max(0,p)); L[i:i+len(a),1]+=a*g_*(1+min(0,p))
    k0=int(np.floor(at)); 
    for k in range(k0,int(at+d/b)+2):
        q=(k-at)*b; root,ch=CH[(k//4)%4]
        m_(kick(),q,.50); m_(hat(1,1),q+b*.5,.17,.2); m_(hat(),q+b*.25,.10,-.2); m_(hat(),q+b*.75,.10,-.2)
        if k%2: m_(clap(),q,.38)
        for h_,o,l in((0,0,.22),(.5,12,.2),(.75,0,.12)): m_(bass(root+up+o-(12 if root>47 else 0),l*b*2),q+b*h_,.21)
        if full:
            if k%4 in(0,2): m_(stab([c+up for c in ch],.35),q+b*(.5 if k%4==2 else 0),.20,.15)
            if k%4==1: m_(stab([c+up for c in ch],.30),q+b*.75,.18,-.15)
    if tune_:
        for bar in range(int(at//8),int((at+d/b)//8)+1):
            for q0,l,m0 in TUNE: m_(lead(m0+up,l*b*1.0),(bar*8+q0-at)*b,.15,-.05)
    L=L[:n]; k=int(.012*SR); L[-k:]*=np.linspace(1,0,k)[:,None]; i=int(t*SR); mu[i:i+n]+=L[:len(mu)-i]*g*.62
def cut(t):
    i=int(t*SR); k=int(.012*SR); mu[i-k:i]*=np.linspace(1,0,k)[:,None]; mu[i:]=0
def tune(t,L,g=.19,k=1.):
    for q,d,m in L: M(reed(m,d*k),t+q*k,g,.0)
def out_(a,b):
    """the music goes away between a and b"""
    i,j=int(a*SR),int(b*SR); mu[i:j]*=np.linspace(1,0,j-i)[:,None]; mu[j:]=0
# S01 a quiet shop: a small waltz for vibraphone
w=.44; a=T('S01',.1)
for i,(r_,c_) in enumerate(((48,(64,67)),(45,(60,64)),(50,(65,69)),(43,(62,65)),(48,(64,67)),(45,(60,64)))):
    q=a+3*w*i
    if q<T('S02',3.4): M(pizz(r_),q,.20,-.2); [M(pizz(m),q+w*k,.12,.2) for k in(1,2) for m in c_]
for q,m in((0,79),(2,76),(3,72),(5,76),(6,77),(7,81),(8,77),(9,74),(11,71)): M(vibe(m),a+w*q,.13,.1)
tune(T('S02',.35),((0,.30,60),(.32,.30,64),(.64,.62,67),(1.35,.22,65),(1.60,.5,64),(2.2,.22,62),(2.45,.75,60)),.18,.80); cut(T('S02',3.55))
M(low(38,1.4,1.,.5),T('S02',3.0),.05)
M(taiko(1.,50,1.4),T('S03',.40),.55); M(strings((50,51,57),2.6,1.,.1,1.),T('S03',.4),.06)
M(pizz(48),T('S05',.10),.22); M(pizz(55),T('S05',1.6),.16)
[M(pizz(m),T('S06',q),.18,p) for q,m,p in((.05,48,-.2),(.40,51,.2),(3.5,55,.1),(3.8,48,-.1))]
tune(T('S07',.30),((0,.22,67),(.24,.22,69),(.48,.60,72),(1.15,.22,71),(1.4,.22,69),(1.65,.8,67)),.18,.80); M(strings((55,60,64),2.4,1.,.5),T('S07',.2),.045); cut(T('S07',2.62)); M(low(38,.75,1.,.4),T('S07',2.62),.06)
M(taiko(1.,52,.9),T('S08',.02),.5)
M(pizz(48),T('S09',.2),.2); M(strings((57,60,64),1.0,1.,.9,1.),T('S09',1.95),.05); [M(clap(),T('S09',2.0+.25*i),.25+.09*i) for i in range(2)]
# S10 to S13: the runway
t0=T('S10'); runway(t0,T('S12')-t0,3.,0,1.)
t1=T('S12'); runway(t1,T('S13')-t1,3+(t1-t0)/B,0,.34,0,B,0); M(strings((57,64,69,72,76),2.9,1.,.5),t1+.05,.085); [M(vibe(m,2.),t1+.25+.12*i,.07,.4*(-1)**i) for i,m in enumerate((76,81,84,88,93,88,84))]
t2=T('S13'); runway(t2,T('S13',2.02)-t2,3+(t2-t0)/B,0,.62,0,B,1); M(low(38,.5,1.,.2),T('S13',2.02),.05); M(taiko(1.,50,1.2),T('S13',2.5),.55)
M(reed(57,.7),T('S14',.1),.10); M(reed(56,.6),T('S14',2.0),0.)
# the montage, a step higher every time
M(taiko(1.,50,.9),T('S16',1.45),.5); runway(T('S16'),T('S16',1.42)-T('S16'),1.,2,1.); M(taiko(1.,50,.9),T('S17',1.45),.5); runway(T('S17'),T('S17',1.42)-T('S17'),5.,4,1.); M(taiko(1.,50,.9),T('S18',2.45),.5); runway(T('S18'),T('S18',1.95)-T('S18'),10.,7,1.); M(strings((52,53),.55,1.,.3,1.),T('S18',1.95),.05)
[M(pizz(m),T('S20',q),.18,p) for q,m,p in((.05,48,-.2),(.30,52,.2),(.55,55,0))]; M(vibe(84,1.8),T('S20',.6),.16)
# S21 the band puts on a turtleneck too
i0=int(T('S21')*SR); runway(T('S21'),E('S21')-T('S21')-.02,1.,0,1.3); i1=int(T('S22')*SR); z_=mu[i0:i1].copy(); mu[i0:i1]=np.stack([filt(z_[:,c],30,330) for c in(0,1)],1)*.95
t3=T('S22'); runway(t3,T('S23',1.08)-t3,10.,0,1.)
M(koto(74,2.0),T('S24',.72),.12); M(koto(67,2.0),T('S24',2.5),.10)
d=3.0; M(strings((50,51,56,57),d,1.,2.6,1.),T('S25',1.05),.085); x=X(d); M(fade(np.sin(2*pi*np.cumsum(110*2**(1.6*x/d))/SR)*(x/d)**1.5,.2,.01),T('S25',1.05),.05); cut(T('S25',4.04)); M(taiko(1.2,46,1.6),T('S25',4.05),.60)
# S27 heroes, slowly
a=T('S27'); [M(taiko(1.1,50,1.3),a+.62*2*i,.50) for i in range(3)]; [M(clap(),a+.62*(2*i+1),.26) for i in range(3)]
for q,ms in((0,(45,57,60,64)),(1.24,(41,57,60,65)),(2.48,(43,55,59,62))): M(low(ms[0],1.4,1.,.1),a+q,.10); M(strings(ms[1:],1.5,1.,.12),a+q,.075)
for q,d_,m in((0,.9,69),(.93,.28,72),(1.24,.9,77),(2.17,.28,76),(2.48,1.3,74)): M(twang(m-12,1.6),a+q,.22,-.1); M(lead(m,d_),a+q,.07,.1)
out_(T('S28')-.05,T('S28')+.25); M(low(38,1.2,1.,.5),T('S28',.15),.05); M(strings((57,58),1.6,1.,1.2,1.),T('S28',.3),.05); M(taiko(1.,60,.8),T('S28',1.25),.35)
# S29 no stains
a=T('S29',.55); M(strings((48,60,64,67,72,76),3.3,1.,.5),a,.085); [M(vibe(m,2.2),a+1.0+.13*i,.09,.4*(-1)**i) for i,m in enumerate((72,76,79,84,88,91,96,91,88,84,79,76))]
out_(T('S29',3.15),T('S30',.7))
[M(vibe(m,1.8),T('S30',.35+.33*i),.10,.3*(-1)**i) for i,m in enumerate((96,93,90,87))]; M(strings((62,63),1.7,1.,1.,1.),T('S30',2.0),.05)
M(low(36,2.6,1.,1.5),T('S31',.1),.10); M(strings((60,61,66),2.3,1.,2.,1.),T('S31',.3),.06)
tune(T('S32',.35),((0,.4,64),(.45,.4,67),(.9,.75,72),(1.75,.22,71),(2.0,.7,69)),.15); M(strings((53,57,60,64),2.7,1.,.6),T('S32',.15),.055)
M(strings((55,56,61,62),1.2,1.,1.0,1.),T('S33',.05),.055); cut(T('S33',1.68)); M(taiko(1.3,42,2.0),T('S33',1.69),.75)
# S34 the snail, surfing
b=.36; a=T('S33',1.75); e=T('S35'); n=int((e-a)/(b/2))
rf=(40,40,40,40,43,43,45,45,40,40,40,40,47,45,43,41)
for i in range(n): m=rf[i%16]+12; M(twang(m,.32)*(1 if i%2==0 else .75),a+i*b/2,.17+.13*min(1,i/8),-.2)
for i in range(int((e-a)/b)): M(kick(),a+i*b,.38); M(clap(),a+i*b+b/2,.20)
for q,d_,m in((0,.5,76),(.54,.3,79),(.9,.5,81),(1.44,.8,76)): M(twang(m,1.2),T('S34',.25)+q,.26,.15)
cut(T('S35',.05))
a=T('S35',3.20); M(strings((48,55,60,64,67),3.2,1.,.9),a,.085); tune(T('S36',.05),((0,.20,67),(.22,.20,69),(.44,.50,72),(.98,.18,74),(1.18,.45,76)),.17); cut(T('S36',1.72))   # he is so happy
M(taiko(1.,50,1.2),T('S37',.12),.55); M(pizz(48),T('S37',1.30),.13); M(pizz(55),T('S38',.10),.12)
# the end card
e=TOTAL+.05; runway(e,2.0,4.,0,.9); M(stab((57,60,64,67,69),.7),e+2.0,.36); M(kick(),e+2.0,.5); M(bass(33,.8),e+2.0,.25); cash(e+2.55,.40,0.)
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
mu=carve(mu*float(os.environ.get('MU','1.0')),.30); fx=carve(fx*float(os.environ.get('FX','1.0')),.26); out=vo+mu+fx
def limit(a,top):
    """turns peaks down without bending them"""
    k=44; n=len(a)//k+1; q=np.pad(np.abs(a).max(1),(0,n*k-len(a))).reshape(n,k).max(1); g=np.minimum(1,top/np.maximum(q,1e-9)); g=np.array([g[max(0,i-5):i+6].min() for i in range(n)]); o=np.empty(n); y=1.
    for i,x in enumerate(g): y=x if x<y else y+(x-y)*.012; o[i]=y
    o=np.convolve(np.pad(o,3,'edge'),np.ones(7)/7,'valid'); return a*np.interp(np.arange(len(a))/k,np.arange(n)+.5,o)[:,None]
pk=np.abs(out).max(); out=limit(out*float(os.environ.get('GAIN','1.32')),.84)
q=int(.25*SR); out[-q:]*=np.linspace(1,0,q)[:,None]
import wave
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes()); w.close()
r=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9); print('length',N/SR,'peak',pk)
for s in SHOTS:
    i,j=int(T(s['id'])*SR),int(E(s['id'])*SR); print(s['id'],'mix %.1f  voice %.1f  fx %.1f  music %.1f'%(r(out[i:j]),r(vo[i:j]),r(fx[i:j]),r(mu[i:j])))
