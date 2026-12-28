"""Mixes voices, effects and a synthesised monster-movie score into ~/w/out/mix.wav"""
import sys,os,subprocess,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import SHOTS,START,TOTAL
SR=44100; W=os.path.expanduser('~/w/'); N=int((TOTAL+.2)*SR); rng=np.random.default_rng(1); LEN={s['id']:s['s'] for s in SHOTS}
def load(p,af=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,*(['-af',af] if af else []),'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
vo=np.zeros(N); fx=np.zeros((N,2)); mu=np.zeros((N,2)); T=lambda s,t=0.:START[s]+t
def put(b,a,t,g=1.,pan=0.):
    i=int(t*SR)
    if i<0: a=a[-i:]; i=0
    a=a[:max(0,N-i)]*g
    if b.ndim==1: b[i:i+len(a)]+=a
    else: b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.01,o=.05): a=a.copy(); n=max(1,min(len(a),int(i*SR))); m=max(1,min(len(a),int(o*SR))); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
norm=lambda a:a/(np.abs(a).max()+1e-9)
def lowpass(a,f): F=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(F/(1+(q/f)**4),len(a))
def highpass(a,f): return a-lowpass(a,f)
def echo(a,taps,f): q=np.r_[a,np.zeros(int(1.4*SR))]; w=q.copy(); l=lowpass(q,f); [w.__setitem__(slice(z,None),w[z:]+l[:-z]*g) for z,g in((int(dt*SR),g) for dt,g in taps)]; return w
rms=lambda a:np.sqrt(np.mean(a[np.abs(a)>.02]**2))
CITY=((.09,.20),(.17,.17),(.31,.15),(.47,.11),(.68,.08),(.95,.05)); SMALL=((.05,.08),(.11,.06),(.21,.04))
def giant(p):   # the 26 m clown: a third lower, a growl an octave below, echoes off the towers; the timing stays the same for the lips
    k=2**(-4/12); a=load(p,f'aresample={SR},asetrate={SR*k:.0f},aresample={SR},atempo={1/k:.5f}'); b=load(p,f'aresample={SR},asetrate={SR*.5:.0f},aresample={SR},atempo=2.0'); n=max(len(a),len(b)); a,b=[np.pad(x,(0,n-len(x))) for x in(a,b)]; return a/rms(a)+.45*lowpass(b,900)/rms(b)
for s in SHOTS:
    for n,t in s.get('vo',[]):
        p=W+f'vo/{n}.mp3'; big=n[0]=='c' and n!='c47'; a=load(p); a=a/rms(a)
        if big:
            g=giant(p)
            if n=='c46': m=max(len(a),len(g)); a,g=[np.pad(x,(0,m-len(x))) for x in(a,g)]; w=np.interp(np.arange(m)/SR,[1.5,3.4],[0,1]); g=np.sqrt(1-w)*g+np.sqrt(w)*a    # shrinks back while it is talking
            a=np.tanh(g*.5)*1.9; a=echo(a/rms(a)*.15,CITY,2200)
        else: a=echo(a*.135,SMALL,3000)
        put(vo,a,T(s['id'],t))
