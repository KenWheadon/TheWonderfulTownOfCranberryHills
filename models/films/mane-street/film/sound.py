"""Builds the soundtrack from scratch (all sounds are synthesised), timed from the shot list."""
import bpy, numpy as np, wave, sys
from shots import SHOTS
from scipy.signal import butter, sosfilt, fftconvolve
SR=48000; FPS=24; rng=np.random.default_rng(7)
T0={}; t=0
for s in SHOTS: T0[s['id']]=t; t+=round(s['s']*FPS)/FPS
TAIL=3.2; LEN=t+TAIL; N=int(LEN*SR); mix={k:np.zeros((N,2)) for k in('amb','fx','mus')}
def bp(x,lo,hi,o=2): 
    return sosfilt(butter(o,[lo/(SR/2),min(.99,hi/(SR/2))],'band',output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f/(SR/2),output='sos'),x)
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-np.maximum(0,t-a)/d)
def put(bus,at,x,g=1,pan=0):
    i=int(at*SR); 
    if i<0: x=x[-i:]; i=0
    n=min(len(x),N-i)
    if n>0: mix[bus][i:i+n,0]+=x[:n]*g*np.sqrt((1-pan)/2)*1.41; mix[bus][i:i+n,1]+=x[:n]*g*np.sqrt((1+pan)/2)*1.41
noise=lambda s:rng.normal(0,1,int(s*SR))
# ---- ambience: far traffic, air, birds
for ch in(0,1): mix['amb'][:,ch]=lp(rng.normal(0,1,N),240)*.10+bp(rng.normal(0,1,N),900,5000)*.006
for _ in range(16):
    at=rng.uniform(0,T0['S08']); f=rng.uniform(2800,4600); pan=rng.uniform(-.8,.8)
    for k in range(rng.integers(2,5)):
        n=int(.09*SR); q=np.arange(n)/SR; put('amb',at+k*.14,np.sin(2*np.pi*(f*q+rng.uniform(-6000,6000)*q*q))*np.hanning(n),.010,pan)
# ---- effects
def step(g=1): x=lp(noise(.12),700)*env(int(.12*SR),.002,.022)*2.2+bp(noise(.12),1500,5000)*env(int(.12*SR),.004,.03)*.25; return x*g
def hoof(g=1):
    n=int(.16*SR); q=np.arange(n)/SR; f=rng.uniform(.9,1.1); return g*(np.sin(2*np.pi*185*f*q)*np.exp(-q/.028)*.9+np.sin(2*np.pi*620*f*q)*np.exp(-q/.012)*.55+np.sin(2*np.pi*1350*f*q)*np.exp(-q/.006)*.35+bp(noise(.16),800,4000)*np.exp(-q/.010)*.4)
def metal(d=.5,seed=None,base=900):
    r=np.random.default_rng(seed); n=int(d*SR); q=np.arange(n)/SR; x=np.zeros(n)
    for f in base*np.array([1,1.47,2.09,2.56,3.39,4.1,5.43,6.8]): x+=np.sin(2*np.pi*f*r.uniform(.96,1.04)*q+r.uniform(0,6))*np.exp(-q/r.uniform(.03,.16))*r.uniform(.3,1)
    return x/4+bp(noise(d),2000,8000)*np.exp(-q/.02)*.3
def rattle(at,dur,g,speed=1.):
    n=int(dur*SR); q=np.arange(n)/SR; w=lp(rng.normal(0,1,n),30)*6; roll=bp(rng.normal(0,1,n),180,900)*.5*(1+.4*np.sin(2*np.pi*7*speed*q)); f=np.minimum(1,np.minimum(q/.15,(dur-q)/.15)); put('fx',at,roll*f*(1+.3*np.clip(w,-1,1)),g)
    for a in np.sort(rng.uniform(0,dur-.1,int(dur*17*speed))): put('fx',at+a,metal(.10,None,rng.uniform(1500,2700)),g*rng.uniform(.05,.35),rng.uniform(-.2,.2))
