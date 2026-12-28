"""mix.py OUT.wav : OMAKASE soundtrack. Recorded effects from sfx/, drums, plucked strings and drone synthesised here."""
import sys,os,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
SR=44100; USE=[(1,40),(6,29),(1,22),(1,42),(1,48),(1,44),(1,58),(1,44),(3,40)]; L=[b-a+1 for a,b in USE]; assert sum(L)==360   # keep in step with `use` in shots.py
ST=[sum(L[:i])/24-(USE[i][0]-1)/24 for i in range(9)]; TOTAL=15.; N=int(TOTAL*SR); rng=np.random.default_rng(3)
T=lambda s,t:ST[s-1]+t
def load(n):
    p=f'{H}/sfx/{n}.mp3'
    if not os.path.exists(p): return None
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float); return a/(abs(a).max()+1e-9)
fx=np.zeros((N,2)); mu=np.zeros((N,2)); vo=np.zeros((N,2))
def put(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR)); a=a[-i:] if i<0 else a; i=max(i,0); a=a[:max(0,N-i)]*g; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.004,o=.05): a=a.copy(); n,m=int(i*SR),int(o*SR); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def cut(a,s,d,o=.06): return fade(a[int(s*SR):int((s+d)*SR)],.004,min(o,d/2))
def speed(a,r): return np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a)
def filt(a,lo=0,hi=20000): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X/(1+(q/hi)**4)*(1-1/(1+(q/max(lo,1))**4)),len(a))
def onset(a,th=.25): return int(np.argmax(abs(a)>th))
def hit(n,t,g,pan=0.,r=1.,d=9,pre=.012):
    """an effect whose first loud moment lands exactly at t"""
    a=S.get(n)
    if a is None: print('missing',n); return
    a=speed(a,r) if r!=1 else a; o=onset(a); s=max(0,o-int(pre*SR)); put(fx,fade(a[s:s+int(d*SR)],.003,.08),t-(o-s)/SR,g,pan)
S={n:load(n) for n in('boom','boots','chop','shing','poof','whoosh','gulp','pig','llama','rooster','goat','duck','seal','frog','yeah','guns','pings','impact','wind','squeal','whoa','thud')}
# ---- instruments
def taiko(f=62,d=1.1,g=1.):
    t=np.arange(int(d*SR))/SR; ph=2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*38)))/SR; a=np.sin(ph)*np.exp(-t*4.2)+.45*np.sin(ph*1.59)*np.exp(-t*9)+.25*np.sin(ph*2.14)*np.exp(-t*13); n=filt(rng.normal(size=len(t)),200,2600)*np.exp(-t*60)*.9; return np.tanh((a+n)*1.4)*g
def rim(d=.12): t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*1150*t)+.6*np.sin(2*np.pi*1870*t))*np.exp(-t*55)
def pluck(m,d=1.2,b=.994):
    f=440*2**((m-69)/12); p=int(SR/f); y=np.zeros(int(d*SR)); y[:p]=rng.uniform(-1,1,p)
    for i in range(p,len(y),p):
        k=y[i-p:i]; z=b*(.5*k+.5*np.roll(k,1)); y[i:i+p]=z[:len(y[i:i+p])]
    return fade(filt(y,90,6500),.001,.2)
def gong(d=2.6): t=np.arange(int(d*SR))/SR; return sum(np.sin(2*np.pi*f*t*(1+.004*np.exp(-t))+i)*np.exp(-t*(1.1+.35*i)) for i,f in enumerate((92,138,191,247,331,418,560)))/4*np.minimum(1,t/.006)
def drone(m,d,g=1.): t=np.arange(int(d*SR))/SR; f=440*2**((m-69)/12); return fade(sum(np.sin(2*np.pi*f*k*t*(1+.0015*s)+s)/k for k in(1,2,3) for s in(-1,1))*.25*(1+.25*np.sin(2*np.pi*5*t)),.12,.25)*g
def flute(m,d): t=np.arange(int(d*SR))/SR; f=440*2**((m-69)/12)*(1-.05*np.exp(-t*14)+.007*np.sin(2*np.pi*5.3*t)*np.clip(t/.4,0,1)); ph=2*np.pi*np.cumsum(f)/SR; return fade((np.sin(ph)+.22*np.sin(2*ph)+.08*np.sin(3*ph))*.7+filt(rng.normal(size=len(t)),900,3500)*.10,.06,.18)
# ---- effects
c=S['chop']; ce=np.convolve(abs(c),np.ones(800)/800,'same'); pk=[int(i) for i in np.nonzero((ce>.35*ce.max())&(ce>=np.roll(ce,600))&(ce>=np.roll(ce,-600)))[0]]; P=[]
for i in pk:
    if not P or i-P[-1]>SR*.09: P.append(i)