S={k:norm(load(W+f'sfx/{k}.mp3')) for k in('avalanche','bell','bigcrunch','boom','brakes','chain','clink','collapse','crash','crunch','diamond','duck','impact','oink','panic','poof','roar','rustle','shing','squeal','thud','unravel','unroll','whoosh','wind','yank','gulp')}
at=lambda k,th=.35:int(np.argmax(np.abs(S[k])>th))/SR
def hit(k,s,t,g,pan=0.,d=None,o=.2): a=S[k]; put(fx,fade(a if d is None else a[:int((at(k)+d)*SR)],.003,o),T(s,t)-at(k),g,pan)
def cut(k,a,b,s,t,g,pan=0.,i=.05,o=.3): put(fx,fade(S[k][int(a*SR):int(b*SR)],i,o),T(s,t),g,pan)
def slow(k,r): a=S[k]; return norm(np.interp(np.arange(int(len(a)/r))*r,np.arange(len(a)),a))
def rumble(d,f=70): return norm(lowpass(rng.normal(size=int(d*SR)),f))
def thump(f=55,d=.6): t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(f*t+1.1*(1-np.exp(-t/.04))))*np.exp(-t/.14)
env=lambda d,x,y:np.interp(np.arange(int(d*SR))/SR,x,y)
def quake(s,t,g=.5,pan=0.): put(fx,thump(46,.9),T(s,t),g,pan); hit('impact',s,t,g*.8,pan,1.2,.5); cut('collapse',1.2,3.8,s,t+.05,g*.45,pan,.05,1.2)
# ---------------------------------------------------------------- beds
w=S['wind']; w=fade(w[int(1.5*SR):int(9*SR)],1.,1.); bed=np.zeros(N+len(w)); p=0
while p<N: bed[p:p+len(w)]+=w; p+=len(w)-SR
lvl={'S01':.16,'S04':.14,'S05':.12,'S12':.12,'S13':.10,'S14':.08,'S20':.10,'S21':.07}; g=np.zeros(N)
for s in SHOTS: g[int(T(s['id'])*SR):int((T(s['id'])+s['s'])*SR)]=lvl.get(s['id'],.05)
g=np.convolve(g[::100],np.hanning(120)/np.hanning(120).sum(),'same').repeat(100); put(fx,bed[:N]*np.r_[g,np.zeros(N)][:N],0)
cr=slow('crunch',.62)    # a giant's crunch
# ---------------------------------------------------------------- shot by shot
put(fx,rumble(4.6)*env(4.6,[0,1.2,3.5,4.6],[.1,.7,1,.6]),T('S01'),.42); sl=slow('unroll',.45); put(fx,fade(sl[:int(4.4*SR)],.5,.8),T('S01',.3),.30); cut('collapse',1.,4.,'S01',1.1,.20,-.4); cut('collapse',1.,4.,'S01',2.1,.20,.4); cut('panic',2.,6.3,'S01',.2,.10,.1,.6,.8)
quake('S02',.05,.75); cut('collapse',.6,5.5,'S02',.1,.50,0.,.05,1.8); put(fx,fade(slow('roar',.8)[:int(2.*SR)],.15,.8),T('S02',4.05),.62); put(fx,rumble(5.7)*env(5.7,[0,.4,2,5.7],[1,.8,.3,.4]),T('S02'),.30)
put(fx,fade(S['whoosh'],.01,.1),T('S03',.35)-at('whoosh'),.35,-.3); hit('bigcrunch','S03',1.0,.60); hit('crash','S03',1.0,.40,0.,1.4,.7); o=int(np.argmax(np.abs(cr)>.3)); 
for t in(1.35,1.75,2.2,2.65,3.05): j=o+int(rng.uniform(0,.8)*SR); put(fx,fade(cr[j:j+int(.42*SR)],.004,.15),T('S03',t),.34)
for t in(1.4,1.9): cut('crash',1.,1.8,'S03',t,.12,.3)
quake('S04',1.5,.45,.4); cut('panic',5.,8.4,'S04',.0,.13,-.2,.3,.8)
for k in range(5): put(fx,lowpass(rng.normal(size=int(.09*SR)),1200)*np.exp(-np.arange(int(.09*SR))/SR/.02),T('S04',.25+.56*k),.35,.1)
quake('S05',1.1,.16,-.4); hit('shing','S05',1.95,.34,-.2,1.2,.6)
for t in(.15,.42): put(fx,fade(S['bell'][int(.1*SR):int(1.2*SR)],.003,.4),T('S06',t),.26,-.4)
b=S['brakes']; put(fx,fade(b[int(.95*SR):int(2.2*SR)],.03,.25),T('S06',.55),.34,-.2); cut('oink',.12,.5,'S06',1.12,.20,-.2,.01,.1)
t=np.arange(int(4.2*SR))/SR; ch=S['chain']; cn=fade(ch[int(3*SR):int(7.2*SR)],.05,.1)
put(fx,cn,T('S07'),.17,.1); cut('wind',3.,7.2,'S07',0.,.22,0.,.1,.2); quake('S07',.05,.22,-.4); quake('S07',1.65,.20,.4); cut('collapse',1.,3.,'S07',2.4,.18,.3)
put(fx,cn[:int(4*SR)],T('S08'),.12); 
for t0,p_ in((.95,-.5),(1.95,.5),(3.05,0.)): quake('S08',t0,.70,p_); put(fx,fade(S['whoosh'],.01,.1),T('S08',t0-.18)-at('whoosh'),.50,p_)
put(fx,fade(slow('roar',.9)[int(.0*SR):int(1.*SR)],.1,.4),T('S08',.02),.28); cut('squeal',.9,1.7,'S08',2.1,.10,.0)
put(fx,cn[:int(1.8*SR)],T('S09'),.12); put(fx,fade(S['whoosh'],.01,.1),T('S09',.62)-at('whoosh'),.65); hit('shing','S09',.70,.22,.2,1.)
put(fx,fade(S['gulp'],.01,.1),T('S10',.57)-at('gulp'),.55); hit('poof','S10',1.40,.55); hit('duck','S10',1.85,.40,.0,.32,.06); hit('duck','S10',4.22,.36,.0,.32,.06)
RT=1.95; hb=RT+(33-(8+5.2*2.35))/27.; put(fx,cn[:int(hb*SR)],T('S11'),.12,.3); hit('yank','S11',RT+.05,.75); put(fx,fade(slow('unroll',.7)[:int(1.6*SR)],.02,.4),T('S11',RT),.55); quake('S11',RT+.12,.5); cut('squeal',.7,1.75,'S11',hb,.30,.3,.03,.3); put(fx,fade(S['bell'][int(.1*SR):int(1.2*SR)],.003,.4),T('S11',hb+.1),.16,.4)
put(fx,rumble(3.7)*env(3.7,[0,1.9,2.0,3.7],[.2,.3,1,.3]),T('S11'),.35)
hit('thud','S12',.06,.7,.2); hit('thud','S12',.20,.5,-.2); cut('crash',.8,2.2,'S12',.30,.26,.1); cut('oink',.0,.4,'S12',.12,.18,.2,.01,.1)
def ping(n,d=1.6): t=np.arange(int(d*SR))/SR; f=440*2**((n-69)/12); return (np.sin(2*np.pi*f*t)+.45*np.sin(2*np.pi*2.76*f*t)*np.exp(-t*4)+.2*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*9))*np.exp(-t*3.2)*np.minimum(1,t/.002)
def crystal(s,t,g,up=(86,90,93,98,102,105)):
    [put(fx,ping(n),T(s,t)+.09*i,g*.32,(-1)**i*.4) for i,n in enumerate(up)]; cut('diamond',.2,4.,s,t-.1,g*.9,0.,.1,1.5)
