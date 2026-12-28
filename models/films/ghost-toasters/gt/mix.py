import bpy
"""Mixes the voices, effects and an original spooky funk theme into one track."""
import sys,os,math,subprocess,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import SHOTS,START,TOTAL
SR=44100; W=os.environ.get('FILM_WORK',os.path.expanduser('~/w/')); N=int((TOTAL+.2)*SR); rng=np.random.default_rng(1)
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
vo=np.zeros(N); fx=np.zeros((N,2)); mu=np.zeros((N,2)); T=lambda s,t=0:START[s]+t; LEN={s['id']:s['s'] for s in SHOTS}
def put(b,a,t,g=1.,pan=0.):
    i=int(t*SR)
    if i<0: a=a[-i:]; i=0
    a=a[:max(0,N-i)]*g
    if b.ndim==1: b[i:i+len(a)]+=a
    else: b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.01,o=.05): a=a.copy(); n=max(1,int(i*SR)); m=max(1,int(o*SR)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
norm=lambda a:a/(np.abs(a).max()+1e-9); sec=lambda a,x,y:a[int(x*SR):int(y*SR)]
def lowpass(a,f): F=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(F/(1+(q/f)**4),len(a))
for s in SHOTS:
    for v in s.get('vo',[]):
        if len(v)>2 and v[2]=='cont': continue          # the same recording runs on from the shot before
        a=load(W+f'vo/{v[0]}.mp3'); a=a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*.13; put(vo,a,T(s['id'],v[1]))
S={k:norm(load(W+f'sfx/{k}.mp3')) for k in('beam','bell','bigcrunch','chain','clang','crash','crunch','door','ghost','gulp','hum','oink','poof','pop','powerdown','rattle','rustle','siren','slither','street','tap','toaster','whoosh','yank')}
def first(a,th=.3): return int(np.argmax(np.abs(a)>th))/SR
S['chain']=norm(sec(S['chain'],1.0,14.8)); S['tap']=norm(S['tap']); S['beam']=norm(S['beam'])
def loop(a,d,g0=.3,g1=.3,x=.4):
    k=int(x*SR); n=int(d*SR); o=np.zeros(n+len(a)); p=0
    while p<n: b=fade(a,x,x); o[p:p+len(b)]+=b; p+=len(b)-k
    return fade(o[:n],g0,g1)
def hit(k,t,g,pan=0.,d=None,th=.3):
    """place an effect so that its first loud moment lands on t"""
    a=S[k]; o=first(a,th); 
    if d: a=fade(a[:int((o+d)*SR)],.002,min(.2,d*.4))
    put(fx,a,t-o,g,pan)
def noise(d,f): return norm(lowpass(rng.normal(size=int(d*SR)),f))
def thump(f=70,d=.35): t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(f*t+22*(1-np.exp(-t/.04))*.4))*np.exp(-t/.08)
def clop(f=900): t=np.arange(int(.16*SR))/SR; return norm(np.sin(2*np.pi*f*t)*np.exp(-t/.018)+.7*np.sin(2*np.pi*f*.47*t)*np.exp(-t/.03)+.25*norm(lowpass(rng.normal(size=len(t)),3000))*np.exp(-t/.01))
def boing(f,d=.7): t=np.arange(int(d*SR))/SR; q=2*np.pi*np.cumsum(f*(1+.25*np.exp(-t*4)*np.sin(2*np.pi*13*t)))/SR; return norm((np.sin(q)+.4*np.sin(2*q)+.2*np.sin(3*q))*np.exp(-t*5))
c=S['crunch']
def crunch(t,g=.3,d=.5,pan=0.): e=np.convolve(np.abs(c),np.ones(2000)/2000,'same'); on=np.nonzero(e>.25*e.max())[0]; o=int(rng.choice(on[(on<len(c)-SR)&(on>1500)])); put(fx,fade(c[o-1500:o-1500+int(d*SR)],.004,.12),t,g,pan)
def chain(s,t0,t1,g,pan=0.,off=0.): put(fx,loop(np.roll(S['chain'],-int(off*SR)),t1-t0,.15,.2),T(s,t0),g,pan)
def whirr(t0,t1,f0,f1,g):       # the generator on the back of the bike, revving
    t=np.arange(int((t1-t0)*SR))/SR; f=np.interp(t,[0,t1-t0],[f0,f1]); q=2*np.pi*np.cumsum(f)/SR; put(fx,fade(np.tanh(1.6*(np.sin(q)+.5*np.sin(2.01*q)+.3*np.sin(3.02*q)))*(.8+.2*np.sin(2*np.pi*9*t)),.1,.15),t0,g,.3)