def knife(t,g,pan=0.): i=P[int(rng.integers(len(P)))]; s=max(0,i-900); put(fx,fade(c[s:s+int(.10*SR)],.002,.05),t-.02,g,pan)
for k in range(1,12): knife(T(1,k/7),.30 if k<3 else .22,-.2)               # he chops through the whole raid
hit('boom',T(1,.12),1.0); b=S['boots']/np.sqrt(np.mean(S['boots']**2))*.11; put(fx,fade(b[int(7*SR):int(8.75*SR)],.25,.12),T(1,.35),.9,.1); put(fx,fade(b[int(3*SR):int(4.5*SR)],.25,.12),T(1,.4),.7,-.25)
for i,t in enumerate((.10,.20,.27)): put(fx,fade(np.sin(2*np.pi*2350*np.arange(int(.03*SR))/SR),.002,.01),T(2,t),.05,(-.4,.4,0)[i])   # laser dots settle
hit('shing',T(2,.72),.62)
for k in range(14): knife(T(3,.02+k/11),.55,.1*(-1)**k)
put(fx,cut(S['guns'],0,1.30,.12),T(4,.10),.62,-.05); put(fx,cut(S['guns'],2.85,.62,.2),T(4,1.13),.55,.1)           # eight rifles
for i in range(13):                                                          # the blade meets the bullets
    j=[.30,.92,1.30,1.71,2.0,2.52,.30][i%7]; put(fx,cut(speed(filt(S['pings'],700,14000),1+.06*(i%4)),j/(1+.06*(i%4)),.22,.1),T(4,.26+.11*i),.42,.35*(-1)**i)
