import bpy
"""Mixes the voices, effects and a bouncy tuba, banjo and whistle tune into one track."""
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
S={k:norm(load(W+f'sfx/{k}.mp3')) for k in('birds','crash','chain','pop','brakes','oink','bell','crunch','rustle','whoosh','clang')}
def first(a,th=.3): return int(np.argmax(np.abs(a)>th))/SR
S['chain']=norm(sec(S['chain'],1.0,14.8))
if '--info' in sys.argv:
    for k,a in S.items(): e=[float(np.abs(a[i:i+SR//4]).max().round(2)) for i in range(0,len(a),SR//4)]; print(k,round(first(a),2),e[:40])
    sys.exit()
def loop(a,d,g0=.3,g1=.3,x=.6):
    k=int(x*SR); n=int(d*SR); o=np.zeros(n+len(a)); p=0
    while p<n: b=fade(a,x,x); o[p:p+len(b)]+=b; p+=len(b)-k
    return fade(o[:n],g0,g1)
city=T('S18'); put(fx,loop(S['birds'],city+.2,.6,.3,1.5),0,.13)
def murmur(d): a=lowpass(rng.normal(size=int(d*SR)),260); return norm(a)*(.8+.2*np.sin(np.arange(len(a))/SR*.9))
put(fx,fade(murmur(TOTAL-city),.3,.5),city,.045)
def chain(s,t0,t1,g,pan=0.,off=0.): put(fx,loop(np.roll(S['chain'],-int(off*SR)),t1-t0,.15,.2),T(s,t0),g,pan)
def thump(f=70,d=.35): t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(f*t+22*(1-np.exp(-t/.04))*.4))*np.exp(-t/.08)
def tick(f=2100,d=.05): t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*f*t)*np.exp(-t/.008)+.5*norm(lowpass(rng.normal(size=len(t)),4000))*np.exp(-t/.006)
def creak(d,f0,f1):          # a dry bearing: short slips whose rate and pitch wander
    t=np.arange(int(d*SR))/SR; r=np.interp(t,[0,d*.5,d],[26,44,20]); ph=np.cumsum(r)/SR; saw=np.exp(-(ph%1)*7); f=np.interp(t,[0,d*.6,d],[f0,f1,f0*.9]); q=2*np.pi*np.cumsum(f)/SR
    return norm((np.sin(q)+.5*np.sin(2.7*q)+.3*np.sin(4.1*q))*saw)*np.sin(np.pi*t/d)**.6
def clop(f=900): t=np.arange(int(.16*SR))/SR; return norm(np.sin(2*np.pi*f*t)*np.exp(-t/.018)+.7*np.sin(2*np.pi*f*.47*t)*np.exp(-t/.03)+.25*norm(lowpass(rng.normal(size=len(t)),3000))*np.exp(-t/.01))
put(fx,S['oink'],T('S01',1.9),.20,-.2); put(fx,fade(sec(S['rustle'],.42,1.3),.01,.2),T('S02',.02),.28)
chain('S04',2.05,7.2,.26,-.1); put(fx,S['bell'],T('S04',.0),.12,.2)
# the topple
for t in(1.9,2.7): put(fx,creak(.5,300,360),T('S05',t),.05)
put(fx,creak(1.0,420,210),T('S05',3.55),.13); cr=S['crash']; put(fx,cr,T('S05',4.68)-first(cr),.62); put(fx,thump(60,.5),T('S05',4.66),.6)
put(fx,S['bell'],T('S06',.05),.10,.3)
chain('S07',0,4.7,.34); chain('S08',0,2.9,.13,.2,5); chain('S09',0,4.0,.16,0,9)
c=S['crunch']
def crunch(t,g=.3,d=.5,pan=0.): e=np.convolve(np.abs(c),np.ones(2000)/2000,'same'); on=np.nonzero(e>.25*e.max())[0]; o=int(rng.choice(on[(on<len(c)-SR)&(on>1500)])); put(fx,fade(c[o-1500:o-1500+int(d*SR)],.004,.12),t,g,pan)
for q,L,g in(('S07',(.9,1.7,3.1,3.9),.10),('S08',(.05,.4,2.6),.34),('S09',(.6,1.4,2.2,3.0),.07),('S16',(.5,.9),.10)): [crunch(T(q,t),g) for t in L]
for i in range(9): put(fx,clop(520),T('S09',.2+.33*i),.06,-.6+.12*i)
put(fx,creak(1.7,520,760),T('S11',.1),.22)
for i in range(7): put(fx,tick(),T('S11',.2+.24*i),.10)
# strain, then the legs
rm=norm(lowpass(rng.normal(size=int(2.6*SR)),80))*np.linspace(0,1,int(2.6*SR))**2; put(fx,rm,T('S13',.05),.30); put(fx,creak(2.2,140,330),T('S13',.4),.10)
p=S['pop']; pp=fade(p[max(0,int((first(p)-.01)*SR)):int((first(p)+.7)*SR)],.002,.2)
def boing(f): t=np.arange(int(.9*SR))/SR; q=2*np.pi*np.cumsum(f*(1+.25*np.exp(-t*4)*np.sin(2*np.pi*13*t)))/SR; return norm((np.sin(q)+.4*np.sin(2*q)+.2*np.sin(3*q))*np.exp(-t*5))
for t,f,pan in((2.62,150,-.2),(3.02,190,.1)): put(fx,pp,T('S13',t),.75,pan); put(fx,thump(85),T('S13',t),.5); put(fx,boing(f),T('S13',t+.02),.20,pan)
put(fx,S['oink'],T('S13',3.62),.35)
for t,f in((.45,820),(.80,960)): put(fx,clop(f),T('S14',t),.45); put(fx,thump(110,.2),T('S14',t),.25)
chain('S15',0,4.0,.38); chain('S16',0,4.3,.26); chain('S17',0,3.2,.22,0,4)
put(fx,fade(S['whoosh'],.05,.1),T('S16',1.3)-first(S['whoosh']),.25); put(fx,S['bell'],T('S16',1.0),.30); put(fx,S['bell'],T('S15',2.9),.22)
chain('S18',0,2.2,.24); b=S['brakes']; put(fx,fade(b[int(max(0,first(b)-.05)*SR):][:int(1.7*SR)],.02,.25),T('S18',1.45),.34)
def dust(d,f): return norm(lowpass(rng.normal(size=int(d*SR)),f))
for i in range(4): put(fx,clop(860 if i%2 else 980),T('S21',1.11+.4545*i),.34,-.2); put(fx,clop(860 if (i+1)%2 else 980),T('S21',1.34+.4545*i),.30,-.1)
# music
hz=lambda n:440*2**((n-69)/12)
def tuba(n,d): t=np.arange(int(d*SR))/SR; f=hz(n)*(1-.012*np.exp(-t*25)); ph=2*np.pi*np.cumsum(f)/SR; return sum(np.sin(ph*k)*g for k,g in((1,1),(2,.55),(3,.30),(4,.14),(5,.07)))*np.minimum(1,t/.02)*np.exp(-t*3)*np.minimum(1,(d-t)/.04)
def banjo(n,d=.5): t=np.arange(int(d*SR))/SR; f=hz(n)*(1+.004*np.exp(-t*40)); q=2*np.pi*np.cumsum(f)/SR; return sum(np.sin(q*k)*np.exp(-t*(7+2.2*k))/k**.7*(1 if k%5 else .2) for k in range(1,11))*np.minimum(1,t/.0012)
def whistle(n,d): t=np.arange(int(d*SR))/SR; f=hz(n)*(1+.007*np.sin(2*np.pi*5.6*t)*np.minimum(1,t/.15)-.05*np.exp(-t*45)); q=2*np.pi*np.cumsum(f)/SR; return (np.sin(q)+.06*np.sin(2*q))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.05)+.015*lowpass(rng.normal(size=len(t)),6000)*np.minimum(1,(d-t)/.05)
CH=[(41,(65,69,72)),(41,(65,69,72)),(46,(65,70,74)),(41,(65,69,72)),(36,(64,67,70)),(41,(65,69,72)),(43,(65,67,71)),(36,(64,67,70))]
ME=[[77,None,81,84],[86,84,81,None],[82,None,86,89],[84,None,None,81],[79,82,81,79],[77,None,81,None],[79,81,79,77],[76,None,72,None]]   # one note per half beat, two per bar pair
def tune(t0,t1,bpm=132,g=1.,mel=True,start=0,stop=True):
    B=60/bpm; b=0
    while t0+b*2*B<t1-.05:
        r,ch=CH[(b+start)%8]; t=t0+b*2*B
        for q,n in((0,r),(1,r-5 if r>40 else r+7)):
            if t+q*B<t1-.05: put(mu,tuba(n,B*.85),t+q*B,.20*g)
        for q in range(8):
            u=t+q*B/4*1.
            if u<t1-.05: put(mu,banjo(ch[(0,2,1,2,0,1,2,1)[q]]+(12 if q in(3,6) else 0),.35),u,(.075 if q%4==2 else .045)*g,.3)
        for q in(1,3):
            if t+q*B/2<t1-.05: put(mu,tick(900,.04),t+q*B/2,.03*g,-.3)
        if mel:
            m=ME[(b+start)%8]
            for q,n in enumerate(m):
                if n and t+q*B/2<t1-.1: put(mu,whistle(n,B/2*(1.9 if q+1<4 and m[q+1] is None or q==3 and False else .95)),t+q*B/2,.055*g,-.25)
        b+=1
def slide(L,t0,g=.18):
    t=0
    for n,d in L: put(mu,tuba(n,d*1.05),t0+t,g); t+=d
tune(T('S01',.0),T('S02',3.55),120,.85); slide(((48,.45),(47,.45),(46,.45),(41,1.0)),T('S03',1.75),.16)
tune(T('S04',.05),T('S04',2.0),120,.6,False); [put(mu,banjo(n,.4),T('S04',2.15)+.21*i,.09,.3) for i,n in enumerate((84,81,77,72,81,77,72,69,77,72,69,65,72,69,65,60,69,65,60,57,65,60,57,53))]   # it runs backwards
tune(T('S05',.05),T('S05',3.4),112,.6,False,4); slide(((41,.35),(36,.9)),T('S06',2.15),.18)
B=60/170
for i in range(11): put(mu,tuba((41,36)[i%2],.3),T('S07',.05)+.42*i,.12); put(mu,banjo(65+(i%3)*4,.3),T('S07',.26)+.42*i,.05,.3)
slide(((46,.4),(45,.4),(44,.4),(43,1.1)),T('S08',1.75),.13)
[put(mu,whistle(n,.42),T('S09',.15)+.47*i,.045,-.3) for i,n in enumerate((77,81,84,81,77,81,84))]; [put(mu,tuba(n,.4),T('S09',.15)+.94*i,.15) for i,n in enumerate((41,36,41,36))]
[put(mu,banjo(n,.9),T('S12',.15)+.0+t,.12,.2) for t,n in((1.45,65),(1.6,69),(1.75,72),(1.9,77),(2.05,81))]; put(mu,whistle(89,.5),T('S12',2.2),.05)
for i in range(18): put(mu,tuba(29+i,.16),T('S13',.1)+.14*i,.07+.006*i)
tune(T('S14',1.0)-0,T('S14',2.7),144,.55,False)
tune(T('S15',.0),T('S18',1.45),152,1.15)
[put(mu,banjo(n,1.2),T('S18',3.15)+.03*i,.13,.2) for i,n in enumerate((53,60,65,69,72))]
[put(mu,banjo(n,1.0),T('S20',.65)+.09*i,.13,.2) for i,n in enumerate((72,77,81,84))]
[put(mu,whistle(n,d),T('S21',t),.06,-.2) for t,n,d in((.05,77,.2),(.28,81,.2),(.51,84,.42))]
for t,ns in((2.92,(41,65,69,72)),(3.14,(36,64,67,72)),(3.36,(41,65,69,77))): put(mu,tuba(ns[0],.3),T('S21',t),.24); [put(mu,banjo(n,.4),T('S21',t)+.004*i,.10,.2) for i,n in enumerate(ns[1:])]
# duck the music and effects under the voices
e=np.convolve(np.abs(vo[::50]),np.ones(180)/180,'same'); e=np.clip(e/.04,0,1); d=np.interp(np.arange(N),np.arange(len(e))*50,np.convolve(e,np.hanning(200)/np.hanning(200).sum(),'same'))
print('rms voice/fx/music',[round(float(np.sqrt(np.mean(x**2))),4) for x in(vo,fx,mu)])
out=vo[:,None]*.95+fx*(1-.35*d[:,None])+.6*mu*(1-.55*d[:,None]); out=np.tanh(out*1.25); out*=.89/np.abs(out).max(); out=out[:int(TOTAL*SR)]; out[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-16:TP=-1.5','-ar','48000',W+'out/mix.wav'],input=out.astype(np.float32).tobytes(),check=True); print(TOTAL,len(out)/SR)