def ding(f=1900,d=.9): t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*6))*np.exp(-t*5)
# room tones: fridge hum until the plug goes
hum=S['hum']; plug=T('S14',3.42)
put(fx,loop(hum,T('S03')-0,.4,.15),0,.10); put(fx,loop(hum,plug-T('S04'),.2,.02),T('S04'),.08)
put(fx,fade(S['street'][:int(4.4*SR)],.1,.2),T('S03'),.10)
hit('toaster',T('S01',.6),.6); put(fx,ding(620,.4),T('S01',1.08),.10); put(fx,thump(48,.6),T('S01',1.1),.35)
put(fx,ding(620,.4),T('S02',1.5),.05,.3); hit('rattle',T('S02',4.0),.12,.3,.8)
# the ride
hit('siren',T('S03',1.6),.42,-.1,None,.6); chain('S03',0,4.4,.24); put(fx,fade(S['slither'],.1,.3),T('S03',.3),.18,-.5); hit('bell',T('S03',.3),.25,.3)
[crunch(T('S03',t),.10,.4,-.1) for t in(1.1,2.6,3.7)]
# shoes
for t,f in((.10,820),(.42,960)): put(fx,clop(f),T('S04',t),.10,-.4)
put(fx,noise(.5,900)*np.linspace(0,1,int(.5*SR)),T('S04',1.5),.05); put(fx,clop(700),T('S04',2.45),.40,.2); put(fx,thump(100,.2),T('S04',2.45),.25)
[put(fx,clop(760),T('S04',t),.12,.2) for t in(3.45,4.08)]
[crunch(T('S05',t),g,.45,-.3) for t,g in((.75,.06),(2.25,.10),(5.75,.26))]
# the kitchen wakes: one creak and ding each
for t,f,p in((1.5,740,-.1),(1.75,392,-.5),(2.05,587,-.3),(2.3,494,.2),(2.5,880,.2),(2.8,262,.5)): put(fx,ding(f,.7),T('S06',t),.09,p); put(fx,thump(60,.25),T('S06',t),.20,p)
crunch(T('S06',2.95),.14,.4)
rm=norm(noise(4.3,90)); put(fx,fade(rm,.3,.5),T('S07'),.22); hit('door',T('S07',.35),.35,.2); hit('rattle',T('S07',.9),.18,-.3)
# chaos
for q,d in(('S08',3.3),('S10',3.6),('S12',2.4)): put(fx,loop(S['rattle'],d,.05,.2),T(q),.26,-.3); put(fx,fade(noise(d,120),.05,.2),T(q),.22)
for i,t in enumerate((.15,.5,.85,1.2,1.5,1.85,2.2,2.5)): hit('toaster',T('S08',t),.34,-.1,.35); w=noise(.3,1800)*np.sin(np.pi*np.linspace(0,1,int(.3*SR)))**2; put(fx,w,T('S08',t+.32),.14,(-.5,.5)[i%2])
for t in(.4,1.1,1.75,2.4,2.9): hit('door',T('S08',t),.20,.3,.4)
hit('clang',T('S08',2.05),.22,.2); hit('clang',T('S10',.25),.16,-.3)
for t in(.35,1.5): put(fx,noise(.35,1800)*np.sin(np.pi*np.linspace(0,1,int(.35*SR)))**2,T('S09',t),.16)
hit('oink',T('S09',1.45),.34,.2); chain('S09',1.8,3.3,.42,.2); whirr(T('S09',1.9),T('S09',3.3),50,190,.07)
# beams
B0=T('S10',.45); bm=sec(S['beam'],.45,6.0)
hit('pop',T('S10',.45),.5); put(fx,loop(bm,T('S12',.6)-B0,.02,.25,.5),B0,.42); whirr(T('S10'),T('S12',.4),190,215,.045); chain('S10',0,3.6,.10,.4); chain('S11',0,2.95,.40)
put(fx,fade(S['powerdown'],.02,.3),T('S12',.35),.38); [put(fx,noise(.09,5000),T('S12',t),.22) for t in(.55,.63,.74,.83,.95,1.04)]
# round the side, and the plug
put(fx,fade(S['slither'],.1,.4),T('S13'),.22,.2); hit('yank',plug-.02,.30,.2); hit('pop',plug,.8,.2); put(fx,thump(70,.5),plug,.7); put(fx,fade(noise(.5,6000),.001,.4)*np.exp(-np.arange(int(.5*SR))/SR*7),plug,.35)
put(fx,S['powerdown'],plug+.15,.34)
hit('ghost',T('S15',2.4),.34,.2,None,.6)
# the bag
hit('ghost',T('S16',.9),.34,0,None,.6); su=noise(2.3,1400)*np.linspace(.1,1,int(2.3*SR))**1.5; put(fx,fade(su,.2,.05),T('S16',.2),.30); hit('rustle',T('S16',.1),.3)
for t,g in((1.45,.5),(1.95,.6),(2.45,.8)): hit('gulp',T('S16',t),g*.7,0,.6); hit('poof',T('S16',t),g*.35,0,.6); put(fx,thump(80,.3),T('S16',t),g*.7)
hit('rustle',T('S17',3.25),.22,-.4); hit('bigcrunch',T('S17',4.22),.75,-.3)
[crunch(T('S18',t),.16,.35) for t in(0.02,.22)]; put(fx,fade(noise(1.2,160),.5,.1),T('S18',1.7),.22); hit('ghost',T('S18',3.35),.55,.2,None,.6); hit('poof',T('S18',3.0),.35)
# somebody else's feet
hit('whoosh',T('S19',1.0),.34); hit('pop',T('S19',1.25),.55); tp=S['tap'][int(first(S['tap'])*SR):]; put(fx,fade(tp[:int(4.05*SR)],.002,.08),T('S19',1.3),.52,.05)
[put(fx,thump(120,.15),T('S19',1.3+k/4.2),.16) for k in range(17)]; hit('bell',T('S19',3.2),.12,-.3); crunch(T('S19',3.6),.10); crunch(T('S19',4.9),.10)
# ------------------------------------------------ music: spooky funk in D minor, our own tune
hz=lambda n:440*2**((n-69)/12)
def bass(n,d): t=np.arange(int(d*SR))/SR; q=2*np.pi*hz(n)*t; w=sum(np.sin(q*k)/k*np.exp(-t*(1.5+1.6*k)) for k in range(1,12)); return np.tanh(1.5*w)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02)
def clav(n,d=.16): t=np.arange(int(d*SR))/SR; q=2*np.pi*hz(n)*t; return sum(np.sin(q*k)*np.exp(-t*(9+2*k))/k**.6*abs(math.sin(k*.9)) for k in range(1,13))*np.minimum(1,t/.001)*np.minimum(1,(d-t)/.01)
def organ(ns,d): t=np.arange(int(d*SR))/SR; return sum(np.sin(2*np.pi*hz(n)*k*t+.25*np.sin(2*np.pi*6.4*t))*g for n in ns for k,g in((1,1),(2,.6),(3,.45),(4,.2),(6,.12)))/len(ns)*np.minimum(1,t/.008)*np.minimum(1,(d-t)/.03)
def ther(L,t0,g=.05,pan=-.2):       # a gliding theremin: L = (note, length)
    D=sum(d for _,d in L); t=np.arange(int(D*SR))/SR; n=np.zeros(len(t)); p=0; a=np.ones(len(t))
    for m,d in L:
        i,j=int(p*SR),int((p+d)*SR); n[i:j]=m if m else (n[i-1] if i else L[1][0]); a[i:j]=1 if m else 0; p+=d
    k=np.hanning(int(.09*SR)); k/=k.sum(); n=np.convolve(np.pad(n,len(k),'edge'),k,'same')[len(k):-len(k)]; a=np.convolve(a,k,'same'); f=440*2**((n-69)/12)*(1+.012*np.sin(2*np.pi*5.8*t)); q=2*np.pi*np.cumsum(f)/SR
    put(mu,(np.sin(q)+.22*np.sin(2*q)+.08*np.sin(3*q))*a*np.minimum(1,t/.05)*np.minimum(1,(D-t)/.08),t0,g,pan)