for t in(.35,.72,1.10,1.45): hit('whoosh',T(4,t),.35,r=1.5)
hit('whoosh',T(5,.40),.75,r=.9); hit('impact',T(5,.70),1.); hit('whoosh',T(5,.95),.4,.2,r=.6); hit('gulp',T(5,1.16),.75); hit('poof',T(5,1.22),.95); put(fx,cut(S['squeal'],.25,.80,.15),T(5,1.24),.75,.15)
hit('thud',T(6,.02),.45,-.6); hit('whoosh',T(6,.34),.65,r=.75); hit('whoosh',T(6,.78),.45,-.3,r=1.4); hit('whoosh',T(6,.92),.45,.3,r=1.5)
hit('gulp',T(6,1.02),.7,-.4); hit('gulp',T(6,1.16),.7,.4,r=1.1); hit('poof',T(6,1.08),.85,-.4); hit('poof',T(6,1.22),.85,.4,r=1.12); hit('llama',T(6,1.34),.55,-.45,d=.5); hit('rooster',T(6,1.42),.55,.45,d=.41)
w=fade(S['wind'][int(2.6*SR):int(5.75*SR)],.25,.75); put(fx,w*np.interp(np.arange(len(w))/SR,[0,.5,1.2,3.2],[.5,1,1,.6]),T(7,0),.75); put(fx,cut(S['whoa'],.35,1.7,.5),T(7,.25),.55)
for i in range(4): hit('whoosh',T(7,.18+.24*i),.45,(-.5,.5)[i%2],r=1.+.12*i)
for i in range(5): p=(-.5,.5,.3,-.3,0)[i]; hit('gulp',T(7,1.22+.19*i),.5,p,r=1.+.08*i,d=.25); hit('poof',T(7,1.27+.19*i),.75,p,r=.9+.09*i)
hit('goat',T(7,1.46),.40,.3,d=.4); hit('duck',T(7,1.66),.40,-.4,r=1.05,d=.3); hit('frog',T(7,2.10),.40,.3,d=.3)
for t,g,p,r in((.20,.6,.5,1.1),(.32,.4,-.5,1.4),(.40,.7,.35,.9),(.50,.45,.3,1.25),(.62,1.,0,.75)): hit('thud',T(8,t),g,p,r=r)
hit('goat',T(8,.36),.35,.5,d=.4); hit('duck',T(8,.98),.45,-.5,d=.6); hit('frog',T(8,1.15),.55,.35); hit('seal',T(8,.72),.75,0,d=1.0); hit('pig',T(8,1.40),.32,-.45,d=.4); hit('llama',T(8,1.30),.25,-.2,r=.95,d=.45)
hit('whoosh',T(9,1.24),.55,-.1,r=1.3); hit('gulp',T(9,1.56),.8,r=1.1)
if S['yeah'] is not None: a=S['yeah']; o=onset(a,.12); a=a[max(0,o-600):]; a=a/np.sqrt(np.mean(a[abs(a)>.05]**2))*.24; put(vo,fade(a[:int(1.0*SR)],.004,.1),T(9,.42),1.)
# ---- music
put(mu,drone(38,1.7),T(1,.0),.10)
for i,t in enumerate((.55,.85,1.1,1.3,1.45,1.57,1.67)): put(mu,taiko(58,.7),T(1,t),.22+.05*i,(-.2,.2)[i%2])
put(mu,drone(38,1.2),T(2,.05),.22); put(mu,pluck(74),T(2,.32),.30,.2); put(mu,pluck(75,1.),T(2,.72),.34,-.2)
B=1.25/8                                                                     # an eighth note: the knife and the drums share it
def groove(t0,n,g,mel=()):
    for i in range(n):
        if i%8 in(0,3,6): put(mu,taiko(60),t0+i*B,.62*g,-.1)
        if i%8 in(2,4,5,7): put(mu,taiko(104,.4),t0+i*B,.30*g,.25)
        if i%2: put(mu,rim(),t0+i*B,.10*g,-.35)
        if i<len(mel) and mel[i]: put(mu,pluck(mel[i],.7),t0+i*B,.42*g,.15); put(mu,pluck(mel[i]-12,.7),t0+i*B,.25*g,-.15)
B=.1458                                                                      # the fight runs at one pace: 3.5 frames an eighth
groove(T(3,0),6,.8,(62,0,63,62,67,69)); groove(T(4,0),12,1.,(74,0,75,74,70,0,69,67,62,0,63,67))
groove(T(5,0),5,.9,(74,75,77,79,81)); put(mu,taiko(42,1.8),T(5,.70),1.1); put(mu,gong(1.6),T(5,.70),.35); put(mu,flute(81,.5),T(5,.78),.14,-.1)
groove(T(5,1.25),5,.9,(62,0,63,62,67)); groove(T(6,0),12,1.,(74,0,75,74,70,0,69,67,62,63,67,69))
for i in range(20): put(mu,taiko(56+i*3.2,.4),T(7,.0)+i*.0625,.20+.028*i,(-.3,.3)[i%2])                                       # the wind-up
for i in range(5): put(mu,taiko(50+6*i,.9),T(7,1.27+.19*i),.95); put(mu,pluck((62,65,67,70,74)[i],.6),T(7,1.27+.19*i),.45)       # one drum for each SEAL
put(mu,taiko(42,1.6),T(8,.62),.9); put(mu,gong(2.2),T(8,.62),.40)
for t,m in((.86,62),(1.14,69),(1.42,67)): put(mu,pluck(m,1.),T(8,t),.30,.2)
put(mu,drone(38,.9),T(9,.09),.10); put(mu,pluck(74,1.),T(9,.92),.4); put(mu,pluck(62,1.),T(9,.92),.35); put(mu,taiko(60,.6),T(9,.92),.6)
# ---- a small wooden room, then the joins
def room(x,d=.5,w=.16):
    n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*9)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0])>.02,np.ones(4000)/4000,'same')[:,None]
out=room(fx)*.9*(1-.4*duck)+room(mu,.8,.2)*.62*(1-.4*duck)+room(vo,.3,.08); out=np.tanh(out*1.1); out[-int(.03*SR):]*=np.linspace(1,0,int(.03*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
