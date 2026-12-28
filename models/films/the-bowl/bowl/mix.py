import bpy
"""Mixes the voices, engines, chips, hooves and a fairground organ gallop into one track."""
import sys,os,math,subprocess,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import SHOTS,START,TOTAL
SR=44100; W=os.environ.get('FILM_WORK',os.path.expanduser('~/w/')); N=int((TOTAL+.2)*SR); rng=np.random.default_rng(1)
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
vo=np.zeros(N); fx=np.zeros((N,2)); mu=np.zeros((N,2)); T=lambda s,t=0:START[s]+t; LEN={s['id']:s['s'] for s in SHOTS}; END=lambda s:START[s]+LEN[s]
def put(b,a,t,g=1.,pan=0.):
    i=int(t*SR)
    if i<0: a=a[-i:]; i=0
    a=a[:max(0,N-i)]*g
    if b.ndim==1: b[i:i+len(a)]+=a
    else: b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.01,o=.05): a=a.copy(); n=max(1,int(i*SR)); m=max(1,int(o*SR)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
norm=lambda a:a/(np.abs(a).max()+1e-9); sec=lambda a,x,y:a[int(x*SR):int(y*SR)]
def lowpass(a,f): F=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(F/(1+(q/f)**4),len(a))
def highpass(a,f): return a-lowpass(a,f)
OFF={'n1':'pa','c3':'far'}
for s in SHOTS:
    for v in s.get('vo',[]):
        a=load(W+f'vo/{v[0]}.mp3'); a=a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*.13
        if OFF.get(v[0])=='pa':     # through the loudspeakers
            b=highpass(lowpass(a,4200),260); a=np.concatenate([b,np.zeros(SR//2)]); [put(a,b,d,g) for d,g in((.09,.28),(.19,.16),(.31,.08))]; a*=1.15
        if OFF.get(v[0])=='far':
            b=highpass(lowpass(a,3600),200); a=np.concatenate([b,np.zeros(SR)])*.8; [put(a,b,d,g) for d,g in((.16,.22),(.36,.12),(.6,.06))]
        if v[0]=='f2': b=highpass(lowpass(a,3800),380); a=.35*a+.95*np.tanh(b*4)/4*1.2      # megaphone
        put(vo,a,T(s['id'],v[1]))
S={k:norm(load(W+f'sfx/{k}.mp3')) for k in('bikes','bikes1','crowd','smash','smash1','siren','chips','chips1','gallop','gallop1','flap','putt','putt2','poof','llama','duck','bell','crunch','rustle','whoosh','whoa','yeah','boom','wind','oink','chain','shing','avalanche')}
def first(a,th=.3): return int(np.argmax(np.abs(a)>th))/SR
def loop(a,d,g0=.1,g1=.12,x=.5):
    k=int(x*SR); n=int(d*SR); o=np.zeros(n+len(a)); p=0
    while p<n: b=fade(a,x,x); o[p:p+len(b)]+=b; p+=len(b)-k
    return fade(o[:n],g0,g1)
def bed(a,s,g,s2=None,pan=0.,off=0.,g0=.06,g1=.08): t=START[s]; put(fx,loop(np.roll(a,-int(off*SR)),END(s2 or s)-t,g0,g1),t,g,pan)
def thump(f=70,d=.35): t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(f*t+22*(1-np.exp(-t/.04))*.4))*np.exp(-t/.08)
B1=norm(sec(S['bikes1'],6.2,24)); B0=norm(sec(S['bikes'],4.5,13)); CR=norm(sec(S['crowd'],.5,3.8)); SI=S['siren']
# a big wooden bowl hums under the wheels
rum=norm(lowpass(rng.normal(size=int(6*SR)),110)); bed(rum,'S01',.13,'S23',g0=.5,g1=2.)
bed(B1,'S01',.30,'S07',g0=.8); bed(B1,'S08',.14); bed(B1,'S09',.30,'S14',off=5); bed(B0,'S15',.26,g1=1.8); bed(B0,'S17',.45,off=3); bed(B1,'S18',.20,'S19',off=9); bed(B1,'S20',.09,off=2); bed(B1,'S21',.17,off=4); bed(B1,'S22',.09); bed(B1,'S23',.20,g1=2.5); bed(B1,'S25',.14); bed(B1,'S26',.18,g1=1.)
bed(CR,'S01',.22,'S02',g0=.4); bed(CR,'S03',.10,'S14'); bed(CR,'S15',.13,'S23'); bed(CR,'S25',.09,'S26',g1=.6); put(fx,S['yeah'],T('S05',.4),.2,.3); put(fx,S['whoa'],T('S23',.6),.42)
pt=sec(S['putt'],3.4,4.7); bed(norm(pt),'S02',.16); put(fx,sec(S['putt'],.45,1.),T('S02',2.0),.32); put(fx,sec(S['putt'],.45,1.),T('S13',.0),.2)
bed(norm(sec(S['chain'],1.,14.)),'S03',.20); put(fx,S['oink'],T('S03',.0),.12); G=norm(np.concatenate([sec(S['gallop1'],3.0,5.0)])); bed(G,'S05',.45); put(fx,S['bell'],T('S05',.2),.12)
def beep(n,d=.07): t=np.arange(int(d*SR))/SR; return np.sign(np.sin(2*np.pi*440*2**((n-69)/12)*t))*np.exp(-t*18)
for i,n in enumerate((76,79,84,79,88,84,79,91,88,84,79,76,84,88,91,96)): put(fx,beep(n),T('S04',.15)+.21*i,.045,-.3)
# the FBI
put(fx,S['smash'],T('S08',.29)-.02,.95); put(fx,S['smash1'],T('S08',.40),.55,.2); put(fx,S['boom'],T('S08',.29)-first(S['boom']),.6); put(fx,thump(48,.7),T('S08',.29),.9)
bed(SI,'S08',.17,'S10',g0=.3); bed(SI,'S11',.09,'S14',off=2); bed(SI,'S17',.10,'S18',off=4); bed(SI,'S19',.10,g1=1.75)
def stretch(d): t=np.arange(int(d*SR))/SR; f=np.interp(t,[0,d],[170,420]); q=2*np.pi*np.cumsum(f*(1+.03*np.sin(2*np.pi*9*t)))/SR; return norm(np.sin(q)+.4*np.sin(2.01*q))*np.sin(np.pi*t/d)**.5
put(fx,stretch(1.6),T('S11',2.4),.05)
# chips, far too many
RIP=norm(rng.normal(size=int(.5*SR))*np.repeat(rng.random(250),int(.5*SR)//250+1)[:int(.5*SR)]); put(fx,fade(highpass(RIP,900),.01,.1),T('S13',1.12),.4); put(fx,S['boom'],T('S13',1.45)-first(S['boom']),.4)
C1=norm(sec(S['chips'],2.9,6.6)); C2=norm(sec(S['chips1'],.8,3.8)); 
put(fx,fade(loop(C1,END('S15')-T('S13',1.45)+.8,.1,1.2),.05,.8),T('S13',1.45),.46); put(fx,fade(loop(C2,END('S15')-T('S14')+.4,.1,.8),.05,.6),T('S14'),.42,.15); put(fx,S['avalanche'],T('S15',.1),.45)
hiss=highpass(rng.normal(size=int(6*SR)),1800); hiss=norm(lowpass(hiss,7000)); put(fx,loop(hiss,END('S15')-T('S13',1.5)+.5,.3,1.),T('S13',1.5),.10)
bed(norm(sec(S['rustle'],.4,2.4)),'S16',.10,g1=.5)
c=S['crunch']; o=first(c); [put(fx,fade(sec(c,o-.02,o+d),.004,.1),T(s,t),g) for s,t,d,g in(('S16',4.35,.5,.5),('S16',4.85,.35,.3),('S25',.46,.5,.55))]
put(fx,S['chips1'],T('S17',-.4)-.75,.6); put(fx,S['boom'],T('S17',.05)-first(S['boom']),.45)
# sushi
wh=S['whoosh']; put(fx,wh,T('S18',1.6)-first(wh),.4); put(fx,sec(S['shing'],0,1.5),T('S18',.75),.12)
for t,pan in((.8,-.4),(1.3,0),(1.8,.4)): put(fx,wh,T('S19',t-.12)-first(wh),.3,pan); put(fx,S['poof'],T('S19',t),.85,pan); put(fx,thump(90),T('S19',t),.4)
put(fx,S['duck'],T('S19',1.2)-first(S['duck'],.5),.22,-.4); put(fx,loop(G,END('S19')-T('S19',1.9),.2,.1),T('S19',1.9),.45); bed(G,'S20',.26,off=.6); bed(G,'S21',.55); bed(G,'S22',.24,off=.9)
put(fx,S['llama'],T('S20',3.95)-first(S['llama']),.4,-.3); q=S['duck']; put(fx,fade(sec(q,1.6,3.6),.02,.1),T('S22',3.45),.3,.3); put(fx,fade(sec(q,.7,1.3),.02,.1),T('S21',1.0),.28,.3)
fl=S['flap']; one=norm(fade(sec(fl,.42,.95),.03,.15)); [put(fx,one,T('S23',.35+.42*i),.38*(1-.09*i)) for i in range(8)]
bed(S['wind'],'S24',.16,g0=.3,g1=.3); put(fx,fade(sec(fl,.4,1.),.03,.15),T('S24',.3),.12)
# music
hz=lambda n:440*2**((n-69)/12)
def env(d,a=.01,r=.05): t=np.arange(int(d*SR))/SR; return t,np.minimum(1,t/a)*np.minimum(1,(d-t)/r)
def tuba(n,d): t,e=env(d,.015,.04); f=hz(n)*(1-.012*np.exp(-t*25)); ph=2*np.pi*np.cumsum(f)/SR; return sum(np.sin(ph*k)*g for k,g in((1,1),(2,.55),(3,.30),(4,.14),(5,.07)))*e*np.exp(-t*3)
def organ(n,d): t,e=env(d,.012,.03); f=hz(n)*(1+.004*np.sin(2*np.pi*6.5*t)); q=2*np.pi*np.cumsum(f)/SR; return (np.sin(q)+.45*np.sin(2*q)+.3*np.sin(3*q)+.18*np.sin(4*q)+.1*np.sin(6*q))*e/1.6
def pluck(n,d=1.2): t=np.arange(int(d*SR))/SR; f=hz(n)*(1+.012*np.exp(-t*30)); q=2*np.pi*np.cumsum(f)/SR; return sum(np.sin(q*k)*np.exp(-t*(3+1.6*k))/k**.8 for k in range(1,10))*np.minimum(1,t/.0015)
def snare(d=.12): t=np.arange(int(d*SR))/SR; return (.7*norm(highpass(rng.normal(size=len(t)),1200))+.5*np.sin(2*np.pi*190*t))*np.exp(-t*32)
def cym(d=1.2): t=np.arange(int(d*SR))/SR; return norm(highpass(rng.normal(size=len(t)),5000))*np.exp(-t*4)
def kick(): return thump(58,.25)
SN=[snare() for _ in range(4)]; MAJ=[(48,(64,67,72)),(43,(62,67,71)),(48,(64,67,72)),(41,(65,69,72)),(48,(64,67,72)),(45,(64,69,73)),(38,(62,66,69)),(43,(62,65,71))]; MIN=[(45,(60,64,69)),(45,(60,64,69)),(40,(59,64,68)),(40,(59,62,68)),(38,(62,65,69)),(45,(60,64,69)),(40,(59,64,68)),(45,(60,64,69))]
MJ=[[84,83,84,79],[83,81,79,74],[76,79,84,88],[89,88,86,81],[84,83,84,88],[85,81,85,88],[86,84,81,78],[79,83,86,83]]; MN=[[81,80,81,84],[88,84,81,76],[80,76,80,83],[86,83,80,76],[77,81,86,89],[88,84,81,84],[83,80,76,80],[81,76,72,69]]
def gallop(t0,t1,bpm=168,g=1.,minor=False,start=0,mel=True,drums=True):
    B=60/bpm; b=0; CH,ME=(MIN,MN) if minor else (MAJ,MJ)
    while t0+b*2*B<t1-.03:
        r,ch=CH[(b+start)%8]; t=t0+b*2*B; lim=t1-.03
        for q,n in((0,r),(1,r-5 if r>43 else r+7)):
            if t+q*B<lim: put(mu,tuba(n-12 if n>47 else n,B*.8),t+q*B,.22*g); drums and put(mu,kick(),t+q*B,.22*g)
            if t+(q+.5)*B<lim: [put(mu,organ(n2,B*.32),t+(q+.5)*B,.032*g,.3) for n2 in ch]; drums and put(mu,SN[(b+q)%4],t+(q+.5)*B,.10*g,-.1)
            if drums and t+(q+.75)*B<lim: put(mu,SN[b%4],t+(q+.75)*B,.05*g,-.1)
        if mel:
            for q,n in enumerate(ME[(b+start)%8]):
                if t+q*B/2<lim: put(mu,organ(n,B*.46),t+q*B/2,.085*g,-.25)
        b+=1
def sting(t,ns,g=.2,d=.5): put(mu,tuba(ns[0],d),t,g*1.2); [put(mu,organ(n,d),t,g*.35,.1) for n in ns[1:]]
def slide(L,t0,g=.18):
    t=0
    for n,d in L: put(mu,tuba(n,d*1.05),t0+t,g); t+=d
for i in range(24): put(mu,SN[i%4],T('S01')+.0+.045*i,.02+.004*i)
sting(T('S01',1.1),(36,64,67,72,76),.25,.4); put(mu,cym(),T('S01',1.1),.10)
gallop(T('S01',1.1),T('S07'),168,.95)
[put(mu,pluck(n,1.6),T('S07',.1)+.32*i,.17,.1) for i,n in enumerate((69,70,74,76,81,76,74))]                         # Sushi Man, calm
slide(((36,.15),(35,.15),(34,.25)),T('S08',.24),.2); put(mu,cym(1.6),T('S08',.29),.16)
gallop(T('S08',1.15),T('S10'),176,.9,True)
put(mu,pluck(45,.8),T('S10',1.75),.12)                                                                                  # silence round "What manhole?"
gallop(T('S11'),T('S12',2.9),182,.85,True,4)
for i in range(16): put(mu,SN[i%4],T('S13',.35)+.068*i,.02+.007*i)
sting(T('S13',1.45),(36,64,67,72,76,84),.3,.6); put(mu,cym(1.6),T('S13',1.45),.18)
gallop(T('S13',1.8),T('S16')-.25,184,1.05,False,0)
[put(mu,organ(n,d*1.02),T('S16',.0)+t,.085) for t,n,d in((.0,64,.7),(.7,63,.35),(1.05,64,.7),(1.75,60,.7),(2.45,57,1.5))]; [put(mu,organ(n,1.5),T('S16')+t,.035) for t,c3 in((.0,(45,57,60)),(1.4,(41,53,57)),(2.8,(40,52,56))) for n in c3]   # a very sad organ
put(mu,organ(76,.12),T('S16',4.95),.09); put(mu,organ(84,.35),T('S16',5.1),.09)
gallop(T('S17'),T('S18')-.03,184,.95,True,4)
[put(mu,pluck(n,1.8),T('S18')+t,.17,.1) for t,n in((.05,69),(.30,70),(.62,76),(1.0,74),(1.6,81),(1.7,82),(1.8,86))]
for i in range(9): put(mu,SN[i%4],T('S19',.1)+.075*i,.02+.006*i)
for i,n in enumerate((60,64,67)): sting(T('S19',.8+.5*i),(n-24,n,n+4,n+7),.22,.3)
gallop(T('S19',2.3),T('S20'),176,.9); gallop(T('S20'),T('S20',2.95),150,.40,False,4,False,False)
gallop(T('S21'),T('S22'),190,1.1)
[put(mu,pluck(n,2.),T('S22')+t,.16,.1) for t,n in((.0,57),(.35,64),(.7,69),(1.05,70),(1.5,74),(2.1,76),(3.6,81))]
gallop(T('S23',.3),T('S23',3.45),150,.85,False,0)
def pad(ns,t,d,g=.03): [put(mu,fade(organ(n,d),.5,.7),t,g) for n in ns]
pad((53,60,65,69,72),T('S24')-.1,2.5); pad((55,62,67,71,74),T('S24',2.1),2.4); [put(mu,pluck(n,1.6),T('S24',.1)+.24*i,.10,.2) for i,n in enumerate((65,69,72,76,81,84,81,76,74,79,83))]
gallop(T('S26'),T('S26',2.1),176,1.,False,0); [sting(T('S26',t),ns,.27,d) for t,ns,d in((2.15,(43,62,67,71,79),.16),(2.42,(43,62,67,71,83),.16),(2.69,(36,64,67,72,84),.45))]; put(mu,cym(.6),T('S26',2.69),.16)
# duck the music and effects under the voices
e=np.convolve(np.abs(vo[::50]),np.ones(180)/180,'same'); e=np.clip(e/.04,0,1); d=np.interp(np.arange(N),np.arange(len(e))*50,np.convolve(e,np.hanning(200)/np.hanning(200).sum(),'same'))
print('rms voice/fx/music',[round(float(np.sqrt(np.mean(x**2))),4) for x in(vo,fx,mu)])
for s in SHOTS: a,b=int(START[s['id']]*SR),int(END(s['id'])*SR); print(s['id'],[round(float(np.sqrt(np.mean(x[a:b]**2))),3) for x in(vo,fx,mu)],end='  ')
out=vo[:,None]*1.05+.72*fx*(1-.55*d[:,None])+.62*mu*(1-.62*d[:,None]); out=np.tanh(out*1.25); out*=.89/np.abs(out).max(); out=out[:int(TOTAL*SR)]; out[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-16:TP=-1.5','-ar','48000',W+'out/mix.wav'],input=out.astype(np.float32).tobytes(),check=True); print(TOTAL,len(out)/SR)
