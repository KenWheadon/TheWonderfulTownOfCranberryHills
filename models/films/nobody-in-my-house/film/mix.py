"""mix.py OUT.wav : NOBODY IN MY HOUSE soundtrack. Voices and recorded effects; all music is made here."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL
SRC=os.path.expanduser('~/w/') if os.path.exists(os.path.expanduser('~/w/vo')) else H+'/'
SR=44100; CARD=3.6; N=int((TOTAL+CARD)*SR); rng=np.random.default_rng(3); T=lambda s,t:START[s]+t
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{SRC}{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
fx,mu,vo=(np.zeros((N,2)) for _ in range(3))
def put(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR)); a=a[-i:] if i<0 else a; i=max(i,0); a=a[:max(0,N-i)]*g; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.004,o=.05): a=a.copy(); n,m=max(1,int(i*SR)),max(1,int(o*SR)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def filt(a,lo=0,hi=20000): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X/(1+(q/hi)**4)*(1-1/(1+(q/max(lo,1))**4)),len(a))
def speed(a,r): return np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a)
S={}
def sfx(n):
    if n not in S: a=load('sfx/'+n); S[n]=a/(abs(a).max()+1e-9)
    return S[n]
def cut(n,s,d,t,g,pan=0.,r=1.,o=.06): a=sfx(n)[int(s*SR):int((s+d)*SR)]; put(fx,fade(speed(a,r) if r!=1 else a,.004,min(o,d/3)),t,g,pan)
SH={s['id']:s for s in SHOTS}; END=lambda i:START[i]+SH[i]['s']
for s in SHOTS:
    for n,t in s.get('vo',[]):
        a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17; put(vo,fade(a,.005,.05),T(s['id'],t),{'z2':1.15,'z7':1.05,'z12':1.15,'z20':1.15,'z10':.85,'z4':.9}.get(n,1.))
# ---- the places
def bed(n,a,b,g,lo=0,hi=20000,fi=.12):
    x=sfx(n)[int(.3*SR):-int(.3*SR)]; L=int((b-a)*SR); k=int(.4*SR); o=x.copy()
    while len(o)<L: y=x.copy(); y[:k]*=np.linspace(0,1,k); o[-k:]*=np.linspace(1,0,k); o=np.concatenate([o[:-k],o[-k:]+y[:k],y[k:]])
    put(fx,fade(filt(o[:L],lo,hi),fi,.12),a,g)
for q in SHOTS:
    a,b=START[q['id']],END(q['id'])
    if q['set']=='yard': bed('birds',a,b,.05,300,9000,.05); bed('street',a,b,.07,0,1500,.05)
    else: bed('room',a,b,.05,0,20000,.05)
def tick_clock(a,b):
    for i,q in enumerate(np.arange(a+.3,b,1.)): cut('tap',.4,.05,q,.08,.4,1.9 if i%2 else 1.6,.03)
tick_clock(START['S13'],END('S13')); tick_clock(START['S20'],END('S29')); tick_clock(START['S31'],END('S31'))
def crawl(i,a,b,g=.32): bed('slime',T(i,a),T(i,b),g,60,7000,.1)
crawl('S16',1.6,5.,.22); crawl('S17',0,4.,.20); crawl('S22',0,.7); crawl('S30',0,3.8,.40); crawl('S36',2.5,5.6,.40)
def boing(t,up=1,g=.12):     # stalks shooting up
    x=np.arange(int(.34*SR))/SR; f=(260+520*np.minimum(1,x/.16)**.7) if up else (760-420*np.minimum(1,x/.2)); put(fx,fade(np.sin(2*np.pi*np.cumsum(f*(1+.05*np.sin(2*np.pi*17*x)*np.exp(-x*6)))/SR)*np.exp(-x*9),.003,.08),t,g)
def blink(t,g=.05): x=np.arange(int(.05*SR))/SR; put(fx,fade(np.sin(2*np.pi*np.cumsum(900-7000*x)/SR)*np.exp(-x*70),.001,.02),t,g)
boing(T('S22',.65)); boing(T('S33',.05),1,.10); [blink(T(i,b)) for i,b in(('S13',3.9),('S24',1.2),('S24',3.0),('S28',.4),('S34',.5),('S34',2.5),('S08',4.6),('S20',2.55))]
# ---- him: heels, chains, cane, doors
def steps(i,L,g=.5,r=1.05,p=0.): [cut('boots',2.05,.3,T(i,q),g,p,r+.04*(k%2)) for k,q in enumerate(L)]
def gold(i,a,b,g=.30): x=sfx('jingle'); n=int((b-a)*SR); x=np.tile(x,2)[int(.3*SR):int(.3*SR)+n]; put(fx,fade(filt(x,500),.03,.12),T(i,a),g)
steps('S01',np.arange(.25,4.5,.62),.40,1.); gold('S01',0,4.6,.13); [cut('tap',.4,.10,T('S01',q),.35,.1,1.2,.05) for q in np.arange(.5,4.5,1.24)]
run=lambda a,b,d=.33:np.arange(a,b,d)
def dash(i,a,b,g=.5): steps(i,run(a,b),g); gold(i,a,b,.34*g/.5)
dash('S03',.1,1.8); dash('S11',.05,1.5,.6); dash('S18',.1,1.6); dash('S33',.1,1.55); dash('S35',.0,1.7); dash('S36',.0,2.1,.5)
for i in('S04','S12','S19'): dash(i,.3,1.55); put(fx,fade(sfx('kick')[:int(1.6*SR)],.001,.3),T(i,.0),.95); cut('whoosh',.6,.35,T(i,.25),.16,0,1.2,.1)
for i,t,g in(('S03',1.25,.35),('S11',.9,.30),('S18',.0,.5),('S33',.0,.5)): put(fx,fade(sfx('kick')[:int(1.2*SR)],.001,.4),T(i,t),g)
gold('S02',.85,1.4,.25); gold('S14',.3,.8,.25); gold('S20',1.3,1.8,.18); gold('S08',.6,1.2,.18); gold('S16',.4,.9,.18); gold('S17',4.0,4.6,.25); gold('S32',.25,.8,.30); gold('S07',0,1.,.25); gold('S06',0,.5,.2)
for i,t,g in(('S02',.80,.30),('S10',1.5,.30),('S17',4.05,.28),('S21',1.75,.22),('S32',2.05,.30)): put(fx,fade(sfx('bray')[:int(1.1*SR)],.01,.3),T(i,t),g)
# ---- everything else
cut('cards',.75,.14,T('S05',.10),.5,-.2,.6,.06); cut('tap',.4,.14,T('S05',.32),.7,.2,.6,.06); [cut('tap',.4,.06,T('S05',q),.16,p,1.7,.03) for q,p in((.9,-.3),(1.3,.3))]
cut('tap',.4,.12,T('S06',.05),.5,.1,2.4,.06); cut('whoosh',.6,.3,T('S06',0),.12,0,1.4,.1); cut('thud',.18,.4,T('S07',.12),.7,0,1.,.1); cut('rustle',.8,.4,T('S07',.2),.3)
cut('chain',.4,.2,T('S13',2.36),.35,.2,1.7); cut('tap',.4,.10,T('S13',2.5),1.0,.2,1.4,.05); cut('tap',.4,.10,T('S13',2.92),1.0,.2,1.7,.05); cut('rustle',.8,.3,T('S13',.4),.15); cut('whoosh',.6,.3,T('S14',.35),.16,0,1.3,.1)
[cut('tap',.4,.13,T('S31',q),.7,-.3,.75,.05) for q in(1.62,2.12,2.62)]; cut('rustle',.8,.3,T('S17',4.1),.3,.2); cut('rustle',.8,.3,T('S31',.8),.2,-.2)
def ding(t,g): x=np.arange(int(.8*SR))/SR; put(fx,sum(a*np.sin(2*np.pi*f*x)*np.exp(-x*k) for f,a,k in((1568,.6,6),(3136,.3,9),(4700,.12,14))),t,g)
for s in SHOTS:
    if 'card' in s: t=T(s['id'],s['card'][2]); cut('tap',.4,.10,t,.5,0,1.1,.05); ding(t+.55,.10)
# ---- music: a 1980s strut in E minor, all made here
hz=lambda m:440*2**((m-69)/12)
def pluck(m,d,br=.5,dec=.9965):
    n=int(SR/hz(m)); L=int(d*SR); o=np.empty(L); buf=filt(rng.normal(size=max(n,16)*4),0,2500+6000*br)[:n]; buf/=abs(buf).max()+1e-9; k=0
    while k<L: m_=min(n,L-k); o[k:k+m_]=buf[:m_]; buf=dec*(.5*buf+.5*np.roll(buf,1)) if br<.8 else dec*(.78*buf+.22*np.roll(buf,1)); k+=n
    return fade(o,.001,.04)
def reed(m,d,v=1.):       # a low clarinet, up to no good
    x=np.arange(int(d*SR))/SR; f=hz(m)*(1+.004*np.sin(2*np.pi*5.2*x)*np.clip((x-.12)/.2,0,1)); p=2*np.pi*np.cumsum(f)/SR; a=np.sin(p)+.42*np.sin(3*p)+.22*np.sin(5*p)+.10*np.sin(7*p)+.03*np.sin(2*p); return fade(filt(a+.02*rng.normal(size=len(x)),80,2600)*(.75+.25*np.exp(-x*5))*v,.025,.06)
def vibes(m,d=1.4): x=np.arange(int(d*SR))/SR; return fade((np.sin(2*np.pi*hz(m)*x)+.25*np.sin(2*np.pi*4*hz(m)*x)*np.exp(-x*9))*np.exp(-x*2.6)*(1+.25*np.sin(2*np.pi*5*x)),.002,.2)
def snap(): x=np.arange(int(.06*SR))/SR; return fade(filt(rng.normal(size=len(x)),1400,5200)*np.exp(-x*75),.001,.02)
def hat(l=.05): return fade(filt(rng.normal(size=int(l*SR)),6000,15000)*np.exp(-np.arange(int(l*SR))/SR*60),.001,.02)

def saw(f,L): x=np.arange(L)/SR; return 2*((f*x)%1)-1
def sbass(m,d):         # slap synth bass
    L=int(d*SR); x=np.arange(L)/SR; a=np.sign(np.sin(2*np.pi*hz(m)*x))*.5+saw(hz(m)*1.004,L)*.6; lo=filt(a,30,420); br=filt(a,30,2400); return fade((lo+br*np.exp(-x*16)*.8)*np.exp(-x*2.2),.002,.03)
def kik(): x=np.arange(int(.28*SR))/SR; return fade(np.sin(2*np.pi*np.cumsum(48+120*np.exp(-x*38))/SR)*np.exp(-x*11),.001,.04)
def snr():              # big gated snare
    x=np.arange(int(.26*SR))/SR; return fade((filt(rng.normal(size=len(x)),400,8000)*.5+.5*np.sin(2*np.pi*190*x)*np.exp(-x*30))*np.where(x<.19,1.-.9*x/.19*.5,np.exp(-(x-.19)*90)*.5),.001,.02)
def clav(m,d=.16,w=1200): L=int(d*SR); x=np.arange(L)/SR; a=filt(saw(hz(m),L)*np.exp(-x*9),250,w+1800); return fade(a,.001,.03)
def brass(ms,d,g=1.):   # stab
    L=int(d*SR); x=np.arange(L)/SR; a=sum(saw(hz(m)*q,L) for m in ms for q in(.997,1.003)); return fade(filt(a,180,1400+2400*g)*np.minimum(1,x/.02)*(.55+.45*np.exp(-x*6))/len(ms),.008,.06)
def lead(m,d): L=int(d*SR); x=np.arange(L)/SR; f=hz(m)*(1+.006*np.sin(2*np.pi*5.5*x)*np.clip((x-.12)/.15,0,1)); return fade(filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.6,150,2600),.01,.05)
KI,SN,HT,HO_=kik(),snr(),hat(.05),hat(.14)
BL=[(0,28),(.75,28),(1.5,40),(2.,31),(2.75,33),(3.25,34),(3.5,35)]; BL2=[(0,33),(.75,33),(1.5,45),(2.,31),(2.75,31),(3.25,30),(3.5,29)]
CH=[(.5,(64,67,71)),(1.75,(64,67,74)),(2.5,(62,67,71)),(3.75,(64,69,73))]
MEL=[(0,76,.45),(.75,79,.2),(1,76,.2),(1.5,74,.45),(2.5,71,.9),(4,69,.45),(4.75,71,.2),(5,74,.45),(6,76,1.4)]
def groove(L,bpm=102,mel=1,br=1,dr=1,cl=1,start=0):
    B=60/bpm; o=np.zeros((int(L*SR)+3*SR,2))
    def ad(a,t,g,p=0.):
        i=int(round(t*SR))
        if 0<=i<int(L*SR): a=a[:len(o)-i]; o[i:i+len(a),0]+=a*g*(1-max(0,p)); o[i:i+len(a),1]+=a*g*(1+min(0,p))
    for bar in range(-1,int(L/(4*B))+2):
        z=lambda q:(bar*4+q-start)*B
        for q,m in(BL2 if bar%4==3 else BL): ad(sbass(m,.42*B*1.6),z(q),.42)
        if dr:
            for q in(0,1.75,2.5): ad(KI,z(q),.75)
            for q in(1,3): ad(SN,z(q),.34)
            for k in range(8): ad(HO_ if k==7 else HT,z(k*.5),.10 if k%2 else .06,-.3)
        if cl: [ad(clav(m-12,.15),z(q),.09,.4) for q,c in CH for m in c]
        if br and bar%2==1: [ad(brass((64,67,71,76),d*B),z(q),.20,-.25) for q,d in((2.5,.22),(3.,.22),(3.5,.45))]
        if mel and bar%2==0: [ad(lead(m,d*B),z(q),.10,.1) for q,m,d in MEL]
    return o[:int(L*SR)]
def chase(L,bpm=164,up=0):
    B=60/bpm; o=np.zeros((int(L*SR)+2*SR,2))
    def ad(a,t,g,p=0.):
        i=int(round(t*SR))
        if 0<=i<int(L*SR): a=a[:len(o)-i]; o[i:i+len(a),0]+=a*g*(1-max(0,p)); o[i:i+len(a),1]+=a*g*(1+min(0,p))
    for b in range(int(L/B)+1):
        for k in(0,.5): ad(sbass((28,28,31,33,34,33,31,30)[b%8]+(12 if k else 0)+up,.4*B),(b+k)*B,.40); ad(HT,(b+k)*B,.10,-.3)
        ad(KI,b*B,.6)
        if b%2: ad(SN,b*B,.30)
        if b%4==0: ad(brass((64+up,67+up,70+up),.3*B),b*B,.17,-.2)
        if b%4==2: ad(brass((65+up,68+up,71+up),.3*B),(b+.5)*B,.17,.2)
    return o[:int(L*SR)]
def lay(x,a,g,i=.01,o=.05): x=x.copy()*g; m,k=int(o*SR),int(i*SR); x[-m:]*=np.linspace(1,0,m)[:,None]; x[:k]*=np.linspace(0,1,k)[:,None]; j=int(a*SR); x=x[:N-j]; mu[j:j+len(x)]+=x
def stab(t,ms=(52,58,64,70),g=.26,d=.5): put(mu,brass(ms,d),t,g); put(mu,KI,t,.7); put(mu,SN,t,.28)          # the needle comes off the record
def relief(t,g=.075): [put(mu,vibes(m,2.6),t+.05*k,g,.1) for k,m in enumerate((52,59,64,68,71,75))]
def tag(t,g=.5): lay(groove(1.18,102,0,0,1,1,start=2.),t,g,.005,.02); stab(t+1.18,(52,56,59,64),.22,.35)       # that's his house
def play(i,a,j,b,g=.52,**k): x,y=T(i,a),T(j,b); lay(groove(y-x,**k),x,g,.01,.02)
def flee(i,a,j,b,g=.46,**k): x,y=T(i,a),T(j,b); lay(chase(y-x,**k),x,g,.005,.03)
def sly(t,ns=((64,.0),(67,.12),(70,.24)),g=.07): [put(mu,vibes(m+12,1.6),t+d,g,.2) for m,d in ns]
play('S01',.02,'S02',.90,.60); stab(T('S02',.90)); flee('S03',0,'S04',.80); stab(T('S04',.02),g=.22)
flee('S04',1.9,'S08',.45,.36,up=1); relief(T('S08',.75)); tag(T('S09',1.05)-.0,.42)
play('S10',.02,'S10',1.5,.50); stab(T('S10',1.55)); flee('S11',0,'S12',.50); stab(T('S12',.02),g=.22)
[put(mu,sbass(m,.5),T('S13',q),.22) for q,m in((.2,28),(.9,31),(1.6,30),(2.0,29))]; relief(T('S13',3.3),.04); stab(T('S14',.35),g=.28); play('S15',1.35,'S15',4.2,.42,mel=0,br=0); relief(T('S16',.45)); tag(T('S16',4.95),.42)
play('S17',.02,'S17',4.0,.34,bpm=88,mel=1,br=0); stab(T('S17',4.05)); flee('S18',0,'S19',.65); stab(T('S19',.02),g=.22)
relief(T('S20',3.6),.04); relief(T('S21',.3)); stab(T('S22',.66),g=.22)
sly(T('S24',2.6)); relief(T('S25',.3),.06); sly(T('S26',1.45),((71,0),(70,.12),(64,.24))); sly(T('S28',1.45)); relief(T('S29',.9),.05)
play('S30',.02,'S30',3.78,.44,bpm=96,mel=0,br=0); play('S31',.02,'S31',2.7,.32,bpm=88,mel=1,br=0); [put(mu,sbass(m,.6),T('S31',q),.2) for q,m in((3.2,29),(5.0,28))]; stab(T('S32',.35),g=.28)
flee('S33',0,'S33',1.5); stab(T('S33',1.5),g=.18); sly(T('S34',2.05)); flee('S35',.0,'S36',2.35,.44,up=1); stab(T('S36',2.38),g=.18)
lay(groove(TOTAL+CARD-.9-T('S36',2.75),102,1,1),T('S36',2.75),.55,.01,.05); stab(TOTAL+CARD-.9,(52,56,59,64),.28,.7)
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
ins=np.zeros(N)
for q in SHOTS:
    if q['set']=='pad': ins[int(START[q['id']]*SR):int(END(q['id'])*SR)]=1
ins=ins[:,None]; vv=room(vo,.35,.13)*ins+room(vo,.2,.03)*(1-ins)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*1.7*(1-.35*duck)+room(mu,.3,.10)*.75*(1-.45*duck)+vv; out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: a,b=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),("fx",fx*1.2),('music',mu*.75))),end=' | ')