crystal('S13',2.65,.42); crystal('S14',.25,.40,(88,92,95,100,104,107)); [put(fx,ping(n,1.),T('S14',1.5+.33*i),.07,.3*(-1)**i) for i,n in enumerate((107,110,112,114))]
hit('clink','S13',3.9,.35,-.1,.6)
put(fx,fade(S['whoosh'],.01,.1),T('S15',.78)-at('whoosh'),.7); quake('S15',.95,1.0); hit('clink','S15',.95,.8,0.,1.2,.6); [put(fx,ping(n,2.2),T('S15',.95),.20,p_) for n,p_ in((81,-.3),(88,.3),(93,0.))]; cut('collapse',1.2,4.,'S15',1.1,.35)
put(fx,rumble(4.,90)*env(4.,[0,1.6,1.8,4],[.7,1,.5,.7]),T('S16'),.40); put(fx,fade(slow('roar',.85)[int(5.2*SR):int(7.*SR)],.1,.4),T('S16',2.95) if LEN['S16']>3 else 0,.22)
for t in(.5,1.0,1.5,2.2,2.9): put(fx,ping(93+int(rng.integers(0,8)),.8),T('S16',t),.10,.2)
put(fx,cn[:int(3.8*SR)],T('S17'),.20,.2); 
def strain(d,f0,f1): t=np.arange(int(d*SR))/SR; f=f0*(f1/f0)**(t/d); ph=2*np.pi*np.cumsum(f*(1+.01*np.sin(t*34)))/SR; return sum(np.sin(ph*k)/k for k in range(1,9))/2*env(d,[0,.2,d],[0,.4,1])
put(fx,strain(2.4,82,164),T('S17',1.4),.16); hit('yank','S17',1.4,.45); put(fx,rumble(2.6)*env(2.6,[0,2.6],[.2,1]),T('S17',1.2),.35)
u=S['unravel']; hit('yank','S18',.05,.7); put(fx,fade(u[int(2.6*SR):int(5.9*SR)],.2,.3),T('S18',.1),.50); put(fx,fade(slow('unroll',1.3)[:int(2.4*SR)],.1,.4),T('S18',2.2),.45)
for i in range(22): put(fx,fade(S['whoosh'],.01,.1),T('S18',.3+.19*i+.05*rng.uniform(-1,1))-at('whoosh'),.10+.010*i,rng.uniform(-.7,.7))
put(fx,rumble(4.6)*env(4.6,[0,3,4.6],[.7,1,.6]),T('S18'),.32)
quake('S19',.02,1.); hit('boom','S19',.02,.9,0.,2.6,1.); hit('poof','S19',.05,.5)
for i in range(14): put(fx,fade(S['rustle'][int(.1*SR):int(.9*SR)],.02,.3),T('S19',.7+.17*i),.22,rng.uniform(-.7,.7))
for t,p_ in((.05,-.3),(.9,.5),(1.7,-.5)): put(fx,fade(S['rustle'][int(.1*SR):int(1.*SR)],.02,.3),T('S20',t),.24,p_)
j=int(np.argmax(np.abs(S['crunch'])>.4)); put(fx,fade(S['crunch'][j-600:j+int(.45*SR)],.004,.12),T('S20',2.95),.42)
hit('clink','S21',.82,.85,0.,1.4,.8); [put(fx,ping(n,2.6),T('S21',.82),.16,p_) for n,p_ in((86,-.3),(93,.3),(98,0.))]
for t in(1.9,2.12,2.34,2.56,2.78,3.5,3.66,3.82,3.98,4.14): put(fx,ping(100+int(rng.integers(0,3)),.35),T('S21',t),.06,rng.uniform(-.3,.3))
for t in(5.4,7.05): put(fx,fade(S['crunch'][j-600:j+int(.4*SR)],.004,.12),T('S21',t),.10,.1)
# ---------------------------------------------------------------- score, D minor to D major
hz=lambda n:440*2**((n-69)/12)
def brass(n,d,b=1.): t=np.arange(int(d*SR))/SR; f=hz(n)*(1+.003*np.sin(2*np.pi*5*t)); ph=2*np.pi*np.cumsum(f)/SR; e=np.minimum(1,t/.05); return sum(np.sin(ph*k)*k**-1.1*np.minimum(1,(t/.09))**(k*.25)*b**(k-1) for k in range(1,10) if hz(n)*k<9000)*e*np.minimum(1,(d-t)/.09)*.5
def strg(n,d): t=np.arange(int(d*SR))/SR; return sum(((hz(n)*v*t+q)%1-.5) for v,q in((1,0),(1.006,.3),(.994,.6)))*np.minimum(1,t/.01)*np.exp(-t*5)*np.minimum(1,(d-t)/.02)*.6
def taiko(g=1.): t=np.arange(int(.7*SR))/SR; return (np.sin(2*np.pi*(62*t+1.6*(1-np.exp(-t/.035))))*np.exp(-t/.17)+.25*lowpass(rng.normal(size=len(t)),1500)*np.exp(-t/.03))*g
def cym(d=1.8): t=np.arange(int(d*SR))/SR; return highpass(rng.normal(size=len(t)),5000)*np.exp(-t*2.6)*.25
def choir(ns,d,a=.4,r=.6): t=np.arange(int(d*SR))/SR; o=sum(np.sin(2*np.pi*hz(n)*v*t+i*1.7+.3*np.sin(2*np.pi*4.6*t+i))*g for i,n in enumerate(ns) for v,g in((1,.6),(1.004,.5),(2,.22),(3,.10))); return norm(o)*np.minimum(1,t/a)*np.minimum(1,(d-t)/r)
def pizz(n,d=.5): t=np.arange(int(d*SR))/SR; f=hz(n); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(9+5*k))/k for k in range(1,7))*np.minimum(1,t/.002)
def koto(n,d=1.8): t=np.arange(int(d*SR))/SR; f=hz(n)*(1+.006*np.exp(-t*30)); ph=2*np.pi*np.cumsum(f)/SR; return sum(np.sin(ph*k)*np.exp(-t*(2.2+1.5*k))/k**.9 for k in range(1,9))*np.minimum(1,t/.002)
def stab(ns,t,d,g): [put(mu,brass(n,d),t,g*.34,(i%3-1)*.3) for i,n in enumerate(ns)]
def drive(t0,t1,chords,bpm=144,g=1.,tune=None):
    """galloping strings, taiko and brass; one chord a bar"""
    q=60/bpm; k=0
    while t0+k*q/2<t1-.05:
        bar=k//8; r,ns=chords[bar%len(chords)]; t=t0+k*q/2; n=[r+24,r+24,ns[1],r+24,ns[2],r+24,ns[1],ns[0]][k%8]; put(mu,strg(n,q*.6),t,.13*g,-.3); put(mu,strg(n-12,q*.6),t,.11*g,.3)
        if k%8 in(0,3,6): put(mu,taiko(),t,.40*g)
        if k%8 in(5,7): put(mu,taiko(),t,.17*g,.3)
        if k%8==0: d=min(8*q/2,t1-t); put(mu,brass(r,d*.95),t,.26*g); [put(mu,brass(m,d*.95,.8),t,.09*g,(-1)**i*.4) for i,m in enumerate(ns)]
        k+=1
    if tune:
        t=t0
        for n,b in tune:
            if t<t1 and n: put(mu,brass(n,min(b*q,t1-t)*.96,.95),t,.21*g)
            t+=b*q