def kick(): t=np.arange(int(.28*SR))/SR; return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t/.022))*.45))*np.exp(-t/.09)
_h=rng.normal(size=int(.25*SR)); _h=_h-lowpass(_h,6500)
def hat(d=.03): return norm(_h)*np.exp(-np.arange(len(_h))/SR/d)
def snare(): t=np.arange(int(.22*SR))/SR; x=rng.normal(size=len(t)); x=x-lowpass(x,900); return norm(x)*np.exp(-t/.055)*.8+np.sin(2*np.pi*190*t)*np.exp(-t/.05)*.6
BL=[(0,38,.9),(1.5,41,.4),(2,43,.45),(2.5,44,.3),(3,45,.4),(3.5,36,.4)]; BL2=[(0,34,.9),(1.5,34,.4),(2,41,.4),(2.75,40,.3),(3,33,.6),(3.5,37,.45)]
CHD=[(62,65,69),(62,65,69),(58,62,65),(57,61,64)]
TH=[[(74,.75),(77,.25),(76,.5),(74,.5),(69,2)],[(74,.75),(77,.25),(81,.5),(80,.5),(77,2)],[(77,.75),(79,.25),(77,.5),(74,.5),(70,1),(74,1)],[(73,1),(76,1),(81,1.5),(0,.5)]]
def groove(t0,t1,bpm=116,g=1.,lead=True,drums=1.,start=0,clv=1.):
    B=60/bpm; b=0
    while t0+b*4*B<t1-.05:
        t=t0+b*4*B; k=(b+start)%4; ok=lambda q:t+q*B<t1-.03
        for q,n,d in(BL if k<2 else BL2):
            if ok(q): put(mu,bass(n,d*B),t+q*B,.17*g)
        for q in np.arange(0,4,.25):
            sw=.03*B if (q*4)%2 else 0
            if ok(q) and int(q*4) in(2,5,7,10,13,15): [put(mu,clav(n),t+q*B+sw,.040*g*clv,.35) for n in CHD[k]]
            if ok(q) and drums: put(mu,hat(.022 if q%1!=.5 else .06),t+q*B+sw,(.05 if q%.5==0 else .028)*g*drums,.25)
        if drums:
            for q in(0,1.75,2.5): ok(q) and put(mu,kick(),t+q*B,.34*g*drums)
            for q in(1,3): ok(q) and put(mu,snare(),t+q*B,.15*g*drums)
        if lead and t<t1-1: L=TH[k]; m=t1-t; o=[]; p=0
        if lead and t<t1-1:
            for n,d in L:
                if p+d*B>m: break
                o.append((n,d*B)); p+=d*B
            if o: ther(o,t,.075*g)
        b+=1
