"""mix.py OUT.wav : SHELL COMPANY soundtrack. Voices and recorded effects; the surf tune, the lobby organ, the sirens and the creaks are made here."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL
SRC=os.path.expanduser('/home/claude/w/i-saw-that/') if os.path.exists(os.path.expanduser('/home/claude/w/i-saw-that/vo')) else H+'/'
SR=44100; N=int(TOTAL*SR); rng=np.random.default_rng(3); T=lambda s,t:START[s]+t
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{SRC}{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
fx,mu,vo=(np.zeros((N,2)) for _ in range(3))
def put(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR)); a=a[-i:] if i<0 else a; i=max(i,0); a=a[:max(0,N-i)]*g; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.004,o=.05): a=a.copy(); n,m=max(1,int(i*SR)),max(1,int(o*SR)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def filt(a,lo=0,hi=20000): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X/(1+(q/hi)**4)*(1-1/(1+(q/max(lo,1))**4)),len(a))
def band(a,f,w): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X*np.exp(-((q-f)/w)**2),len(a))
def speed(a,r): return np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a)
S={}
def sfx(n):
    if n not in S: a=load('sfx/'+n); S[n]=a/(abs(a).max()+1e-9)
    return S[n]
def cut(n,s,d,t,g,pan=0.,r=1.,o=.06,b=None): a=sfx(n)[int(s*SR):int((s+d)*SR)]; put(fx if b is None else b,fade(speed(a,r) if r!=1 else a,.004,min(o,d/3)),t,g,pan)
for s in SHOTS:
    for n,t in s.get('vo',[]): a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17; put(vo,fade(a,.005,.05),T(s['id'],t),{'g3':1.15,'t3':1.1}.get(n,1.),0)
def noise(d,lo,hi): return filt(rng.normal(size=int(d*SR)),lo,hi)
# ---- outside: birds and the board
end=START['S04']; cut('birds',.2,min(9.,end),0,.16,-.2,1.,.4)
cut('roll',7.9,2.95,T('S01',0),.75,0,1.,.05); cut('roll',5.2,2.55,T('S02',0),.50,.1,1.,.05)
JUMP=1.73; a0,a1=JUMP-.36,JUMP+.36
cut('roll',8.6,a0+.02,T('S03',0),.6,-.2,1.03,.03); cut('ollie',.86,.34,T('S03',a0-.03),1.1,-.1,1.,.1); cut('whoosh',.72,.45,T('S03',a0+.06),.35,0,.8,.2); cut('thud',.18,.4,T('S03',a1),.8,.1,1.1); cut('tacostep',.5,.28,T('S03',a1),1.,.1); cut('roll',9.4,2.9-a1,T('S03',a1+.02),.6,.2,1.,.15)
for q in(.55,1.75): cut('tacostep',.8,.22,T('S01',q),.35,0,1.2)
# ---- inside: the room, crunchy steps
h0=T('S04',0); rm=sfx('room'); rm=np.concatenate([rm[:int(29*SR)]]*3)[:N-int(h0*SR)]; put(fx,fade(rm,.2,.3),h0,.07)
STEPS=[.05,.62,1.20,1.78]
for i,q in enumerate(STEPS): cut('tacostep',(.50,.80,1.10,1.70)[i],.27,T('S04',q),1.7,-.3+.2*i,rng.uniform(.9,1.05))
cut('rustle',.8,.5,T('S06',2.30),.18,.2); cut('register',1.95,1.5,T('S06',2.42),.75,.2,1.,.5)
put(fx,fade(noise(1.0,300,1800)*np.hanning(int(1.0*SR)),.05,.2),T('S07',.15),.12); [cut('flop',1.76,.3,T('S07',q),.35,0,1.4) for q in(1.10,)]; cut('thud',.18,.3,T('S07',1.12),.35)
cut('flop',1.76,.3,T('S08',2.0),.25,-.2,1.5)
# ---- the ticker: soft blips on the way up, sirens on the way down
def blip(f,d=.05): t=np.arange(int(d*SR))/SR; return fade(np.sin(2*np.pi*f*t)+.3*np.sin(6*np.pi*f*t),.002,.02)
for i in range(int((T('S12',.3)-T('S10',0))/.25)): put(fx,blip(900*2**(i/40)),T('S10',0)+i*.25,.035,-.3)
cut('whoosh',.6,.9,T('S10',.0),.45,-.2,.7,.3); cut('thud',.18,.4,T('S10',.62),.25,-.2,.7)
for i in range(5): put(fx,fade(noise(.05,200,2500)*np.exp(-np.arange(int(.05*SR))/SR*70),.001,.02),T('S10',.45+.52*i),.45,0)
D=1.75; t=np.arange(int(D*SR))/SR; f=1250*np.exp(-t*1.7)+60; put(fx,fade((2*((np.cumsum(f)/SR)%1)-1)*.35+np.sin(2*np.pi*np.cumsum(f)/SR),.01,.12),T('S12',.30),.30); put(fx,fade(np.sin(2*np.pi*np.cumsum(70*np.exp(-np.arange(int(.7*SR))/SR*3)+34)/SR)*np.exp(-np.arange(int(.7*SR))/SR*4),.002,.2),T('S12',1.86),.8)
def alarm(a,b,g):
    n=int((b-a)*SR); t=np.arange(n)/SR; w=np.sign(np.sin(2*np.pi*3*(a+t)))*.5+.5; x=np.sin(2*np.pi*np.where(w>.5,740,590)*t); put(fx,fade(filt(np.tanh(x*2),300,2600),.01,.1),a,g,-.2)
alarm(T('S12',.35),T('S12',2.9),.11); alarm(T('S13',0),T('S14',.70),.035)
# ---- swelling: a rising rubbery creak, then everything
a,b=T('S13',2.18),T('S14',.70); t=np.arange(int((b-a)*SR))/SR; u=t/t[-1]; f=130+420*u**2; q=np.sin(2*np.pi*np.cumsum(f*(1+.05*np.sin(2*np.pi*23*t)))/SR); put(fx,fade(np.tanh(q*2.5)*(.3+.7*u)*(.7+.3*np.sin(2*np.pi*17*t)),.02,.01),a,.24)
cut('kaboom',0,4.2,T('S14',.70),1.5,-.05,1.,1.5); cut('pop',5.05,.12,T('S14',.70),1.1,0,.5)
for i in range(11): cut('flop',1.76,.35,T('S14',1.30+.13*i+rng.uniform(0,.06)),rng.uniform(.25,.6),rng.uniform(-.7,.5),rng.uniform(.85,1.4))
for i in range(7): cut('coins',2.42+.1*i,.2,T('S14',1.5+.2*i),.12,rng.uniform(-.6,.4),1.3,.1)
cut('flop',1.76,.35,T('S15',1.56),.5,.1,1.7)
# ---- the tacos
t=np.arange(int(.82*SR))/SR; put(fx,fade(filt(rng.normal(size=len(t)),900,5000)*(np.sin(2*np.pi*15*t)>.2)*(t/.8),.01,.01),T('S16',.33),.30)
for i in range(9): cut('tacostep',(.5,.8,1.1)[i%3],.10,T('S16',.35+.09*i),.12+.05*i,(-.3,.3)[i%2],1.5,.03)
for q,p in((1.15,-.3),(1.28,.3)): cut('boom',0,1.6,T('S16',q),.9,p,1.35,.6); cut('pop',5.05,.12,T('S16',q),1.,p,.7); cut('crunch',1.38,.5,T('S16',q+.03),1.,p,.9)
for i in range(12): cut('tacostep',(.5,.8,1.1,1.7)[i%4],.09,T('S16',1.55+.075*i),rng.uniform(.1,.3),rng.uniform(-.7,.7),rng.uniform(1.4,2.),.04)
cut('tacostep',.8,.15,T('S17',.5),.2,.2,1.6); cut('bell',.45,1.1,T('S17',1.62),.40,.35,1.35,.5)
# ---- music, all made here
hz=lambda m:440*2**((m-69)/12)
def pluck(m,d,br=.5,dec=.9965):
    n=int(SR/hz(m)); L=int(d*SR); o=np.empty(L); buf=filt(rng.normal(size=max(n,16)*4),0,2500+6000*br)[:n]; buf/=abs(buf).max()+1e-9; k=0
    while k<L: m_=min(n,L-k); o[k:k+m_]=buf[:m_]; buf=dec*(.5*buf+.5*np.roll(buf,1)) if br<.8 else dec*(.78*buf+.22*np.roll(buf,1)); k+=n
    return fade(o,.001,.04)
def surf(L):
    """a lazy surf tune: twangy lead with spring wobble, bass, drums"""
    B=60/152; o=np.zeros((int(L*SR)+3*SR,2))
    def ad(a,t,g,p=0.):
        i=int(t*SR)
        if i<int(L*SR): o[i:i+len(a),0]+=a*g*(1-max(0,p)); o[i:i+len(a),1]+=a*g*(1+min(0,p))
    R=[40,40,45,47,40,45,47,40]; ME=[(0,64),(.5,64),(1,67),(1.5,69),(2,71),(3,69),(3.5,67),(4,64),(5,62),(5.5,64),(6.5,59),(8,69),(8.5,69),(9,72),(9.5,71),(10,69),(11,67),(11.5,69),(12,71),(13,74),(13.5,71),(14.5,67),(15,66)]
    kick=lambda:(lambda x:fade(np.sin(2*np.pi*np.cumsum(110*np.exp(-x*28)+46)/SR)*np.exp(-x*13),.001,.03))(np.arange(int(.25*SR))/SR); sn=lambda:(lambda x:fade(filt(rng.normal(size=len(x)),700,7000)*np.exp(-x*22)+.5*np.sin(2*np.pi*190*x)*np.exp(-x*25),.001,.03))(np.arange(int(.2*SR))/SR)
    for b in range(int(L/(4*B))+1):
        t0=b*4*B; r=R[b%8]
        for q in range(8): ad(filt(pluck(r-12 if q%4!=3 else r-5,.4,.3),40,420),t0+q*B/2,.85); ad(fade(filt(rng.normal(size=int(.05*SR)),6500,15000),.001,.03),t0+q*B/2,.10,.3)
        for q in(0,2,2.5): ad(kick(),t0+q*B,.55)
        for q in(1,3,3.5) if b%2 else(1,3): ad(sn(),t0+q*B,.22,.1)
        for q in(.5,1.5,2.5,3.5): [ad(filt(pluck(m,.18,.7),200,2600),t0+q*B,.09,-.4) for m in(r+12,r+19,r+24-(1 if r==47 else 0))]
        if b%4==0:
            for q,m in ME: ad(filt(pluck(m,1.1,.95,.996),180,2800),t0+q*B,.62,.12)
    x=o[:int(L*SR)]; t=np.arange(len(x))/SR; return np.tanh(x*(1+.16*np.sin(2*np.pi*6.2*t))[:,None]*1.3)
def org(m,d,g=1.): t=np.arange(int(d*SR))/SR; f=hz(m); v=1+.004*np.sin(2*np.pi*5.8*t); p=2*np.pi*np.cumsum(f*v)/SR; return fade(np.sin(p)+.45*np.sin(2*p)+.18*np.sin(4*p),.015,.06)*g
def lobby(L,start=0):
    """bank lobby music: a small organ playing a polite cha-cha"""
    B=60/116; o=np.zeros((int(L*SR)+3*SR,2)); CH=[(48,(64,67,71)),(45,(60,64,67)),(50,(65,69,72)),(43,(59,65,69))]; ME=[(0,79),(1,76),(1.5,79),(2.5,84),(4,83),(5,79),(5.5,76),(6.5,72),(8,77),(9,81),(9.5,84),(10.5,81),(12,79),(13,77),(13.5,74),(14.5,71)]
    def ad(a,t,g,p=0.):
        i=int(t*SR)
        if i<int(L*SR): o[i:i+len(a),0]+=a*g*(1-max(0,p)); o[i:i+len(a),1]+=a*g*(1+min(0,p))
    for b in range(int(L/(4*B))+1):
        r,c=CH[(b+start)%4]; t0=b*4*B
        for q,m in((0,r-12),(1.5,r-5),(2,r-12),(3,r-5)): ad(org(m,.32),t0+q*B,.22)
        for q in(1,1.5,3): [ad(org(m,.14),t0+q*B,.055,.25) for m in c]
        for q in range(8): ad(fade(filt(rng.normal(size=int(.05*SR)),5000,11000),.006,.03),t0+q*B/2,.05,-.35)
        for q,m in ME:
            if int(q//4)==(b+start)%4: ad(org(m,.42),t0+(q%4)*B,.09,-.15)
    return o[:int(L*SR)]
def lay(x,a,g,i=.01,o=.05): x=x.copy()*g; m,k=int(o*SR),int(i*SR); x[-m:]*=np.linspace(1,0,m)[:,None]; x[:k]*=np.linspace(0,1,k)[:,None]; j=int(a*SR); x=x[:N-j]; mu[j:j+len(x)]+=x
def tiny(x): return np.stack([filt(x[:,k],280,3300) for k in(0,1)],1)
def scratch(t): x=np.arange(int(.30*SR))/SR; put(mu,fade(filt(rng.normal(size=len(x)),500,4500)*np.sin(np.pi*x/.30)*(.5+.5*np.sin(2*np.pi*(9+30*x)*x)),.005,.05),t,.16)
def pno(m,d): t=np.arange(int(d*SR))/SR; f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*t*(1+.0004*k*k))*np.exp(-t*(1.2+.9*k))/k**1.2 for k in range(1,7)),.002,.1)
def low(notes,t,d,g): [put(mu,pno(m,d),t,g) for m in notes]
lay(surf(START['S04']),0,.62,.01,.06); low((40,47,52,56,59),T('S03',2.55),1.0,.0)
lay(tiny(lobby(START['S08']-START['S04'])),START['S04'],.95,.03,.03); scratch(T('S08',.02))
lay(tiny(lobby(3.0,2)),T('S09',.2),.62,.05,.25)
# the eel: four slow, serious piano notes and a held low string
for i,(q,n) in enumerate(((.25,(28,40)),(1.10,(27,39)),(1.95,(24,36)),(2.95,(28,40,47)))): low(n,T('S10',q),1.8,.22)
def strings(notes,d): t=np.arange(int(d*SR))/SR; return fade(filt(sum(2*((hz(m)*(1+c)*t+.3*m+c*900)%1)-1 for m in notes for c in(-.0025,.0,.0031)),60,1500),.35,.5)
x=strings((40,47,52,55),6.0); put(mu,x/abs(x).max(),T('S10',.3),.065)
x=strings((41,47,53,56),2.4); put(mu,x/abs(x).max(),T('S12',.35),.13); low((29,35,41),T('S12',.35),2.2,.16); low((24,36),T('S12',1.86),2.,.28)
low((52,),T('S13',.02),1.,.0); 
low((40,43,48),T('S17',.25),1.4,.10); low((39,43,47),T('S17',.95),1.2,.10)
lay(surf(START['S17']+3.8-T('S17',2.72))[:],T('S17',2.72),.62,.005,.12)
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.85*(1-.35*duck)+room(mu,.3,.10)*.75*(1-.45*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: a,b=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.75))))