Dm,Bb,Gm,A=(38,(62,65,69)),(34,(62,65,70)),(31,(62,67,70)),(33,(61,64,69)); D,G,Bm,AA=(38,(62,66,69)),(31,(62,67,71)),(35,(62,66,71)),(33,(61,64,69))
put(mu,choir((26,38,45),4.7,1.2,.2),T('S01'),.22); 
for i,t in enumerate((.2,1.2,2.2,3.0,3.6,4.0,4.3)): put(mu,taiko(),T('S01',t),.30+.04*i)
stab((26,38),T('S01',2.0),.9,.5); stab((27,39),T('S01',2.95),1.5,.6)
stab((26,38,50,57,62,65),T('S02',.05),1.6,.55); put(mu,cym(),T('S02',.05),.5); put(mu,choir((38,50,57,62,65,69,74),5.5),T('S02',.2),.26); [put(mu,taiko(),T('S02',t),.5) for t in(.05,1.6,3.95,4.1,4.25)]; stab((27,39,51,58,63),T('S02',4.1),1.5,.45)
for i,(n,t) in enumerate(((38,1.1),(45,1.5),(38,1.9),(45,2.3),(38,2.7),(37,3.05))): put(mu,brass(n,.26,.6),T('S03',t),.22)     # lunch waltzes along
put(mu,choir((38,45,50),1.1,.3,.1),T('S03'),.18)
for t,n in((.2,62),(.85,65),(1.5,69),(2.3,67)): put(mu,koto(n),T('S04',t),.17)
put(mu,choir((26,38,45),6.4,.8,.8),T('S04'),.13); put(mu,taiko(),T('S04',2.9),.35)
for t,n in((2.15,57),(2.3,62),(2.45,69)): put(mu,koto(n),T('S05',t),.16)
for i,n in enumerate((62,69,66,69,62,69,66,69,67,71,69,None,62)): 
    if n: put(mu,pizz(n+12*(i==12),.4),T('S06',.0)+.29*i,.15,.2)