def stab(t,ns=(50,57,62,65,69),g=.12,d=.35): put(mu,organ(ns,d),t,g); put(mu,kick(),t,g*2.4); put(mu,snare(),t,g)
# opening: a low organ and one lonely theremin
put(mu,fade(organ((38,45,50),3.3),.8,.4),0,.045); ther([(62,1.0),(69,.6),(68,1.5)],T('S01',.1),.035)
for i,n in enumerate((62,65,69,68)*2): put(mu,clav(n,.3),T('S02',.2)+.6*i,.035,.3)
BAR=240/116
stab(T('S03',0),g=.14); groove(T('S03',.0),T('S03',0)+2.125*BAR,116,1.35)
groove(T('S04'),T('S05',3.0),116,.55,False,.55,2,.7)
put(mu,bass(38,.8),T('S05',5.55),.16)
for i,(t,n) in enumerate(((1.5,62),(1.75,63),(2.05,65),(2.3,66),(2.5,68),(2.8,69))): put(mu,organ((n,n+6),3.6-t),T('S06',t),.016)
stab(T('S07',.02),(38,44,50,56,63),.12,.9); put(mu,fade(organ((26,38,44),3.9),.5,.3),T('S07',.3),.05)
# the fight
FB=138; groove(T('S08'),T('S09',.05),FB,1.15,True,1.1); put(mu,bass(38,.5),T('S09',.05),.16)
for i in range(12): put(mu,bass(26+i,.12),T('S09',1.9)+.115*i,.06+.007*i); put(mu,hat(),T('S09',1.9)+.115*i,.03+.004*i)
groove(T('S10'),T('S12',.35),FB,1.2,True,1.15); ther([(81,.25),(77,.3),(72,.35),(62,.5),(50,.5)],T('S12',.35),.07)
put(mu,fade(organ((26,38,45),3.6),.5,.6),T('S12',1.4),.04)
# tiptoe
for i in range(int((T('S14',3.0)-T('S13'))/.55)): put(mu,bass((38,41,44,43)[i%4],.22),T('S13',.05)+.55*i,.10); i%2 and put(mu,hat(),T('S13',.05)+.55*i,.03)
ther([(77,.4),(74,.4),(70,.5),(65,.6),(58,.9),(50,1.2)],T('S15',.3),.055)
groove(T('S16'),T('S16',2.45),FB,.9,False,1.); stab(T('S16',2.47),(50,57,62,66,69),.14,.6)
for i,ns in enumerate(((50,57,65),(46,58,65),(45,57,64),(50,57,66))): put(mu,organ(ns,1.05),T('S17',.05)+1.03*i,.045)
ther([(62,.9),(63,.9)],T('S18',1.8),.03)
groove(T('S19',1.3),T('S19',1.3)+1.5*BAR,116,.95,True,.8); [stab(T('S19',1.3)+1.5*BAR+.26*q,ns,.13,d) for q,ns,d in((0,(45,57,61,64),.2),(1,(45,57,61,67),.2),(2,(38,50,57,62,65),.6))]
# duck the music and effects under the voices
e=np.convolve(np.abs(vo[::50]),np.ones(180)/180,'same'); e=np.clip(e/.04,0,1); d=np.interp(np.arange(N),np.arange(len(e))*50,np.convolve(e,np.hanning(200)/np.hanning(200).sum(),'same'))
print('rms voice/fx/music',[round(float(np.sqrt(np.mean(x**2))),4) for x in(vo,fx,mu)])
out=vo[:,None]*.95+fx*(1-.62*d[:,None])+.6*mu*(1-.65*d[:,None]); out=np.tanh(out*1.25); out*=.89/np.abs(out).max(); out=out[:int(TOTAL*SR)]; out[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-16:TP=-1.5','-ar','48000',W+'out/mix.wav'],input=out.astype(np.float32).tobytes(),check=True); print(TOTAL,len(out)/SR)
