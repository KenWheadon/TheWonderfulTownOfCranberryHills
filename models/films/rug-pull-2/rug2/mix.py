import bpy
"""Mixes the voices, effects and a small tuba-and-pizzicato tune into one 60-second track."""
import sys,os,math,subprocess,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import SHOTS,START,TOTAL,YANK2,POOF1,POOF2,TIP,CATCH,SLIP,EATS
SR=44100; W=os.path.expanduser('~/w/'); N=int((TOTAL+.2)*SR); rng=np.random.default_rng(1)
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
vo=np.zeros(N); fx=np.zeros((N,2)); mu=np.zeros((N,2))
def put(b,a,t,g=1.,pan=0.):
    i=int(t*SR); 
    if i<0: a=a[-i:]; i=0
    a=a[:N-i]*g
    if b.ndim==1: b[i:i+len(a)]+=a
    else: b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.01,o=.05): a=a.copy(); n=int(i*SR); m=int(o*SR); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
norm=lambda a:a/(np.abs(a).max()+1e-9)
def lowpass(a,f): F=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(F/(1+(q/f)**4),len(a))
for s in SHOTS:
    for n,t in s.get('vo',[]):
        a=load(W+f'vo/{n}.mp3'); a=a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*.13
        if n in('m8','m15'): a=lowpass(a,1500)*1.35; e=np.zeros(int(.3*SR)); a=np.r_[a,e]+.35*np.r_[np.zeros(int(.11*SR)),np.r_[a,e][:-int(.11*SR)]]   # from under the street
        put(vo,a,START[s['id']]+t)
S={k:norm(load(W+f'sfx/{k}.mp3')) for k in('clang','crunch','rustle','scrape','slither','street','yank','poof','gulp','whoosh','unroll','bigcrunch')}
T=lambda s,t:START[s]+t
amb=S['street']; k=int(1.5*SR); a=amb.copy(); tile=np.zeros(N+len(a)); p=0
while p<N: b=fade(a,1.5,1.5); tile[p:p+len(b)]+=b; p+=len(b)-k
put(fx,tile[:N],0,.10)
def crunch(t,g=.30,d=.55,pan=.1):
    c=S['crunch']; e=np.convolve(np.abs(c),np.ones(2000)/2000,'same'); on=np.nonzero(e>.25*e.max())[0]; o=int(rng.choice(on[on<len(c)-SR])); put(fx,fade(c[max(0,o-1500):o-1500+int(d*SR)] if o>1500 else c[:int(d*SR)],.004,.12),t,g,pan)
for q,L,g in(('S01',(.4,1.1,2.0,2.7),.24),('S08',(4.1,),.10),('S14',(.95,1.25,1.6,1.95),.20),('S18',(EATS+.3,EATS+.6),.22)):
    for t in L: crunch(T(q,t),g)
