"""mix.py OUT.wav : PORTABLE soundtrack. Voices and recorded effects, with the game's chip music and the stings made here."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL,OOH
SR=44100; N=int(TOTAL*SR); rng=np.random.default_rng(3); T=lambda s,t:START[s]+t
def load(p):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float); return a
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
def cut(n,s,d,t,g,pan=0.,r=1.,o=.06,b=None):
    a=sfx(n)[int(s*SR):int((s+d)*SR)]; put(fx if b is None else b,fade(speed(a,r) if r!=1 else a,.004,min(o,d/3)),t,g,pan)
# ---- voices
for s in SHOTS:
    for n,t in s.get('vo',[]):
        a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17
        if n=='p5': a=filt(a,120,5200)
        put(vo,fade(a,.005,.05),T(s['id'],t),1. if n!='k1' else 1.1)
# ---- the game: chip music and coin sounds from two big speakers
def sq(m,d,duty=.25,v=1.): t=np.arange(int(d*SR))/SR; f=440*2**((m-69)/12); return fade(np.where((t*f)%1<duty,1.,-1.)*np.exp(-t*5)*v,.002,.01)
def tri(m,d): t=np.arange(int(d*SR))/SR; f=440*2**((m-69)/12); return fade(2*abs(2*((t*f)%1)-1)-1,.002,.01)
E8=.125; MEL=[72,0,76,79,0,76,72,74,77,0,81,77,74,0,71,0,72,76,79,84,0,79,76,0,77,74,71,74,72,0,0,0]; BAS=[48,55,48,55,53,60,55,62]
def chip(L,g=1.):
    b=np.zeros(int(L*SR)+SR)
    for i in range(int(L/E8)):
        m=MEL[i%32]; k=int(i*E8*SR)
        if m: a=sq(m,.12); b[k:k+len(a)]+=a*.5
        a=tri(BAS[(i//4)%8]-(0 if i%2 else 0),.11); b[k:k+len(a)]+=a*.55
        if i%2: a=fade(filt(rng.normal(size=int(.03*SR)),4000),.001,.02); b[k:k+len(a)]+=a*.10
    return b[:int(L*SR)]*g
def coin(): return np.concatenate([sq(83,.07,.5),sq(88,.32,.5)])
def boing(): t=np.arange(int(.18*SR))/SR; return fade(np.where((np.cumsum(260+1900*t)/SR)%1<.5,1.,-1.)*np.exp(-t*7),.002,.03)
g=filt(chip(T('S05',0)),180,7000); env=np.ones(len(g)); tt=np.arange(len(g))/SR
env*=np.interp(tt,[0,T('S01',.15),T('S01',.3),T('S02',0),T('S02',.05),T('S03',0),T('S03',.1),T('S05',0)],[.75,.75,.42,.42,1.,1.,.40,.45]); put(mu,g*env,0,.10)
for i in range(4): put(mu,filt(coin(),180,7000),T('S02',.25+.62*i),.07,(-.3,.3)[i%2])
for t in(.6,1.7): put(mu,filt(boing(),150,6000),T('S02',t),.06)
c=sfx('clicks')/1.; put(fx,fade(c,.05,.3),T('S01',0),.30); put(fx,fade(c,.02,.3),T('S02',0),.5)
# ---- weight and rubber
cut('creak',.3,2.3,T('S02',.2),.35,0); cut('creak',.4,4.3,T('S03',.1),.42,-.1); cut('creak',.6,1.7,T('S04',.05),.8,.1,r=.85)
cut('thud',.18,.4,T('S04',1.42),.75,0,r=.7); cut('creak',1.9,.6,T('S04',1.35),.9,0,r=.8)
# ---- the spine: the music dies, then pop, pop, pop
t=np.arange(int(.5*SR))/SR; put(mu,fade(np.where((np.cumsum(420*np.exp(-t*5))/SR)%1<.3,1.,-1.),.002,.1),T('S05',.0),.07)
t=np.arange(int(2.*SR))/SR; put(mu,fade(np.sin(2*np.pi*55*t)+.4*np.sin(2*np.pi*58.3*t),.2,.3),T('S05',0),.10)
P=[(.52,.13),(.82,.11),(1.02,.12),(1.62,.13),(2.12,.11),(2.62,.10)]
for i in range(23): s,d=P[i%6]; cut('crack',s,d,T('S05',.35+.04*i),.35+.02*i,.3*(-1)**i,r=.8+.03*i,o=.03)
for s,g,r in((.5,1.,.62),(.82,1.,.7),(2.6,1.,.55)): cut('crack',s,.35,T('S05',1.29),g,0,r=r)
cut('impact',0,1.2,T('S05',1.29),.75,0,r=.8); t=np.arange(int(1.1*SR))/SR; put(mu,fade(sum(np.sin(2*np.pi*f*t) for f in(1480,1571,2093))*np.exp(-t*4),.002,.2),T('S05',1.29),.035)
# ---- hopping
for i,o in enumerate(OOH):
    cut('thud',.18,.35,T('S07',.2+o+.30),.8,(-.2,.2)[i%2],r=.75); cut('tvfall',.7,.25,T('S07',.2+o+.29),.18,(.3,-.3)[i%2],r=1.4,o=.1); cut('creak',2.0+.1*i,.4,T('S07',.2+o),.55,(-.2,.2)[i%2])
cut('creak',1.8,.6,T('S06',.1),.4); cut('creak',.4,2.5,T('S06',1.3),.3)
# ---- the kick, in slow motion
w=sfx('whoosh')[int(.7*SR):int(1.2*SR)]; put(fx,fade(speed(w,.42),.05,.1),T('S08',.30),.95,.3); cut('whoosh',.7,.5,T('S08',.72),.7,.3)
t=np.arange(int(1.0*SR))/SR; put(mu,fade(filt(rng.normal(size=len(t)),300,3000)*(t/1.0)**3,.01,.005),T('S08',.02),.10)
cut('impact',0,1.4,T('S08',1.02),1.15,0,r=.85); cut('thud',.18,.4,T('S08',1.02),1.,0,r=.6)
t=np.arange(int(1.2*SR))/SR; put(fx,fade(np.sin(2*np.pi*np.cumsum(95*np.exp(-t*2.2)+32)/SR)*np.exp(-t*3),.002,.2),T('S08',1.02),.8)
ow=load('vo/p4'); ow=ow/np.sqrt(np.mean(ow[abs(ow)>.03]**2))*.15; put(vo,fade(speed(ow[int(2.31*SR):int(2.97*SR)],.66),.01,.15),T('S08',1.05),.8)   # one last ooh, slowed down
# ---- timber
cut('whoosh',.7,.5,T('S09',.12),.6,0,r=.6); cut('thud',.18,.4,T('S09',.66),1.,0,r=.6); cut('tvfall',.68,2.4,T('S09',.70),1.0,0,o=.6); cut('impact',0,.8,T('S09',.69),.5,0,r=.7)
# ---- the stranger's bass line, then the little console starts up
def bass(m,d): t=np.arange(int(d*SR))/SR; f=440*2**((m-69)/12); return fade(filt(np.sign(np.sin(2*np.pi*f*t))*.6+np.sin(2*np.pi*f*t),30,700)*np.exp(-t*3.2),.003,.05)
for t,m,d in((0,33,.4),(.36,33,.2),(.54,36,.3),(.9,38,.35),(1.26,40,.5),(1.8,33,.4),(2.16,33,.2),(2.34,36,.3)): put(mu,bass(m,d),T('S10',t),.20)
for i in range(6): put(mu,fade(filt(rng.normal(size=int(.04*SR)),5000),.001,.03),T('S10',.18+.36*i),.035,.3)
cut('whoosh',.75,.3,T('S10',1.75),.28,-.2,r=1.5)
put(mu,filt(np.concatenate([sq(79,.09,.5),sq(84,.09,.5),sq(88,.40,.5)]),500,9000),T('S10',2.38),.07,-.2)
put(mu,filt(chip(T('S11',0)-T('S10',4.05)),700,8000),T('S10',4.05),.045,-.2)
# ---- under 98 pounds, the game goes on
L=TOTAL-T('S11',0); m=filt(chip(L),150,900); put(mu,m*np.interp(np.arange(len(m))/SR,[0,L-.7,L],[1,1,0]),T('S11',0),.13); put(mu,coin(),T('S11',1.35),.05,.3)
def room(x,d=.4,w=.12):
    n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0])>.02,np.ones(5000)/5000,'same')[:,None]
out=room(fx)*.62*(1-.35*duck)+room(mu,.3,.08)*(1-.3*duck)+room(vo,.3,.07); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: a,b=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.62),('music',mu))))
