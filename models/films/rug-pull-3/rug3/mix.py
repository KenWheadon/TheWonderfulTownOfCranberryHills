import bpy
"""Mixes the voices, effects and a small tuba-and-pizzicato tune into one track."""
import sys,os,math,subprocess,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import SHOTS,START,TOTAL,PT,JT,STAGE
UNDER={'S06','S07','S08','S09','S10','S11','S12','S13','S14','S15','S16','S18'}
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
        if s['id'] in UNDER:   # stone walls: a short tail of echoes
            e=np.zeros(int(1.1*SR)); q=np.r_[a,e]; w=q.copy()
            for dt,g in((.043,.22),(.079,.18),(.127,.15),(.191,.12),(.283,.10),(.41,.07),(.60,.045)): z=int(dt*SR); w[z:]+=lowpass(q,2600)[:-z]*g
            a=w
        put(vo,a,START[s['id']]+t)
S={k:norm(load(W+f'sfx/{k}.mp3')) for k in('clang','crunch','rustle','scrape','slither','street','yank','poof','gulp','whoosh','unroll','bigcrunch','door','sewer','avalanche','hum')}
T=lambda s,t:START[s]+t
amb=S['street']; k=int(1.5*SR); a=amb.copy(); tile=np.zeros(N+len(a)); p=0
while p<N: b=fade(a,1.5,1.5); tile[p:p+len(b)]+=b; p+=len(b)-k
on=np.zeros(N)
for s in SHOTS:
    if s['id'] not in UNDER: i0,i1=int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR); on[i0:i1]=1