def at(k): a=S[k]; return int(np.argmax(np.abs(a)>.35))/SR      # where the hit is inside a recording
def hit(k,s,t,g,pan=0.,d=None): a=S[k]; put(fx,fade(a if d is None else a[:int((at(k)+d)*SR)],.003,.15),T(s,t)-at(k),g,pan)
r=S['rustle']; e=np.convolve(np.abs(r),np.ones(3000)/3000,'same'); o=max(0,int(np.argmax(e>.2*e.max()))-800); r=norm(r[o:o+int(1.1*SR)])
for s_,t,g in(('S02',4.7,.22),('S18',.1,.18),('S18',2.55,.36)): put(fx,fade(r,.004,.3),T(s_,t),g,.1)
def thump(f=70,d=.35): t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(f*t+22*(1-np.exp(-t/.04))*.4))*np.exp(-t/.08)
def step(): a=rng.normal(size=int(.11*SR)); return norm(lowpass(a,900)*np.exp(-np.arange(len(a))/SR/.022))
for k in range(6): put(fx,step(),T('S03',.15+.60*k),.13 if k<5 else .09,-.3+.1*k)
for k in range(9): put(fx,step(),T('S17',.1+.60*k),.10+.02*min(k,5) if k<7 else .10,-.2)
u=S['unroll']; e=np.convolve(np.abs(u),np.ones(4000)/4000,'same'); pk=int(np.argmax(e)); a0=max(0,pk-int(.75*SR)); put(fx,fade(u[a0:a0+int(1.8*SR)],.02,.4),T('S04',.20),.55); put(fx,thump(85),T('S04',.94),.45)
hit('clang','S07',.16,.50,-.3); put(fx,fade(S['scrape'][int(.5*SR):int(1.1*SR)],.03,.2),T('S07',.14),.22,-.3)
sl=S['slither']; put(fx,fade(sl[:int(4.9*SR)],.4,.8),T('S08',.2),.50)
y=S['yank']
for k in range(6): put(fx,fade(S['scrape'][int((.6+.3*k)*SR):int((.85+.3*k)*SR)],.02,.08),T('S11',.98+.84*k/2),.07,-.3)
put(fx,fade(S['whoosh'],.01,.1),T('S11',SLIP-.05),.35,-.3); hit('clang','S11',3.88,.55,-.3)
put(fx,fade(S['whoosh'],.01,.1),T('S14',.05),.45,.3); hit('gulp','S14',CATCH+.12,.5)
hit('poof','S14',POOF1,.85); put(fx,thump(60),T('S14',POOF1),.4)
# the cover rings down like a coin
c=S['clang']; c0=int(at('clang')*SR); tk=.05; g=.34
while tk<2.1: put(fx,fade(c[c0:c0+int(.16*SR)],.002,.09),T('S15',tk),g,-.15); step_=max(.045,.26*math.exp(-tk*.95)); tk+=step_; g*=.90
hit('yank','S16',YANK2+.05,.7,.2); put(fx,fade(S['whoosh'],.01,.1),T('S16',YANK2),.45,.3); put(fx,thump(62,.45),T('S16',YANK2+.52),.9); put(fx,fade(S['scrape'][int(.5*SR):int(1.3*SR)],.02,.3),T('S16',YANK2+.02),.30,.3)
sc=S['scrape']; a=np.concatenate([fade(sc[int(.5*SR):int(3.4*SR)],.3,.3)]*3)[:int(6.5*SR)]; ramp=np.interp(np.arange(len(a))/SR,[0,3.5,5.2,6.5],[.06,.14,.30,.26]); put(fx,fade(a*ramp,.1,.3),T('S17',.05),1.,-.1)
hit('gulp','S18',EATS+.9,.35); hit('poof','S18',POOF2,.85); put(fx,thump(60),T('S18',POOF2),.4)
hit('bigcrunch','S19',TIP+.62,.95); put(fx,thump(55,.5),T('S19',TIP+.62),.9)
for t,g in((TIP+.85,.35),(TIP+1.02,.2)): crunch(T('S19',t),g,.3)
hz=lambda n:440*2**((n-69)/12)
def tuba(n,d): t=np.arange(int(d*SR))/SR; f=hz(n)*(1-.012*np.exp(-t*25)); ph=2*np.pi*np.cumsum(f)/SR; a=sum(np.sin(ph*k)*g for k,g in((1,1),(2,.55),(3,.30),(4,.14),(5,.07))); return a*np.minimum(1,t/.025)*np.exp(-t*2.6)*np.minimum(1,(d-t)/.05)
def pizz(n,d=.5): t=np.arange(int(d*SR))/SR; f=hz(n); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(9+5*k))/k for k in range(1,7))*np.minimum(1,t/.002)
def clar(n,d): t=np.arange(int(d*SR))/SR; f=hz(n)*(1+.004*np.sin(2*np.pi*5.2*t)*np.minimum(1,t/.25)); ph=2*np.pi*np.cumsum(f)/SR; return sum(np.sin(ph*k)*g for k,g in((1,1),(3,.38),(5,.16),(7,.06)))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.06)
B=.40; bars=[(38,(62,65,69)),(33,(61,64,69)),(38,(62,65,69)),(43,(62,67,70)),(38,(62,65,69)),(33,(61,64,67)),(38,(62,65,69)),(33,(61,64,69))]; mel=[[74,None,73],[74,77,76],[69,None,None],[70,None,69],[69,67,65],[64,None,67],[65,None,None],[None,None,None]]
def tune(t0,t1,g,m=True):
    b=0
    while t0+b*3*B<t1:
        root,ch=bars[b%8]; t=t0+b*3*B; put(mu,tuba(root,.75),t,.20*g)
        for q in(1,2):
            if t+q*B<t1: [put(mu,pizz(n),t+q*B+.004*i,.055*g,.25) for i,n in enumerate(ch)]
        if m:
            for q,n in enumerate(mel[b%8]):
                if n and t+q*B<t1-.1: put(mu,clar(n,B*(1 if q<2 and mel[b%8][q+1] else 1.7)*.95),t+q*B,.05*g,-.25)
        b+=1