b8=[(74,1.5),(69,.5),(74,1),(77,1),(76,1.5),(74,.5),(72,1),(69,1),(70,1.5),(74,.5),(79,2),(76,2),(73,2)]
end=T('S09',1.75); drive(T('S07'),end,[Dm,Bb,Gm,A,Dm,Bb],150,1.,b8); stab((38,50,57,62),T('S09',1.6),.16,.5)
put(mu,choir((61,64,67,70),1.35,.2,.05),T('S10'),.10)          # holds its breath
put(mu,pizz(50,.6),T('S10',3.7),.28); put(mu,pizz(45,.6),T('S10',4.0),.28)
put(mu,choir((38,44,50,56),1.95,.4,.05),T('S11'),.16); [put(mu,taiko(),T('S11',.3+.33*i),.22+.05*i) for i in range(5)]; stab((26,38,44,50,56),T('S11',RT),1.6,.6); put(mu,cym(),T('S11',RT),.45)
def slide(a,b,d): t=np.arange(int(d*SR))/SR; f=hz(a)*(hz(b)/hz(a))**(t/d); return np.sin(2*np.pi*np.cumsum(f)/SR)*env(d,[0,.05,d-.1,d],[0,1,1,0])
put(mu,slide(74,93,.75),T('S11',hb),.12,.2); put(mu,slide(93,62,.55),T('S11',hb+.75),.12,.2)
put(mu,choir((38,45,50),3.4,.8,.6),T('S12'),.09)
for t,n in((.05,62),(1.15,65),(1.9,69)): put(mu,koto(n),T('S13',t),.13)
put(mu,choir((38,50,57,62,66,69,74),4.7,1.6,.5),T('S13',2.5),.30); put(mu,choir((43,50,55,62,67,71,74,79),3.0,.6,.3),T('S14',.2),.16)
[put(mu,taiko(),T('S14',2.2+.2*i),.18+.08*i) for i in range(4)]
put(mu,choir((26,38,44),.95,.2,.02),T('S15'),.22); stab((26,38,50,57,62,66,69),T('S15',.95),2.2,.60); put(mu,cym(2.4),T('S15',.95),.6); put(mu,choir((50,57,62,66,69,74),2.6,.1,.3),T('S15',.95),.26)
[put(mu,taiko(),T('S16',.25*i),.16+.10*(i%4==0)) for i in range(7)]; put(mu,choir((38,45,50,57),1.9,.2,.1),T('S16'),.16); stab((38,50,57,62,66,69),T('S16',2.7),1.2,.45); put(mu,taiko(),T('S16',2.7),.6)
hero=[(74,1.5),(76,.5),(78,2),(79,1),(78,1),(76,2),(74,1.5),(78,.5),(81,2),(83,1.5),(81,.5),(78,1),(76,1),(74,2)]
drive(T('S17'),T('S19'),[D,G,Bm,AA],152,1.05,hero); put(mu,choir((62,66,69,74),8.2,1.,.2),T('S17'),.12)
stab((26,38,50,57,62,66,69,74),T('S19',.02),2.8,.60); put(mu,cym(3.),T('S19',.02),.8); put(mu,choir((50,57,62,66,69,74,78),3.4,.05,1.4),T('S19',.02),.24)
for t,n in((2.35,69),(2.6,65),(3.2,62)): put(mu,pizz(n,.6),T('S20',t),.18)
w3=[(50,(62,66)),(45,(61,67)),(50,(62,66)),(43,(62,71)),(45,(61,67)),(50,(62,66))]
for b,(r,ns) in enumerate(w3): t=T('S21',1.05)+b*1.02; put(mu,pizz(r,.7),t,.20); [put(mu,pizz(n,.4),t+q*.34,.075,.2) for q in(1,2) for n in ns]
stab((38,50,57,62,66,69,74),T('S21',7.35),.7,.42); put(mu,taiko(),T('S21',7.35),.5); put(mu,ping(98,1.),T('S21',7.75),.12)
# ---------------------------------------------------------------- duck effects and score under the voices
e=np.convolve(np.abs(vo[::50]),np.ones(180)/180,'same'); e=np.clip(e/.04,0,1); d=np.interp(np.arange(N),np.arange(len(e))*50,np.convolve(e,np.hanning(260)/np.hanning(260).sum(),'same'))[:,None]
out=vo[:,None]*1.35+fx*.62*(1-.55*d)+mu*.62*(1-.62*d)
if '--report' in sys.argv:
    R=lambda x,a,b:20*np.log10(np.sqrt(np.mean(np.square(x[a:b])))+1e-9)
    V=vo[:,None]*1.35; B=out-V
    for s in SHOTS:
        for n,t in s.get('vo',[]): a=int(T(s['id'],t)*SR); b=min(a+int(len(load(W+f'vo/{n}.mp3'))),N); print(n,s['id'],'voice %.1f  rest %.1f  margin %.1f'%(R(V,a,b),R(B,a,b),R(V,a,b)-R(B,a,b)),'past shot end %.2f'%(b/SR-T(s['id'])-s['s']))
    print('rms per shot',' '.join('%s %.0f'%(s['id'],R(out,int(T(s['id'])*SR),int(T(s['id'],s['s'])*SR))) for s in SHOTS))
out=np.tanh(out*1.1); out=out[:int(TOTAL*SR)]; out[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',W+'out/mix.wav'],input=out.astype(np.float32).tobytes(),check=True); print(TOTAL,len(out)/SR)