on=np.convolve(on[::100],np.ones(50)/50,'same').repeat(100); on=np.r_[on,np.zeros(max(0,N-len(on)))][:N]
put(fx,tile[:N]*on,0,.10); sw=fade(S['sewer'],.5,.5); sw=np.tile(sw,1+N//len(sw))[:N]; put(fx,sw*(1-on),0,.22)
def crunch(t,g=.30,d=.55,pan=.1):
    c=S['crunch']; e=np.convolve(np.abs(c),np.ones(2000)/2000,'same'); on=np.nonzero(e>.25*e.max())[0]; o=int(rng.choice(on[on<len(c)-SR])); put(fx,fade(c[max(0,o-1500):o-1500+int(d*SR)] if o>1500 else c[:int(d*SR)],.004,.12),t,g,pan)
def at(k): a=S[k]; return int(np.argmax(np.abs(a)>.35))/SR      # where the hit is inside a recording
def hit(k,s,t,g,pan=0.,d=None): a=S[k]; put(fx,fade(a if d is None else a[:int((at(k)+d)*SR)],.003,.15),T(s,t)-at(k),g,pan)
r=S['rustle']; e=np.convolve(np.abs(r),np.ones(3000)/3000,'same'); o=max(0,int(np.argmax(e>.2*e.max()))-800); r=norm(r[o:o+int(1.1*SR)])
def shot_len(s): return next(x['s'] for x in SHOTS if x['id']==s)
for q,L_,g in (('S01',(.5,1.3,2.1,2.9),.24),('S05',(4.05,4.35),.16),('S10',[.15+.4*k for k in range(12)],.17),('S12',[.1+.4*k for k in range(11)],.15),('S18',(3.0,3.25),.42)):
    for t in L_: crunch(T(q,t),g)
for s_,t,g in(('S05',2.0,.20),('S11',.75,.34),('S11',1.2,.28),('S09',2.7,.18)): put(fx,fade(r,.004,.3),T(s_,t),g,.1)
def thump(f=70,d=.35): t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(f*t+22*(1-np.exp(-t/.04))*.4))*np.exp(-t/.08)
def step(): a=rng.normal(size=int(.11*SR)); return norm(lowpass(a,900)*np.exp(-np.arange(len(a))/SR/.022))
def rumble(d,f=90): a=lowpass(rng.normal(size=int(d*SR)),f); return norm(a)
hit('clang','S01',1.62,.30,-.3); put(fx,fade(S['scrape'][int(.5*SR):int(1.3*SR)],.03,.2),T('S01',1.5),.22,-.3)
# thunder, for the name
th=rumble(3.4,120)*np.interp(np.arange(int(3.4*SR))/SR,[0,.04,.35,.7,1.1,3.4],[0,1,.45,.75,.35,0]); put(fx,th,T('S03',4.72),.5); put(fx,norm(lowpass(rng.normal(size=int(.5*SR)),1800))*np.exp(-np.arange(int(.5*SR))/SR/.09),T('S03',4.70),.30)
sl=S['slither']; put(fx,fade(sl[:int(1.4*SR)],.1,.5),T('S05',1.9),.5,-.3); put(fx,fade(S['whoosh'],.01,.1),T('S05',JT+.05),.55,-.2); put(fx,thump(55,.5),T('S05',4.12),.55,-.2)
for k in range(9): put(fx,step(),T('S06',.12+.60*k),.17,.1); put(fx,step(),T('S06',.12+.60*k+.17),.05,.1)
put(fx,fade(sl[:int(4.9*SR)],.3,.5),T('S06',.1),.32,-.2)
put(fx,fade(sl[:int(1.6*SR)],.2,.5),T('S07',.0),.25,-.4); put(fx,rumble(2.4,70)*np.interp(np.arange(int(2.4*SR))/SR,[0,1.5,2.4],[0,1,0]),T('S08',.2),.14)
# thinking: a bell for each new symbol, then they all drop
def bell(n,d=.9): t=np.arange(int(d*SR))/SR; f=440*2**((n-69)/12); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*6))*np.exp(-t*5)*np.minimum(1,t/.003)
for i in range(12): put(fx,bell(74+[0,2,3,7,8,12,14,15,19,20,24,26][i]),T('S10',.35+4.3*(i/12)),.07,(-1)**i*.4)
for i in range(12): put(fx,bell(98-3*i,.5),T('S11',.80+.075*i),.075,(-1)**i*.4)
for a,_,h,_ in STAGE[1:]: put(fx,fade(r,.004,.3),T('S12',a),.6); put(fx,thump(80),T('S12',a),.5); put(fx,fade(S['avalanche'][int(.4*SR):int(1.5*SR)],.01,.4),T('S12',a),.4)
# correct
c=S['clang']; put(fx,bell(86,1.2),T('S13',2.95),.22); put(fx,bell(91,1.4),T('S13',3.10),.22); put(fx,thump(60),T('S13',2.95),.4)
dr=S['door']; put(fx,fade(dr[int(1.6*SR):int(5.3*SR)],.05,.4),T('S14',.75),.55); hm=norm(S['hum']); hz=lambda n:440*2**((n-69)/12)
def shimmer(d): t=np.arange(int(d*SR))/SR; return norm(sum(np.sin(2*np.pi*hz(n)*t+i)*(1+.4*np.sin(t*(1.3+.37*i)+i))*g for i,(n,g) in enumerate(((50,.9),(57,.7),(62,.6),(66,.45),(69,.4),(74,.25),(81,.12)))))*np.minimum(1,t/1.2)
z=shimmer(shot_len('S14')+shot_len('S15')+PT-1.6); put(fx,fade(z,.1,.04),T('S14',1.6),.13); put(fx,fade(hm[:int(2.4*SR)],.05,.6),T('S14',2.4),.25)
hit('yank','S16',PT+.08,.75); 
def twang(): t=np.arange(int(1.2*SR))/SR; f=146*(1-.35*np.minimum(1,t/.9)); ph=2*np.pi*np.cumsum(f)/SR; return sum(np.sin(ph*k)*np.exp(-t*(3+k))/k for k in range(1,9))
put(fx,twang(),T('S16',PT+.05),.45); put(fx,fade(rumble(1.5+shot_len('S17')-.4,80)*np.interp(np.arange(int((1.5+shot_len('S17')-.4)*SR))/SR,[0,1.2,3.5,5.0],[.2,1,.9,0]),.05,.1),T('S16',PT+.3),.55)
w=S['whoosh']
for i in range(8): put(fx,fade(w,.01,.1),T('S17',.55+.13*i),.32,-.5+.13*i)
for i in range(20): put(fx,fade(w[int(.05*SR):],.01,.1),T('S17',.62+.115*i),.17,.0); put(fx,fade(S['yank'][:int((at('yank')+.25)*SR)],.01,.1),T('S17',.6+.115*i),.07,.1)
av=S['avalanche']; put(fx,fade(av[int(.4*SR):int(2.5*SR)],.01,.8),T('S18',.0),.7); put(fx,thump(60,.5),T('S18',.58),.8,-.3); put(fx,thump(66,.5),T('S18',.98),.7,-.3)
for i,n in enumerate((74,78,81,86)): put(fx,bell(n,1.2),T('S18',3.60+.07*i),.13)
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
tune(T('S01',.0),T('S01',3.5),.7); tubas(((57,.9),(56,.9),(55,.9),(50,1.2)),T('S02',.3),.10); tubas(((50,.35),(49,.35)),T('S02',5.7),.12)
tubas(((38+12,1.3),(39+12,1.3),(38+12,1.4)),T('S03',.3),.09); tubas(((44,1.6),),T('S03',5.0),.20)
pluck([(0,50),(.03,56),(.06,62),(.09,68)],T('S04',.10),.12)
tune(T('S05',.1),T('S05',JT),.7); tune(T('S06',.05),T('S06',5.3),.45,False)
def choir(ns,d): t=np.arange(int(d*SR))/SR; o=sum(np.sin(2*np.pi*hz(n)*v*t+i*1.7+3*np.sin(2*np.pi*4.6*t+i)*.06)*g for i,n in enumerate(ns) for v,g in((1,.6),(1.004,.5),(2,.18),(3,.07))); return norm(o)*np.minimum(1,t/.5)*np.minimum(1,(d-t)/.9)
put(mu,choir((38,50,57,62,65),4.8),T('S07',.1),.16); put(mu,choir((34,46,53,58,62),3.0),T('S08',.1),.16)
tubas(((62,.5),(61,.5),(60,.5),(57,1.0)),T('S09',2.75),.11)
for k in range(13): put(mu,pizz(62+[0,3,7,3][k%4]+(k//4),.35),T('S10',.2)+.4*k*(1-.012*k),.14,.2)   # climbing
tubas(((62,.32),(61,.32),(60,.32),(59,1.1)),T('S11',.8),.17)
tune(T('S12',.0),T('S12',1.75),1.); tubas(((50,.8),(49,.8),(48,.8),(45,1.2)),T('S12',2.6),.10)
pluck([(0,69),(.5,65),(1.0,62),(1.7,57)],T('S13',.2),.07)
put(mu,choir((38,50,57,62,66,69,74),9.0),T('S14',1.0),.24)
tubas(((62,.28),(61,.28),(60,.28),(59,.28),(58,.28),(57,.28)),T('S17',.7),.15); tune(T('S17',.1),T('S17',.11),0,False)
tubas(((50,.45),(49,.6)),T('S18',2.15),.12); tubas(((57,.22),(62,.22),(66,.22),(69,.22),(74,.8)),T('S18',5.45),.18); tubas(((50,.3),(45,.3),(50,.9)),T('S18',6.5),.24)
# duck the music and street under the voices
e=np.convolve(np.abs(vo[::50]),np.ones(180)/180,'same'); e=np.clip(e/.04,0,1); d=np.interp(np.arange(N),np.arange(len(e))*50,np.convolve(e,np.hanning(200)/np.hanning(200).sum(),'same')); out=vo[:,None]*.95+fx*(1-.35*d[:,None])+.6*mu*(1-.55*d[:,None])
out=np.tanh(out*1.25)/1.0; out*=.89/np.abs(out).max(); out=out[:int(TOTAL*SR)]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-16:TP=-1.5','-ar','48000',W+'out3/mix.wav'],input=out.astype(np.float32).tobytes()); print(TOTAL,len(out)/SR)