s6=T0['S06']; rattle(s6,4.5,.16)
for k in range(9): put('fx',s6+.02+k*.52,step(),.30)
s7=T0['S07']; rattle(s7,1.4,.20); rattle(s7+1.35,.9,.24,1.5)
for k in range(4): put('fx',s7+k*.54,step(),.28)
for k in range(5): put('fx',s7+2.25+k*.045,metal(.7,k,650+k*90),.55*(.8**k),.1)
put('fx',s7+2.25,lp(noise(.3),180)*env(int(.3*SR),.002,.07),1.3)
put('fx',T0['S01']+.7,metal(.18,3,1900),.07); put('fx',T0['S02']+1.5,metal(.15,4,2100),.05)
# rumble, doors
def rumble(at,d,g0,g1): n=int(d*SR); q=np.linspace(0,1,n); put('fx',at,lp(rng.normal(0,1,n),75,3)*(g0+(g1-g0)*q)*(1+.5*np.sin(2*np.pi*9*np.arange(n)/SR)),1.9)
rumble(T0['S08']+2.1,1.5,0,.9); rumble(T0['S09'],2.35,.9,1.8)
n=int(.8*SR); q=np.arange(n)/SR; put('fx',T0['S09']+.22,bp(rng.normal(0,1,n),400,2600)*np.sin(np.pi*q/.8)**2,.30); put('fx',T0['S09']+.2,metal(.12,8,700),.10); put('fx',T0['S09']+.95,step(),.35)
for k,f in enumerate((1318,1047)): # door chime
    n=int(.9*SR); q=np.arange(n)/SR; put('fx',T0['S09']+.35+k*.26,np.sin(2*np.pi*f*q)*np.exp(-q/.25),.10)
BEATS=(0,.17,.36,.52)
def gallop(at,d,vol,per=.5,pan=lambda t:0,off=0):
    t=off
    while t<d:
        for b in BEATS:
            if t+b*per<d: put('fx',at+t+b*per,hoof(),vol(t+b*per)*rng.uniform(.75,1.05),pan(t))
        t+=per
gallop(T0['S09'],3.0,lambda t:.75*np.clip(1/(1+abs(26.5-8.6*t-3.4)/3.2),.08,1),pan=lambda t:np.clip((t-1.9)*-.9,-.8,0))
gallop(T0['S10'],2.0,lambda t:.16+.10*t); 
# slow motion: long, low, spaced-out hoofbeats
for k in range(int(3/.30)):
    x=hoof(); x=np.interp(np.arange(0,len(x),.45),np.arange(len(x)),x); put('fx',T0['S11']+.05+k*.30,x+lp(noise(len(x)/SR+.001)[:len(x)],120)*env(len(x),.004,.08)*1.6,.62)
n=int(3*SR); q=np.arange(n)/SR; put('fx',T0['S11'],bp(rng.normal(0,1,n),200,1100)*(.5+.5*np.sin(2*np.pi*q/1.19))**2*np.minimum(1,np.minimum(q/.2,(3-q)/.2)),.16)
gallop(T0['S12'],1.25,lambda t:.25+.45*min(1,t)); 
for a in(1.33,1.45,1.62,1.85): put('fx',T0['S12']+a,hoof(),.42)
def snort(d=.55): n=int(d*SR); q=np.arange(n)/SR; return bp(rng.normal(0,1,n),350,2600)*(1+.8*np.sign(np.sin(2*np.pi*27*q)))*np.minimum(1,q/.03)*np.exp(-np.maximum(0,q-.12)/.13)
put('fx',T0['S12']+2.15,snort(),.26,-.3); put('fx',T0['S15']+1.45,snort(.7),.28,-.3); put('fx',T0['S15']+3.33,hoof(),.55,-.3)
s13=T0['S13']; n=int(.22*SR); put('fx',s13+1.25,bp(rng.normal(0,1,n),2500,9000)*np.abs(np.sin(np.linspace(0,28,n)))*np.hanning(n),.22,.1)
def bell(f,d=1.2): n=int(d*SR); q=np.arange(n)/SR; return sum(a*np.sin(2*np.pi*f*r*q)*np.exp(-q/(d*.28/r**.5)) for r,a in((1,1),(2.0,.5),(2.76,.35),(5.4,.2)))
put('fx',s13+1.42,metal(.09,2,1300),.35); put('fx',s13+1.52,bell(2093),.17,.1); put('fx',s13+1.58,bell(2637),.14,.1)
# ---- music: plucked strings, then a pad that opens up when the unicorn appears
def hz(m): return 440*2**((m-69)/12)
def pluck(m,d=1.3,b=.5):
    f=hz(m); P=int(SR/f); buf=lp(rng.uniform(-1,1,P),5200*b+900); n=int(d*SR); out=np.empty(n); k=0
    while k<n:
        e=min(P,n-k); out[k:k+e]=buf[:e]; buf=.4985*(buf+np.roll(buf,1)); k+=P
    return 3.0*out*env(n,.001,d*.5)
