"""Mixes the voices, effects and a small tuba-and-pizzicato tune into one 60-second track."""
import sys,os,subprocess,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import SHOTS,START,TOTAL,YANK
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
        if n=='m8': a=lowpass(a,900)*1.5; e=np.zeros(int(.3*SR)); a=np.r_[a,e]+.35*np.r_[np.zeros(int(.11*SR)),np.r_[a,e][:-int(.11*SR)]]   # from under the street
        put(vo,a,START[s['id']]+t)
S={k:norm(load(W+f'sfx/{k}.mp3')) for k in('clang','crunch','rustle','scrape','slither','street','yank')}
T=lambda s,t:START[s]+t
amb=S['street']; k=int(1.5*SR); a=amb.copy(); tile=np.zeros(N+len(a)); p=0
while p<N: b=fade(a,1.5,1.5); tile[p:p+len(b)]+=b; p+=len(b)-k
put(fx,tile[:N],0,.10)
def crunch(t,g=.30,d=.55,pan=.1):
    c=S['crunch']; e=np.convolve(np.abs(c),np.ones(2000)/2000,'same'); on=np.nonzero(e>.25*e.max())[0]; o=int(rng.choice(on[on<len(c)-SR])); put(fx,fade(c[max(0,o-1500):o-1500+int(d*SR)] if o>1500 else c[:int(d*SR)],.004,.12),t,g,pan)
for t in(.35,1.0,1.7,2.3,2.8): crunch(T('S01',t),.22)
for t in(.05,.45,.8): crunch(T('S02',t),.34)
for t in(.5,1.0): crunch(T('S09',t),.16)
for t in(3.0,3.4,3.8): crunch(T('S15',t),.34)
r=S['rustle']; e=np.convolve(np.abs(r),np.ones(3000)/3000,'same'); o=max(0,int(np.argmax(e>.2*e.max()))-800); r=norm(r[o:o+int(1.1*SR)])
for s,t,g in(('S02',1.0,.18),('S02',2.0,.38),('S06',.05,.30),('S08',1.33,.38),('S12',.85,.36)): put(fx,fade(r,.004,.3),T(s,t),g,.1)
put(fx,fade(S['scrape'][int(.5*SR):int(3.4*SR)],.05,.4),T('S03',0),.42,-.2); put(fx,S['clang'],T('S13',3.43)-int(np.argmax(np.abs(S['clang'])>.4))/SR,.45,-.2)
sl=S['slither']; put(fx,fade(sl[:int(6.2*SR)],.5,.8),T('S09',.6),.55); put(fx,fade(sl[int(5.4*SR):int(7.1*SR)],.15,.2),T('S13',1.85),.6,-.2); put(fx,fade(S['scrape'][int(1*SR):int(2*SR)],.1,.3),T('S14',1.0),.14,-.4)
y=S['yank']; pk=int(np.argmax(np.abs(y))); put(fx,y,T('S14',YANK+.52)-pk/SR,.75); put(fx,fade(sl[int(6*SR):int(7.1*SR)],.05,.2),T('S15',0),.5,-.3); c=S['clang']; ck=int(np.argmax(np.abs(c)>.4)); put(fx,c,T('S15',1.18)-ck/SR,.75,-.3)
# ---- music: a lazy waltz-time circus tune that sours as the prices fall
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
tune(0,T('S03',.0),1.0); tune(T('S05',0),T('S10',0),.55,False); tune(T('S12',0),T('S14',YANK-.35),.6,False)
for i,n in enumerate((57,56,55,50)): put(mu,tuba(n-12,.9 if i==3 else .42),T('S11',.5)+i*.55,.17)
for i,(n,d) in enumerate(((62,.3),(61,.3),(60,.3),(50,1.0))): put(mu,tuba(n-12,d),T('S15',3.05)+i*.27,.22)
# duck the music and street under the voices
e=np.convolve(np.abs(vo[::50]),np.ones(180)/180,'same'); e=np.clip(e/.04,0,1); d=np.interp(np.arange(N),np.arange(len(e))*50,np.convolve(e,np.hanning(200)/np.hanning(200).sum(),'same')); out=vo[:,None]*.95+fx*(1-.35*d[:,None])+.6*mu*(1-.55*d[:,None])
out=np.tanh(out*1.25)/1.0; out*=.89/np.abs(out).max(); out=out[:int(TOTAL*SR)]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-16:TP=-1.5','-ar','48000',W+'out/mix.wav'],input=out.astype(np.float32).tobytes()); print(TOTAL,len(out)/SR)
