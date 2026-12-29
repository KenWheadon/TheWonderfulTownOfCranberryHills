"""mix.py OUT.wav : voices, effects and the tuba, banjo and whistle tune of LUNCH RUN. Voices are lifted, everything else steps back under them."""
import sys,os,math,subprocess,numpy as np
from scipy.signal import butter,sosfiltfilt,sosfilt
os.environ.setdefault('X','1'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from film import SHOTS,START,TOTAL
SR=44100; W='~/w/'; N=int((TOTAL+.2)*SR); rng=np.random.default_rng(1)
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
vo=np.zeros(N); fx=np.zeros((N,2)); mu=np.zeros((N,2)); T=lambda s,t=0:START[s]+t; LEN={s['id']:s['s'] for s in SHOTS}
def put(b,a,t,g=1.,pan=0.):
    i=int(t*SR)
    if i<0: a=a[-i:]; i=0
    a=a[:max(0,N-i)]*g
    if b.ndim==1: b[i:i+len(a)]+=a
    else: b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.01,o=.05): a=a.copy(); n=max(1,min(len(a)//2,int(i*SR))); m=max(1,min(len(a)//2,int(o*SR))); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
norm=lambda a:a/(np.abs(a).max()+1e-9); sec=lambda a,x,y:a[int(x*SR):int(y*SR)]
def bp(a,lo,hi,o=2): return sosfiltfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),a,axis=0)
def lp(a,f,o=2): return sosfiltfilt(butter(o,f,'low',fs=SR,output='sos'),a,axis=0)
def hp(a,f,o=2): return sosfiltfilt(butter(o,f,'high',fs=SR,output='sos'),a,axis=0)
def voice(a,lift=1.):
    """cut the rumble, lift the consonants, even out the loud and quiet words"""
    a=hp(a,95); a=a+.45*bp(a,2300,5200); e=np.sqrt(np.convolve(a*a,np.ones(int(.03*SR))/int(.03*SR),'same'))+1e-5; r=np.percentile(e,92); g=np.where(e>.45*r,(e/(.45*r))**-.45,1.); g=np.convolve(g,np.hanning(800)/np.hanning(800).sum(),'same'); a=a*g; return a/np.sqrt(np.mean(a[np.abs(a)>.02*np.abs(a).max()]**2))*.15*lift
LIFT=dict(d1=1.0,v1=1.0,p9=.5)
for s in SHOTS:
    for n,t in s['vo']: put(vo,voice(load(W+f'vo/{n}.mp3'),LIFT.get(n,1.05)),T(s['id'],t))