def pad(ms,d,bright=1400):
    n=int(d*SR); q=np.arange(n)/SR; x=np.zeros(n)
    for m in ms:
        for det in(-.06,0,.07):
            f=hz(m+det); x+=sum(np.sin(2*np.pi*f*h*q+rng.uniform(0,6)+.25*np.sin(2*np.pi*5.1*q))/h**1.3 for h in range(1,7) if f*h<7000)
    return .6*lp(x,bright)/len(ms)*np.minimum(1,np.minimum(q/.25,(d-q)/.5))
beat=.42; C=[60,64,67,72]; Am=[57,60,64,69]; Fm=[53,57,60,65]; G=[55,59,62,67]
def tune(a,b,prog,g):
    k=0;t=a
    while t<b-.05:
        ch=prog[(k//4)%len(prog)]; put('mus',t,pluck(ch[0]-12,1.0,.3),g*1.1 if k%4==0 else 0,-.1)
        put('mus',t,pluck(ch[(1,3,2,3)[k%4]],.8),g,.2)
        if k%4==2: put('mus',t+beat/2,pluck(ch[2]+12,.6),g*.6,.35)
        t+=beat;k+=1
tune(.6,T0['S05']-.1,[C,Am,Fm,G],.26)
for k,m in enumerate((67,66,67,66,67)): put('mus',T0['S05']+.3+k*.46,pluck(m,.7,.3),.24)   # the choice: hesitating
put('mus',T0['S05']+2.95,pluck(72,1.5),.30); put('mus',T0['S05']+2.95,pluck(60,1.5,.4),.30); put('mus',T0['S05']+2.95,pluck(64,1.5),.24)
tune(T0['S06'],T0['S07']+2.2,[C,Fm,Am,G,C],.30)
for k,m in enumerate((72,76,79)): put('mus',T0['S08']+.45+k*.13,pluck(m,1.4),.26,.1)
put('mus',T0['S09']+.2,pad([48,55,60],2.0,700),.10)
hero=[([48,60,64,67,72],T0['S09']+1.72,T0['S10']+.05),([45,57,60,64,69],T0['S10'],T0['S11']+.05),([53,60,65,69,77],T0['S11'],T0['S11']+1.6),([55,62,67,71,79],T0['S11']+1.5,T0['S12']+.05),([48,60,67,72,76],T0['S12'],T0['S12']+2.4)]
for ms,a,b in hero:
    put('mus',a,pad(ms,b-a+.45,2600),.30,-.1); n=int(.9*SR); q=np.arange(n)/SR; put('mus',a,np.sin(2*np.pi*(62*q-20*q*q))*np.exp(-q/.22),.5)
for k in range(30):  # sparkle
    put('mus',T0['S11']+.1+k*.095,bell(hz(rng.choice([84,86,88,91,93,96])),.5),.016,rng.uniform(-.8,.8))
s14=T0['S14']; tune(s14+.2,s14+3.0,[Fm,G],.24)
s15=T0['S15']; tune(s15,s15+3.3,[C,Fm],.28); put('mus',s15,pad([48,55,64,67],3.6,1200),.13)
for k,m in enumerate((60,64,67,72,76,84)): put('mus',s15+3.40+k*.06,pluck(m,3.0,.7),.26,-.3+k*.12)
put('mus',s15+3.40,pad([48,60,64,67,72],3.6,1800),.16)
# ---- room and master
ir=rng.normal(0,1,int(1.3*SR))*np.exp(-np.arange(int(1.3*SR))/SR/.26); ir=lp(ir,4500); ir/=np.sqrt((ir**2).sum())
def wet(x,w): return np.stack([x[:,c]+w*fftconvolve(x[:,c],ir)[:N] for c in(0,1)],1)
out=mix['amb']+wet(mix['fx'],.10)+wet(mix['mus'],.22)*.8
for b in mix: print(b,'peak',np.abs(mix[b]).max().round(2),'rms',np.sqrt((mix[b]**2).mean()).round(3))
out*=.95/np.percentile(np.abs(out),99.95); out=np.tanh(out*.9)/np.tanh(.9)*.92
f=np.ones(N); k=int(1.4*SR); f[-k:]=np.linspace(1,0,k)**1.5; out*=f[:,None]
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close(); print(T0,LEN)