def koto(n,d=1.6):
    t=np.arange(int(d*SR))/SR; f=hz(n)*(1+.006*np.exp(-t*30)); ph=2*np.pi*np.cumsum(f)/SR; return sum(np.sin(ph*k)*np.exp(-t*(2.2+1.5*k))/k**.9 for k in range(1,9))*np.minimum(1,t/.002)
def pluck(seq,t0,g=.10,pan=0.):
    for t,n in seq: put(mu,koto(n),t0+t,g,pan)
def tubas(L,t0,g=.19):
    t=0
    for n,d in L: put(mu,tuba(n-12,d),t0+t,g); t+=d*.95
tubas(((62,.75),(61,.75),(57,.75),(50,1.1)),T('S01',.2),.17); tune(T('S01',0)+0,T('S01',0)+.01,0,False)
tubas(((57,.9),(56,.9),(55,.9),(50,1.4)),T('S02',.4),.10)
IN=[(74,0),(75,.32),(79,.64),(81,.96),(79,1.6),(75,1.92),(74,2.24)]   # his theme, on plucked strings
pluck([(t,n) for n,t in IN],T('S03',.3)); pluck([(0,62),(.04,69),(.08,74)],T('S04',1.15),.09); pluck([(0,50),(.03,57),(.06,62),(.09,63)],T('S06',1.25),.10)
tune(T('S07',.9),T('S09',0),.6,False); pluck([(0,50),(.03,57),(.06,62)],T('S09',2.0),.10)
tune(T('S10',.3),T('S11',SLIP),.55,False)
pluck([(0,62),(.35,63),(.70,67),(1.05,69)],T('S13',.0),.055); pluck([(0,50),(.03,57),(.06,62),(.09,63)],T('S13',2.65),.12)
for i,(n,d) in enumerate(((50,.35),(49,.35))): put(mu,tuba(n-12,d),T('S14',3.9)+i*.4,.15)
tubas(((50,.5),(56,.9)),T('S15',2.9),.10)
tune(T('S16',.1),T('S16',YANK2-.1),.85)
pluck([(t*1.5,n) for n,t in IN]+[(4.6,62),(4.63,69),(4.66,74)],T('S17',.2),.085,.1)
tubas(((57,.9),(56,.9),(55,1.2)),T('S18',.2),.12)
tubas(((62,.28),(61,.28),(60,.28),(50,1.2)),T('S19',2.62),.24)
# duck the music and street under the voices
e=np.convolve(np.abs(vo[::50]),np.ones(180)/180,'same'); e=np.clip(e/.04,0,1); d=np.interp(np.arange(N),np.arange(len(e))*50,np.convolve(e,np.hanning(200)/np.hanning(200).sum(),'same')); out=vo[:,None]*.95+fx*(1-.35*d[:,None])+.6*mu*(1-.55*d[:,None])
out=np.tanh(out*1.25)/1.0; out*=.89/np.abs(out).max(); out=out[:int(TOTAL*SR)]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-16:TP=-1.5','-ar','48000',W+'out2/mix.wav'],input=out.astype(np.float32).tobytes()); print(TOTAL,len(out)/SR)