S={k[:-4]:norm(load(W+'sfx/'+k)) for k in sorted(os.listdir(W+'sfx'))}
def first(a,th=.3): return int(np.argmax(np.abs(a)>th))/SR
def hit(k,d=1.,pre=.01,th=.3,out=.15): a=S[k]; o=first(a,th); return fade(sec(a,max(0,o-pre),o+d),.003,out)
if '--info' in sys.argv:
    for k,a in S.items(): e=[float(np.abs(a[i:i+SR//4]).max().round(1)) for i in range(0,len(a),SR//4)]; print(k,round(len(a)/SR,1),round(first(a),2),e[:28])
    sys.exit()
def loop(a,d,g0=.3,g1=.3,x=.6):
    k=int(x*SR); n=int(d*SR); o=np.zeros(n+len(a)); p=0
    while p<n: b=fade(a,x,x); o[p:p+len(b)]+=b; p+=len(b)-k
    return fade(o[:n],g0,g1)
CH_=norm(sec(S['chain'],1.0,14.8))
def chain(s,t0,t1,g,pan=0.,off=0.): put(fx,loop(np.roll(CH_,-int(off*SR)),t1-t0,.08,.08),T(s,t0),g,pan)
tt=lambda d:np.arange(int(d*SR))/SR
def thump(f=70,d=.35): t=tt(d); return np.sin(2*np.pi*(f*t+22*(1-np.exp(-t/.04))*.4))*np.exp(-t/.08)
def tick(f=2100,d=.05): t=tt(d); return np.sin(2*np.pi*f*t)*np.exp(-t/.008)+.5*norm(lp(rng.normal(size=len(t)),4000))*np.exp(-t/.006)
def creak(d,f0,f1):
    t=tt(d); r=np.interp(t,[0,d*.5,d],[26,44,20]); ph=np.cumsum(r)/SR; saw=np.exp(-(ph%1)*7); f=np.interp(t,[0,d*.6,d],[f0,f1,f0*.9]); q=2*np.pi*np.cumsum(f)/SR; return norm((np.sin(q)+.5*np.sin(2.7*q)+.3*np.sin(4.1*q))*saw)*np.sin(np.pi*t/d)**.6
def clop(f=900): t=tt(.16); return norm(np.sin(2*np.pi*f*t)*np.exp(-t/.018)+.7*np.sin(2*np.pi*f*.47*t)*np.exp(-t/.03)+.25*norm(lp(rng.normal(size=len(t)),3000))*np.exp(-t/.01))
def boing(f): t=tt(.9); q=2*np.pi*np.cumsum(f*(1+.25*np.exp(-t*4)*np.sin(2*np.pi*13*t)))/SR; return norm((np.sin(q)+.4*np.sin(2*q)+.2*np.sin(3*q))*np.exp(-t*5))
def wind(d,g0=.2,g1=.2): t=tt(d); a=bp(rng.normal(size=len(t)),250,1400); return fade(norm(a)*(.75+.25*np.sin(t*5.1+1)*np.sin(t*2.3)),g0,g1)
def gliss(f0,f1,d): t=tt(d); f=f0*(f1/f0)**(t/d)*(1+.012*np.sin(2*np.pi*7*t)); q=2*np.pi*np.cumsum(f)/SR; return fade(np.sin(q)+.08*np.sin(2*q),.02,.05)
def honk(f=310,d=.22): t=tt(d); q=2*np.pi*np.cumsum(f*(1-.10*t/d))/SR; return fade(norm(sum(np.sin(q*k)/k**.6 for k in range(1,9)))*np.minimum(1,t/.012),.004,.05)
def snap(): t=tt(.09); return norm(bp(rng.normal(size=len(t)),900,3800)*np.exp(-t/.010)+.8*np.sin(2*np.pi*620*t)*np.exp(-t/.016))
def fwip(d=.25): t=tt(d); return norm(bp(rng.normal(size=len(t)),500,4200))*np.sin(np.pi*t/d)**2
hz=lambda n:440*2**((n-69)/12)
def tuba(n,d): t=tt(d); f=hz(n)*(1-.012*np.exp(-t*25)); ph=2*np.pi*np.cumsum(f)/SR; return sum(np.sin(ph*k)*g for k,g in((1,1),(2,.55),(3,.30),(4,.14),(5,.07)))*np.minimum(1,t/.02)*np.exp(-t*3)*np.minimum(1,(d-t)/.04)
def banjo(n,d=.5): t=tt(d); f=hz(n)*(1+.004*np.exp(-t*40)); q=2*np.pi*np.cumsum(f)/SR; return sum(np.sin(q*k)*np.exp(-t*(7+2.2*k))/k**.7*(1 if k%5 else .2) for k in range(1,11))*np.minimum(1,t/.0012)
def whistle(n,d): t=tt(d); f=hz(n)*(1+.007*np.sin(2*np.pi*5.6*t)*np.minimum(1,t/.15)-.05*np.exp(-t*45)); q=2*np.pi*np.cumsum(f)/SR; return (np.sin(q)+.06*np.sin(2*q))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.05)
CH=[(41,(65,69,72)),(41,(65,69,72)),(46,(65,70,74)),(41,(65,69,72)),(36,(64,67,70)),(41,(65,69,72)),(43,(65,67,71)),(36,(64,67,70))]
ME=[[77,None,81,84],[86,84,81,None],[82,None,86,89],[84,None,None,81],[79,82,81,79],[77,None,81,None],[79,81,79,77],[76,None,72,None]]
def tune(t0,t1,bpm=132,g=1.,mel=True,start=0,up=0):
    Bt=60/bpm; b=0
    while t0+b*2*Bt<t1-.05:
        r,ch=CH[(b+start)%8]; t=t0+b*2*Bt
        for q,n in((0,r),(1,r-5 if r>40 else r+7)):
            if t+q*Bt<t1-.05: put(mu,tuba(n+up,Bt*.85),t+q*Bt,.20*g)
        for q in range(8):
            u=t+q*Bt/4
            if u<t1-.05: put(mu,banjo(ch[(0,2,1,2,0,1,2,1)[q]]+up+(12 if q in(3,6) else 0),.35),u,(.075 if q%4==2 else .045)*g,.3)
        for q in(1,3):
            if t+q*Bt/2<t1-.05: put(mu,tick(900,.04),t+q*Bt/2,.03*g,-.3)
        if mel:
            m=ME[(b+start)%8]
            for q,n in enumerate(m):
                if n and t+q*Bt/2<t1-.1: put(mu,whistle(n+up,Bt/2*(1.9 if q+1<4 and m[q+1] is None else .95)),t+q*Bt/2,.050*g,-.25)
        b+=1
def slide(L,t0,g=.18):
    t=0
    for n,d in L: put(mu,tuba(n,d*1.05),t0+t,g); t+=d
def hitc(t,g=1.,ns=(41,65,69,77)): put(mu,tuba(ns[0],.45),t,.26*g); [put(mu,banjo(n,.7),t+.004*i,.12*g,.2) for i,n in enumerate(ns[1:])]
# ---- 1 the road
put(fx,loop(S['birds'],T('S03',1.6),.2,.8,1.5),0,.11); put(fx,S['bell'],T('S01',.12),.14,-.1); tune(T('S01',.05),T('S01',2.5),120,.75); put(fx,fade(S['oink'],.005,.05),T('S01',1.05),.26,-.1)
# ---- 2 pop, pop, away
put(fx,creak(.34,160,330),T('S03',.02),.16)
for t,f,pan in((.36,150,-.2),(.70,190,.1)): put(fx,hit('pop',.6,out=.2),T('S03',t),.72,pan); put(fx,thump(85),T('S03',t),.5); put(fx,boing(f),T('S03',t+.02),.20,pan)
for t,f in((1.10,820),(1.36,960)): put(fx,clop(f),T('S03',t),.34)
b=S['brakes']; put(fx,fade(sec(b,first(b),first(b)+.38),.02,.12),T('S03',1.40),.20); put(fx,fwip(.5),T('S03',1.62),.24,.2); chain('S03',1.7,2.9,.30)
tune(T('S03',1.66),T('S05',.92),152,1.05,True); chain('S04',0,2.5,.34); put(fx,wind(2.5),T('S04'),.05); put(fx,S['bell'],T('S04',1.95),.20,.1)
# ---- 3 the shopping
def dash(s,t0,t1,g=.30): chain(s,0,LEN[s] if t1 is None else t1,.16); put(fx,fwip(.5),T(s,t0-.22),g)
dash('S05',.98,1.5,.14); put(fx,fade(S['yank'],.005,.1)[int(max(0,first(S['yank'])-.02)*SR):][:int(.8*SR)],T('S05',.98),.45); put(fx,fwip(.45),T('S05',1.0),.4,.3); put(fx,gliss(620,1250,.30),T('S05',1.10),.07); put(fx,gliss(1250,240,.36),T('S05',1.46),.08)
put(fx,thump(62,.5),T('S05',1.87),.7); put(fx,hit('impact',.5),T('S05',1.87),.30); put(fx,honk(330,.16),T('S05',1.90),.16,-.1); put(fx,honk(250,.24),T('S05',2.10),.13,-.1); [put(fx,tick(1500+300*i,.03),T('S05',1.95+.06*i),.07,.2) for i in range(5)]
hitc(T('S05',1.87),.8); slide(((46,.22),(45,.22),(44,.24)),T('S05',2.18),.15)
tune(T('S07',0),T('S07',.90),152,.75,False,4); dash('S07',.92,1.6); put(fx,hit('scrape',.35,out=.12),T('S07',.86),.26); put(fx,hit('clang',1.2,out=.5),T('S07',.94),.40,.1); [put(fx,clop(520),T('S07',1.72+.31*i),.16) for i in range(3)]; slide(((41,.22),(36,.40)),T('S07',1.62),.16)
tune(T('S08',0),T('S09',2.55),152,.85,True,2); chain('S08',0,2.3,.20); put(fx,fwip(.45),T('S08',.62),.30); qk=S['quack']; qs=hit('quack',.42,out=.1); put(fx,qs,T('S08',.60),.18,.3); put(fx,qs,T('S08',1.86),.30,.1)
chain('S09',0,2.6,.26); [put(fx,creak(.5,300+40*i,420),T('S09',.2+.64*i),.10,(-1)**i*.3) for i in range(4)]; [put(fx,hit('clang',.25,out=.15),T('S09',.52+.65*i),.07,-.2) for i in range(3)]; put(fx,qs,T('S09',1.35),.24,-.2)
# ---- 4, 5 the question
put(fx,wind(2.35),T('S10'),.09); chain('S10',0,2.35,.12); chain('S11',0,2.3,.14); put(fx,wind(2.3),T('S11'),.05); slide(((41,.42),(40,.42),(39,.42)),T('S11',.35),.11); [put(mu,banjo(n,.5),T('S11',1.62)+.10*i,.06,.2) for i,n in enumerate((65,68,71))]
put(fx,fade(sec(b,first(b),first(b)+1.25),.01,.25),T('S12',.0),.42); put(fx,thump(80),T('S12',1.05),.35); put(fx,hit('clang',.4,out=.2),T('S12',1.0),.10)
put(fx,S['bell'],T('S13',1.42),.22,.1); [put(mu,banjo(n,1.0),T('S13',2.95)+.07*i,.11,.2) for i,n in enumerate((65,69,72,77,81))]; put(fx,qs,T('S13',3.02),.16,-.3)
# ---- 6 the sandwich
chain('S14',0,2.3,.20); put(fx,creak(.3,200,380),T('S14',.05),.10); put(fx,fwip(.45),T('S14',.36),.45); put(fx,gliss(420,1050,.42),T('S14',.40),.06); put(fx,gliss(1050,330,.38),T('S14',.84),.06); put(fx,qs,T('S14',.62),.22,-.1); put(fx,thump(66,.5),T('S14',1.22),.8); put(fx,hit('thud',.5),T('S14',1.22),.40); put(fx,fwip(.2),T('S14',1.24),.3); hitc(T('S14',1.24),.9)
tune(T('S14',1.62),T('S16',2.72),168,1.15,True,0,0); chain('S15',0,2.9,.34); chain('S16',.71,2.9,.28,0,4); put(fx,wind(5.1,.3,.1),T('S15'),.13); put(fx,S['bell'],T('S15',.55),.20,.2); put(fx,qs,T('S15',2.1),.22,-.2); put(fx,fwip(.7),T('S16',1.95),.55,.3); put(fx,S['bell'],T('S16',.9),.16)
# ---- 7 he is in it
for s in('S17','S18','S19','S20'): chain(s,0,LEN[s],.085)
for t in(.45,.60,.75,1.10,1.25,1.40,1.76,1.92,2.08): put(fx,snap(),T('S17',t),.24)
for i in range(6): put(mu,tuba((41,36)[i%2],.3),T('S17',.08)+.42*i,.13); put(mu,banjo(65+(i%3)*4,.3),T('S17',.29)+.42*i,.05,.3)
rm=fade(norm(lp(rng.normal(size=int(1.35*SR)),85))*np.linspace(.1,1,int(1.35*SR))**2,.02,.01); put(fx,rm,T('S18',.06),.26); put(fx,creak(1.1,140,330),T('S18',.25),.07); [put(mu,tuba(29+i,.16),T('S18',.1)+.14*i,.05+.006*i) for i in range(9)]
put(fx,hit('pop',.6,out=.2),T('S18',1.42),.8); put(fx,thump(85),T('S18',1.42),.55); put(fx,boing(170),T('S18',1.44),.24); put(fx,boing(120),T('S18',1.62),.10); put(fx,qs,T('S18',1.62),.20,-.3); [put(mu,banjo(n,.8),T('S18',2.12)+.10*i,.10,.2) for i,n in enumerate((65,69,72,77,81,84))]
[put(mu,banjo(n,.6),T('S20',.42)+.17*i,.075,.2) for i,n in enumerate((72,70,69,65))]; slide(((41,.30),(40,.34)),T('S20',1.10),.10)
hitc(T('S20',LEN['S20']+.16),.75,(29,53,57,60))
# ---- everything steps back under the voices, most of all where the consonants are
e=np.convolve(np.abs(vo[::50]),np.ones(180)/180,'same'); e=np.clip(e/.03,0,1); e=np.maximum.reduce([np.roll(e,k) for k in(-90,-45,0,45,90)]); d=np.interp(np.arange(N),np.arange(len(e))*50,np.convolve(e,np.hanning(180)/np.hanning(180).sum(),'same'))[:,None]
print('rms voice/fx/music',[round(float(np.sqrt(np.mean(x**2))),4) for x in(vo,fx,mu)]); on=d[:,0]>.8; bed=fx*.9*(1-.55*d)+.62*mu*(1-.62*d); mid=bp(bed,900,4500,1); bed=bed-mid*.45*d; print('during speech, voice over bed dB',round(float(20*np.log10(np.sqrt(np.mean(vo[on]**2))/np.sqrt(np.mean(bed[on]**2)))),1))
for s in SHOTS:
    for n,t in s['vo']: a=int(T(s['id'],t)*SR); L=len(load(W+f'vo/{n}.mp3')); print(n,'voice over bed %.1f dB'%(20*np.log10(np.sqrt(np.mean(vo[a:a+L]**2))/np.sqrt(np.mean(bed[a:a+L]**2)))),end='; ')
out=vo[:,None]*1.0+bed; out=np.tanh(out*1.15)/1.15; out=out[:int(TOTAL*SR)]; cut=int((TOTAL-1.0)*SR); print()
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print(TOTAL,len(out)/SR)
