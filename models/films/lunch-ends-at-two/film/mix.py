"""mix.py OUT.wav : LUNCH ENDS AT TWO soundtrack. Voices from vo/, every effect and all the music is made here, from nothing."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL
SR=44100; END=4.0; N=int((TOTAL+END)*SR); rng=np.random.default_rng(3); T=lambda s,t=0.:START[s]+t; D={s['id']:s['s'] for s in SHOTS}; E=lambda s:START[s]+D[s]; pi=np.pi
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
# ---- voices
PAN={'d':-.03,'n':.03,'p':.10,'c':.08}
for s in SHOTS:
    for n,t in s.get('vo',[]):
        a=load('vo/'+n)
        if n[0]=='c': put(vo,fade(room(a,.7,.10),.003,.05),T(s['id'],t),dict(c1=.75,c2=.5,c3=.75)[n],PAN['c']); continue
        put(vo,fade(room(a,.35,.035,300,4000),.004,.05),T(s['id'],t),2.1,PAN[n[0]])                       # nearly dry: the words come first
# ---- effects
def tick(t,g=.11,lowr=False,pan=.1): d=.07; a=ring((1850,3300,5200) if not lowr else (1350,2500,4100),d,60)+.6*filt(noise(d),1500,8000)*np.exp(-X(d)*190); put(fx,fade(room(a,.35,.10),.0005,.02),t,g,pan)
SPEAK=[(T(s['id'],t),T(s['id'],t)+len(load('vo/'+n))/44100-.25) for s in SHOTS for n,t in s.get('vo',[]) if n[0]!='c']
def ticks(a,b,g=.11,p=.5,ph=0): 
    k=0; t=a+ph
    while t<b-.03: tick(t,g*(.12 if any(u-.06<t<v for u,v in SPEAK) else 1),k%2==1); t+=p; k+=1            # a clock with manners: it hushes when somebody speaks
def clack(t,g=.75): d=.16; x=X(d); a=filt(noise(d),250,4200)*np.exp(-x*70)+.8*np.sin(2*pi*190*x)*np.exp(-x*45)+.5*np.concatenate([np.zeros(int(.045*SR)),filt(noise(d-.045+1/SR),500,6000)*np.exp(-X(d-.045+1/SR)*110)])[:len(x)]; put(fx,fade(room(a,.8,.30),.001,.05),t,g*.5)
def creak(t,d,g=.35,up=False):
    x=X(d); u=x/d; r=38+46*u if up else 72-34*u; ph=np.cumsum(r*(1+.25*np.sin(2*pi*3.1*x)))/SR; pul=(ph%1<.10).astype(float)*rng.uniform(.6,1,len(x)); a=band(pul,900+0,350)*3+band(pul,2100,500)*2+band(pul,430,120)*2; put(fx,fade(room(a,.5,.2),.02,.06),t,g*.55)
def step(t,g=.4,pan=0.,spur=True):
    d=.22; x=X(d); a=np.sin(2*pi*np.cumsum(95*np.exp(-x*9)+45)/SR)*np.exp(-x*26)+.5*filt(noise(d),300,2600)*np.exp(-x*60); put(fx,fade(room(a,.6,.2),.001,.04),t,g*.6,pan)
    if spur: put(fx,fade(ring((4100,5230,6800),.35,14)*(.6+.4*np.sin(2*pi*31*X(.35))),.001,.1),t+.05,g*.08,pan)
def flat(t,g=.25,pan=0.): d=.12; x=X(d); put(fx,fade(room(filt(noise(d),200,1500)*np.exp(-x*55)+.5*np.sin(2*pi*120*x)*np.exp(-x*40),.4,.15),.001,.03),t,g*.5,pan)      # a rubber sole
def ding(t,g=.4,pan=-.1,f=2090): put(fx,fade(room(ring((f,f*2.74,f*5.3),1.8,3.2,[1,.5,.2]),1.2,.25),.0008,.3),t,g*.5,pan)
def jingle(t,g=.25): [put(fx,fade(ring((2600+300*i,4100+410*i),.6,7),.001,.1),t+.07*i+.02*(i%3),g*(.9**i)*.4,-.4) for i in range(9)]
def slap(t,g=.35,pan=-.3): d=.11; x=X(d); put(fx,fade(room(filt(noise(d),350,2400)*np.exp(-x*75)+.6*np.sin(2*pi*np.cumsum(260*np.exp(-x*18)+90)/SR)*np.exp(-x*38),.4,.15),.0008,.03),t,g*.5,pan)
def tink(t,g=.3,pan=0.,f=3150): put(fx,fade(room(ring((f,f*1.63,f*2.41,f*3.2),.7,11),.6,.15),.0005,.1),t,g*.45,pan)
def thunk(t,g=.4,pan=0.): d=.2; x=X(d); put(fx,fade(room(np.sin(2*pi*210*x)*np.exp(-x*38)+.35*ring((1180,1960),d,22)+.4*filt(noise(d),200,1400)*np.exp(-x*70),.5,.15),.0008,.04),t,g*.5,pan)
def whoosh(t,d,g=.3,hi=3000,back=True): x=X(d); u=x/d; e=u**2.2 if back else np.sin(pi*u); put(fx,fade(filt(noise(d),250,hi)*e,.02,.02),t,g*.4)
def boing(t,f=180,g=.35,d=.9): x=X(d); put(fx,fade(room(np.sin(2*pi*np.cumsum(f*(1+.5*np.exp(-x*3)*np.sin(2*pi*17*x)))/SR)*np.exp(-x*4.2)+.4*np.sin(2*pi*np.cumsum(f*2.7*(1+.3*np.sin(2*pi*17*x)*np.exp(-x*3)))/SR)*np.exp(-x*7),.7,.2),.002,.1),t,g*.5,.1)
def door(t,g=.25): d=.09; x=X(d); put(fx,fade(filt(noise(d),600,3200)*np.exp(-x*75)+.4*np.sin(2*pi*420*x)*np.exp(-x*60),.001,.02),t,g*.5,.1)
def bees(a,b,g=.05,pan=-.1):
    d=b-a; x=X(d); y=0
    for i in range(4): f=205+17*i+9*np.sin(2*pi*(.7+.2*i)*x+i)+5*np.sin(2*pi*3.1*x+i*2); p=2*pi*np.cumsum(f)/SR; y=y+(np.sin(p)+.6*np.sin(2*p)+.45*np.sin(3*p)+.25*np.sin(4*p))*(.45+.55*np.sin(2*pi*(.33+.11*i)*x+i*1.7)**2)
    put(fx,fade(y,.15,.15),a,g*.3,pan)
def loopn(a,b,g,lo,hi,i=.3,o=.3): put(fx,fade(filt(noise(b-a),lo,hi),i,o),a,g)
def pour(a,d,g=.25,pan=.2): x=X(d); u=x/d; put(fx,fade(band(noise(d),700,260)*1.6*(1+.5*np.sin(2*pi*9*x+2*np.sin(2*pi*2.3*x)))+band(noise(d),1500+0,300)*u*1.4,.06,.08),a,g,pan)
def scratch(t,d=.8,g=.2): x=X(d); put(fx,fade(filt(noise(d),2500,8000)*np.abs(np.sin(2*pi*4.6*x))**.6,.02,.05),t,g*.4,-.05)
def fork(t,g=.12,pan=.25): tink(t,g,pan,3900)
FR=T('S30',2.0)                      # here time stops
loopn(0,FR,.010,60,420,.3,.004); loopn(0,FR,.004,2500,7000,.3,.004)                       # the room and the fan
for i in range(int(FR/.46)): x=X(.30); put(fx,fade(filt(noise(.30),120,700)*np.sin(pi*x/.30)**2,.05,.05),i*.46,.012)
bees(T('S05'),E('S05')); bees(T('S12'),E('S12')); bees(T('S14'),E('S14'),.06); bees(T('S17'),E('S17'),.04); bees(T('S19'),E('S19')); bees(T('S21'),E('S21'),.16); bees(T('S24',.8),E('S24'),.045); bees(T('S28'),E('S28'),.07); bees(T('S31',1.4),E('S39'),.07); bees(T('S33'),E('S33'),.10); bees(T('S34',.3),E('S41'),.022); bees(T('S36'),E('S36'),.08); bees(T('S37'),E('S37'),.022)
ticks(0,T('S02'),.16); clack(T('S01',1.9),1.); ticks(T('S03'),T('S08'),.12); ticks(T('S11'),T('S17'),.12); ticks(T('S19'),T('S20'),.12); ticks(T('S20'),T('S22',1.1),.20,.5); ticks(T('S24'),T('S25'),.12); ticks(T('S26'),T('S30',.3),.12); ticks(T('S30',.3),T('S30',1.6),.17,.26)
jingle(T('S02',.04),.35); whoosh(T('S02',.0),.5,.35,1800,False); [step(T('S02',t),.55,-.2+.05*i) for i,t in enumerate((.45,1.12,1.75,2.38,3.0))]
slap(T('S04',2.9),.10); whoosh(T('S04',.15),.5,.25,5000,False); [put(fx,fade(ring((5200,7100),.2,25),.002,.05),T('S04',.25+.11*i),.03) for i in range(4)]; tink(T('S04',.82),.45,.1)
creak(T('S06',2.55),.3,.15); creak(T('S07',.35),1.1,.85); put(fx,fade(ring((900,1450),.2,30),.001,.05),T('S07',1.45),.25)
for s_,sg in(('S08',1.),('S09',1.),('S10',.8),('S23',1.),('S25',1.)): whoosh(T(s_),D[s_],.55*sg)
[fork(T('S08',t),.12) for t in(.3,.75,1.2)]; [put(fx,fade(ring((3900,5200),.35,8)[::-1],.05,.002),T('S08',t),.03,.2) for t in(.05,.5,.95)]
clack(T('S10',.30),.6); clack(T('S10',.75),.8)
[slap(T('S15',t),.42,-.35) for t in(.45,1.36,2.27)]; fork(T('S15',1.6)); clack(T('S40',.05),.7); door(T('S40',.14),.7); door(T('S40',1.97),.5)
whoosh(T('S16',.2),.6,.18,1500,False); thunk(T('S16',.78),.35,-.1); ding(T('S16',1.12),.75)
[flat(T('S17',.25+.62*i),.40,-.35+.1*i) for i in range(6)]; clack(T('S18',.30),1.1)
[flat(T('S19',t),.35,-.1-.1*i) for i,t in enumerate((2.75,3.15,3.65,4.2))]
creak(T('S22',1.12),.40,1.,True)
[put(fx,fade(ring((3900,5200),.35,8)[::-1],.05,.002),T('S23',t),.03,.2) for t in(.4,1.0)]
door(T('S24',.05),.4); door(T('S24',2.05),.35); clack(T('S24',.2),.35); [flat(T('S24',t),.35,.1) for t in(.45,.95,3.8,4.3)]; pour(T('S24',1.75),1.1,.5); clack(T('S24',3.05),.95)
door(T('S26',.05),.4); door(T('S26',1.4),.3); clack(T('S26',2.2),1.); tink(T('S26',3.08),.8,.0,2700); thunk(T('S26',3.08),.2)
fork(T('S27',.55),.5,.15); scratch(T('S28',.0),1.05,.5); put(fx,fade(filt(noise(.05),800,5000)*np.exp(-X(.05)*80),.001,.02),T('S28',2.45),.16)
boing(T('S29',.18),150,.75); tink(T('S29',.72),.22,.1); creak(T('S29',2.9),.4,.35); creak(T('S30',.3),1.3,1.); thunk(T('S30',1.62),.45)
# nothing moves: only her shoes
[flat(T('S31',t),.55,-.7+.13*i) for i,t in enumerate((1.05,1.65,2.25,2.85))]; put(fx,fade(room(filt(noise(.7),300,1800),.4,.2),.05,.15),T('S38',.98),.16,-.2); tink(T('S38',1.68),.20,-.2,2300); [flat(T('S39',t),.5,-.25+.07*i) for i,t in enumerate((.45,1.05,1.6))]
thunk(T('S34',.36),.75); tink(T('S34',.36),.18,0,1900); creak(T('S41',2.0),1.0,.35); creak(T('S37',.9),1.7,.10)
# ---- the music: a western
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
DM=(38,45,50,53,57,62)
# S02 he walks in
a=T('S02'); M(low(26,8.2),a-.4,.10); M(low(38,8.2),a-.4,.05); [M(drum(),a+t,.42) for t in(.95,2.29,3.63)]
for t,m,d in((.9,74,.55),(1.45,81,.95),(2.55,79,.3),(2.85,77,.3),(3.15,74,1.1)): M(room(whistle(m,d,1.,-1.5),1.6,.35),a+t,.13,-.15)
for t,m in((1.0,50),(1.35,57),(1.7,62),(2.35,50),(2.7,58),(3.05,62),(3.7,49),(4.0,57)): M(room(twang(m,1.5),1.2,.25),a+t,.30,.3)
b=T('S03',1.55); M(room(strum(DM),1.6,.3),b,.36); M(bellt(62),b,.16,-.2); M(drum(1.,50,1.2),b,.6); M(room(whistle(69,1.5,1.,-2),1.8,.35),b+.35,.10,-.15)
M(low(26,6.5,1.,1.2),T('S04'),.06)
# everything backwards
cue=mu[int(T('S02')*SR):int(T('S03',1.)*SR)].copy(); rv=cue[::-1]
def back(a,b,g=.9,r=1.7): n=int((b-a)*SR); i=np.arange(n)*r; q=np.stack([np.interp(i,np.arange(len(rv)),rv[:,c]) for c in(0,1)],1); q[:int(.02*SR)]*=np.linspace(0,1,int(.02*SR))[:,None]; q[-int(.02*SR):]*=np.linspace(1,0,int(.02*SR))[:,None]; j=int(a*SR); mu[j:j+n]+=q*g
back(T('S08'),T('S10',1.05)); back(T('S23'),T('S24'),1.,2.1); back(T('S25'),T('S26'),1.,2.4)
# S17 she does not hurry
for i in range(7): M(room(pluck(38 if i%2==0 else 45,.8),.8,.15),T('S17',.25+.62*i),.34,-.1); M(room(twang((62,65,69,68,65,62,61)[i],.9),1.,.2),T('S17',.56+.62*i),.17,.25) if i<6 else None
# S20-22 the showdown
a=T('S20'); z=T('S22',1.10); L=z-a; M(low(26,L+.05,1.,1.),a,.14); M(low(33,L+.05,1.,1.5),a,.07)
k=0; t=a
while t<z-.05: M(room(pluck((50,57,62,57)[k%4]+(1 if t>T('S21') else 0)*(k%4==2)*0,.5,.7),.6,.15),t,.13+.16*(t-a)/L,.3*(-1)**k); t+=.125; k+=1
[M(drum(1.,58,.6),T(s_),.55) for s_ in('S20','S21','S22')]; M(room(harp(69,1.35),1.4,.3),a+.05,.20,-.2); M(room(harp(70,1.35),1.4,.3),T('S21',.05),.22,.2); M(room(harp(73,1.0),1.,.3),T('S22',.05),.25)
M(room(strum(DM,1.,.8),.6,.2),T('S22',1.12),.40)
# S24 slower, sillier
for i,m in enumerate((50,57,53,57,50,57)): M(room(pluck(m,.5,.3),.5,.12),T('S24',.45+.4*i),.24,-.2)
# S26 the last inch
M(low(38,2.2,1.,1.4),T('S26'),.10); [M(room(harp(m,.75),1.,.3),T('S26',.75+.72*i),.12+.03*i,.1) for i,m in enumerate((69,70))]
# S29-30 both hands
a=T('S29',.95); z=T('S30',1.62); L=z-a; k=0; t=a; M(low(26,L,1.,2.),a,.16); M(low(38,L,1.,2.5),a,.08); M(low(44,z-T('S30'),1.,1.),T('S30'),.08)
while t<z-.03: u=(t-a)/L; M(room(pluck((50,57,62,65)[k%4]+(1 if u>.6 else 0),.4,.75),.5,.15),t,.09+.22*u,.3*(-1)**k); t+=.13-.05*u; k+=1
[M(drum(1.,58,.6),a+q,.25+.09*i) for i,q in enumerate(np.linspace(0,L-.3,6))]; M(room(harp(73,1.5),1.2,.3),T('S30',.05),.22); M(room(whistle(81,1.5,1.,-2.),1.2,.3),T('S30',.05),.08)
i=int(T('S30',1.64)*SR); mu[i:]=0; j=int(.012*SR); mu[i-j:i]*=np.linspace(1,0,j)[:,None]
# the end card: one strum and the whistle, unfinished
e=TOTAL+.15; M(room(strum(DM),1.8,.35),e,.40); M(bellt(62),e,.16,-.2); M(drum(1.,50,1.2),e,.55); [M(room(whistle(m,d,1.,-1.5),1.8,.35),e+t,.13,-.1) for t,m,d in((.75,74,.5),(1.25,81,.8),(2.05,80,1.3))]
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
mu=carve(mu*.58,.28); fx=carve(fx*1.35,.26); out=vo+mu+fx
def limit(a,top):
    """turns peaks down without bending them"""
    k=44; n=len(a)//k+1; q=np.pad(np.abs(a).max(1),(0,n*k-len(a))).reshape(n,k).max(1); g=np.minimum(1,top/np.maximum(q,1e-9)); g=np.array([g[max(0,i-5):i+6].min() for i in range(n)]); o=np.empty(n); y=1.
    for i,x in enumerate(g): y=x if x<y else y+(x-y)*.012; o[i]=y
    o=np.convolve(np.pad(o,3,'edge'),np.ones(7)/7,'valid'); return a*np.interp(np.arange(len(a))/k,np.arange(n)+.5,o)[:,None]
pk=np.abs(out).max(); out=limit(out*float(os.environ.get('GAIN','1.15')),.84)
q=int(.25*SR); out[-q:]*=np.linspace(1,0,q)[:,None]
import wave
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes()); w.close()
r=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9); print('length',N/SR,'peak',pk)
for s in SHOTS:
    i,j=int(T(s['id'])*SR),int(E(s['id'])*SR); print(s['id'],'mix %.1f  voice %.1f  fx %.1f  music %.1f'%(r(out[i:j]),r(vo[i:j]),r(fx[i:j]),r(mu[i:j])))
