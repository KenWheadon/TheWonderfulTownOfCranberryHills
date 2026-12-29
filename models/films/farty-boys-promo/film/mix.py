"""mix.py OUT.wav : soundtrack of the FARTY BOYS promo. The band of the bonus video, 120 beats a minute, C major. The tuba part is not a tuba."""
import sys; from sound import *; import sound as Z
from shots import ID
from scipy.signal import resample_poly
B=.5; bus=lambda:np.zeros((N,2)); drums,low_,keys=bus(),bus(),bus() 
S1=lambda name,t=0:START[ID[name]]+t
# ---- instruments
def drum_(f0,f1,k,d,nzq=0.,lo=800,hi=9000): x=X(d); return fade((np.sin(2*np.pi*np.cumsum(f0*np.exp(-x*k)+f1)/SR)+nzq*nz(noise(d,lo,hi))*np.exp(-x*k*.8))*np.exp(-x*8/d*.8),.001,.02)
KICK=np.tanh(drum_(170,46,30,.34)*1.8+.25*nz(noise(.34,1500,6000))*np.exp(-X(.34)*200)); c_=X(.24); CLAP=fade(filt(sum(np.where(c_>=d,1,0)*rng.normal(size=len(c_))*np.exp(-np.maximum(0,c_-d)*q) for d,q in((0,220),(.011,220),(.022,24))),900,7500),.0005,.03); CLAP=nz(CLAP)
SNARE=nz(nz(noise(.22,900,9000))*np.exp(-X(.22)*19)+.6*np.sin(2*np.pi*195*X(.22))*np.exp(-X(.22)*22)); HAT=nz(noise(.05,6500,15000))*np.exp(-X(.05)*75); OPEN=fade(nz(noise(.20,6000,15000))*np.exp(-X(.20)*13),.001,.03); CRASH=nz(noise(1.7,3200,14000)*np.exp(-X(1.7)*2.6)); STICK=fade(nz(np.sin(2*np.pi*2450*X(.06))+.6*np.sin(2*np.pi*3700*X(.06)))*np.exp(-X(.06)*95),.0003,.01)
COW=fade((np.sign(np.sin(2*np.pi*562*X(.20)))+np.sign(np.sin(2*np.pi*845*X(.20))))*np.exp(-X(.20)*17),.001,.03); COW=nz(band(COW,900,900))
def tom(f): return drum_(f*.8,f*.6,14,.30)
def parp(m,d,r=26.,end=-1.5,seed=0,airy=.12):
    """a note from the lower brass section, in a manner of speaking: a buzz that flaps, bends down at the end and is a little out of breath"""
    q=np.random.default_rng(seed); x=X(d); n=len(x); f=hz(m)*2**((.8*np.exp(-x*30)+end*np.clip((x/d-.65)/.35,0,1)**1.5+.12*np.convolve(q.normal(size=n//400+3),np.ones(3)/3,'same')[np.minimum(np.arange(n)//400,n//400+2)])/12); p=np.cumsum(f)/SR; saw=2*(p%1)-1; sq=np.sign(np.sin(2*np.pi*p)-.35)
    fl=r*(1+.25*np.sin(2*np.pi*3.1*x+seed)-.35*x/d); flap=.5+.5*np.clip(1.6*np.sin(2*np.pi*np.cumsum(fl)/SR)+.5,-1,1); a=filt(np.tanh((saw+.6*sq)*1.6)*(.30+.70*flap),70,2300); a=nz(a)+.5*nz(band(a,420,160))+airy*nz(noise(d,500,4000))*flap+.55*np.sin(2*np.pi*p)
    return fade(nz(a)*(1-.35*x/d),.006,.05)
def stab(ms,d=.16):
    x=X(d); o=0
    for m in ms:
        for c in(-.07,.07): p=hz(m+c)*x; o=o+(2*(p%1)-1)
    return fade(nz(filt(o,220,4200))*np.exp(-x*7),.003,.04)
def lead(m,d,m0=None): x=X(d); b=m+((m0 or m)-m)*np.exp(-x*30)+.22*np.clip((x-.18)/.15,0,1)*np.sin(2*np.pi*5.8*x); p=np.cumsum(hz(b))/SR; return fade(nz(filt((2*(p%1)-1)+.8*np.sign(np.sin(2*np.pi*p*1.003)),260,5200)),.008,.06)
# ---- eight bars
CHORDS=[(36,(60,64,67)),(33,(57,60,64)),(41,(57,60,65)),(43,(59,62,67)),(33,(57,60,64)),(41,(57,60,65)),(43,(59,62,67)),(43,(59,62,65))]
RIFF=((0,.42,0),(.75,.20,0),(1.5,.40,0),(2.5,.22,7),(3.,.30,12),(3.5,.22,7))
def groove(t0,bars,first=0,k=1.,parts='kchbsw',fill=True):
    for i in range(bars):
        t=t0+i*4*B; root,ch=CHORDS[(first+i)%8]
        for b in range(4):
            if 'k' in parts: put(drums,KICK,t+b*B,.95*k)
            if 'c' in parts and b%2: put(drums,CLAP,t+b*B,.50*k,.08); put(drums,SNARE,t+b*B,.42*k,-.05)
            if 'h' in parts: put(drums,HAT,t+b*B,.13*k,.3); put(drums,HAT,t+(b+.25)*B,.07*k,.3); put(drums,OPEN,t+(b+.5)*B,.20*k,.3); put(drums,HAT,t+(b+.75)*B,.08*k,.3)
            if 's' in parts: put(keys,stab(ch),t+(b+.5)*B,.22*k,-.25 if b%2 else .25)
            if 'w' in parts and b in(0,3): put(drums,COW,t+(b+(.5 if b==3 else 0))*B,.11*k,-.4)
        if 'b' in parts:
            for j,(b,d,u) in enumerate(RIFF): r=root if root>=36 else root; put(low_,parp(r+(u if r+u<53 else 0),d,24+4*(j%3),seed=i*7+j),t+b*B,.42*k,0)
    if 'k' in parts: put(drums,CRASH,t0,.30*k,-.2)
    if fill: [put(drums,tom(f),t0+bars*4*B-B*(1-.25*q),.40*k,-.3+.2*q) for q,f in enumerate((210,170,130,100))]

A,Bb,C_,D,E_=(START[f'S0{i}'] for i in range(1,6))
def tune(t,L,g=.13):
    for b,m,d in L: put(keys,lead(m,d*B+.05,m-1),t+b*B,g,.3)
# ---- on the street: two bars, one of them in the air
groove(A,2,0,1.); tune(A,((2.75,72,.2),(3.,76,.3),(3.5,79,.4))); tune(Bb,((2.6,72,.3),(3.,76,.3),(3.5,79,.4)))
# ---- a breath in, a fart, and up
x=X(.27); put(fx,fade(nz(noise(.27,200,1800))*(x/.27)**2,.02,.01),C_,.35); t0=C_+.27
big=parp(33,1.15,17,end=9,seed=11,airy=.35)*np.linspace(1,.35,int(1.15*SR)); put(fx,big,t0,1.0); thump(t0,1.2); explode(t0,.35); x=X(1.1); put(fx,fade(np.sin(2*np.pi*np.cumsum(260*2**(2.3*x/1.1))/SR)*.5,.05,.4),t0+.05,.16); swoosh(t0,.9,.35)
put(drums,CRASH,t0,.35)
# ---- the roof: wind, one cricket. The band arrives with the car and leaves with it
hold=[b.copy() for b in(drums,low_,keys)]; [b.fill(0) for b in(drums,low_,keys)]
groove(D-.5,2,0,.85,fill=False); m=np.arange(N)/SR-D; near=np.clip((m-.08)/.45,0,1)**1.5*np.clip((1.98-m)/.33,0,1)**1.5
for b,h in zip((drums,low_,keys),hold): b*=near[:,None]; b+=h
air(D,2.5,120,900,.07,.6,.2); crickets(D,.6,.02); crickets(D+2.0,.5,.022,4); creak(D+1.05,.3,.10,-.4); swoosh(D+1.72,.45,.25,-.3)
# ---- it lands
x=X(.30); put(fx,fade(np.sin(2*np.pi*np.cumsum(1500*2**(-2.*x/.3))/SR),.02,.02),E_-.05,.20); h=E_+.25; explode(h,.75); thump(h,1.4); put(fx,nz(noise(.5,900,7000)*np.exp(-X(.5)*14)),h,.35); creak(h+.03,.35,.4,0,40,80); put(fx,parp(36,.40,22,end=-3,seed=5,airy=.3),h+.04,.8)
gr=E_+.5; k0=[b.copy() for b in(drums,low_,keys)]; groove(gr,1,0,1.05,fill=False); tune(gr,((0,72,.3),(.5,72,.3),(1,71,.3),(1.5,69,.3),(2.,72,.9)),.17); put(drums,CRASH,gr,.4)
e=10.-.42; put(fx,parp(41,.36,15,end=5,seed=23,airy=.5),e,.75); i=int((e-.02)*SR)          # and one more, on its own
for b in(drums,low_,keys): b[i:i+900]*=np.linspace(1,0,900)[:,None]; b[i+900:]=0
# ---- the bumps in the first bar
for t,g in((.04,.3),(.54,.4),(1.04,.55),(1.54,.6)): thump(A+t,g); put(fx,parp(40+int(t*4),.16,30,end=3,seed=int(t*9),airy=.3),A+t,.30); creak(A+t+.30,.14,.12,0,40,70)
voices(gain=dict(n1=1.35,n2=1.35,n3=1.15,k3=.75,j3=.75,n4=1.1,k4=.8,j4=.8,n5=1.2,k5=.85,j5=.85),pan=dict(k3=-.4,j3=.4,k4=-.5,j4=.1,n4=-.3,k5=-.4,j5=.4))
# a shouted F disappears under a drum, so each one gets a bit of extra breath
for s in SHOTS:
    for n,t in s.get('vo',[]):
        if n[0]=='n' and n not in('n1','n2'): d=.13; x=X(d); put(vo,fade(nz(noise(d,2200,9500))*(.35+.65*x/d),.03,.012),START[s['id']]+t+.05-d+.035,.30)
def presence(v): f=np.fft.rfftfreq(len(v),1/SR); return np.fft.irfft(np.fft.rfft(v)*10**(np.interp(f,(0,90,140,300,1800,2600,5200,9000,16000),(-40,-14,0,0,1,5,5,3,0))/20),len(v))
vo[:]=np.stack([presence(vo[:,k]) for k in(0,1)],1)
# ---- one mix, loud enough for a phone: the words on top, everything else makes room
env=lambda b,w:np.convolve(np.abs(b).sum(1),np.ones(w)/w,'same'); talk=np.convolve(np.clip(env(vo,3000)/.03,0,1),np.ones(3500)/3500,'same')[:,None]
rest=(drums*.62+low_*.72+room(keys,.4,.15)*1.25)*(1-.40*talk)+room(fx,.4,.16)*.8*(1-.45*talk); words=room(vo,.35,.10)*1.15; out=rest+words
e=np.sqrt(np.convolve((out**2).sum(1),np.ones(2200)/2200,'same'))+1e-6; out*=np.minimum(1,(.32/e))[:,None]**.5; out=np.tanh(out*1.05); out[-int(.03*SR):]*=np.linspace(1,0,int(.03*SR))[:,None]; raw=out.astype(np.float32).tobytes()
import re
def loudness(p): r=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; r=r[r.rindex('Summary'):]; return float(re.search(r'I:\s+(-?[\d.]+)',r)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',r)[1])
g=0.
for _ in range(5):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',f'volume={g}dB,alimiter=limit=0.84:attack=4:release=60:level=false','-ar','48000',sys.argv[1]],input=raw,check=True); L,P=loudness(sys.argv[1]); print('loudness',L,'peak',P,'gain',round(g,2)); 
    if abs(L+14)<.15: break
    g+=-14-L

pres=lambda a:np.stack([filt(a[:,k],400,5000) for k in(0,1)],1); dB=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-6); vv,rr=pres(words),pres(rest)
for s in SHOTS:
    i,j=int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR); on=np.abs(vv[i:j]).sum(1)>.03; print(s['id'],s['name'],'words over the rest %.0f dB'%(dB(vv[i:j][on])-dB(rr[i:j][on])),'level %.0f'%dB(out[i:j]))
