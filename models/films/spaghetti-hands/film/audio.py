import numpy as np, soundfile as sf, os
from scipy.signal import lfilter, butter, sosfilt, resample_poly, fftconvolve
from scipy.linalg import solve_toeplitz
os.chdir(os.path.expanduser('~/w')); SR=48000; FPS=24; r=np.random.default_rng(7)
SH=dict(s01=80,s02=72,s03=60,s04=84,s05=76,s06=66,s07=72,s08=84,s09=110,s10=76,s11=92,s12=34,s13=40,s14=100,s15=34,s16=84,s17=84,end=60)
T0={};a=0
for k,n in SH.items(): T0[k]=a/FPS; a+=n
DUR=a/FPS; M=np.zeros((int(DUR*SR)+SR*3,2))
def at(s,f): return T0[s]+f/FPS
def put(x,t,g=1,pan=0):
    i=int(t*SR); x=np.asarray(x)*g; n=min(len(x),len(M)-i); M[i:i+n,0]+=x[:n]*np.sqrt((1-pan)/2)*1.414; M[i:i+n,1]+=x[:n]*np.sqrt((1+pan)/2)*1.414
def filt(x,lo=None,hi=None,o=2):
    if lo and hi: s=butter(o,[lo,hi],'band',fs=SR,output='sos')
    elif hi: s=butter(o,hi,'low',fs=SR,output='sos')
    else: s=butter(o,lo,'high',fs=SR,output='sos')
    return sosfilt(s,x)
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-np.maximum(0,t-a)/d)
def fade(x,a=.02,b=.05): x=x.copy(); i,j=int(a*SR),int(b*SR); x[:i]*=np.linspace(0,1,i); x[-j:]*=np.linspace(1,0,j); return x
def nz(d): return r.normal(0,1,int(d*SR))
def slap(b=1):  # wet noodles landing
    n=int(.28*SR); x=filt(nz(.28),250,2600)*env(n,.002,.028)*.5; t=np.arange(n)/SR; x+=np.sin(2*np.pi*(95*b*t-60*t*t))*env(n,.002,.04)*.55
    for _ in range(5): k=int(r.uniform(.01,.12)*SR); m=int(.03*SR); x[k:k+m]+=filt(nz(.03),900,4500)[:m]*env(m,.001,.008)*r.uniform(.1,.35)
    return x*.5
def squish(d=.4):
    n=int(d*SR); x=filt(nz(d),350,2200); m=np.zeros(n); 
    for _ in range(int(d*32)): k=int(r.uniform(0,.92)*n); q=env(n-k,.003,r.uniform(.006,.02)); m[k:]+=q*r.uniform(.2,1)
    return fade(x*m*.16)
def clack(f=900,g=1):
    n=int(.2*SR); t=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*k*t+k)*np.exp(-t*(38+22*i))/(i+1) for i,k in enumerate((1,2.41,3.9,5.6)))*.22*g
def jingle(d=.5,c=8):
    n=int(d*SR); x=np.zeros(n)
    for _ in range(c):
        k=int(r.uniform(0,.75)*n); t=np.arange(n-k)/SR; f=r.uniform(3200,7600); x[k:]+=(np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.51*t))*np.exp(-t*r.uniform(22,50))*r.uniform(.2,1)
    return x*.06
def squeak(f0,f1,d):
    n=int(d*SR); t=np.linspace(0,1,n); f=f0+(f1-f0)*t+18*np.sin(2*np.pi*r.uniform(16,24)*t*d); p=2*np.pi*np.cumsum(f)/SR; return fade(np.tanh(np.sin(p)*2+.5*np.sin(2*p))*(.5+.5*np.sin(2*np.pi*31*t*d)),.02,.06)*.05
def pop():
    n=int(.12*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*(320*t+2600*t*t))*env(n,.002,.028)*.55
# ambience
n=int(DUR*SR); amb=filt(nz(DUR),120,700)*.012*(1+.4*np.sin(np.arange(n)/SR*.9))
def bird():
    o=[]
    for _ in range(r.integers(2,6)):
        d=r.uniform(.05,.12); m=int(d*SR); t=np.linspace(0,1,m); f=r.uniform(3000,4300)+r.uniform(-900,1200)*t+250*np.sin(t*20); o+=[np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t)**2,np.zeros(int(r.uniform(.03,.09)*SR))]
    return np.concatenate(o)*.022
inside=np.ones(n)
for s in('s05','s06','s07','s08','s09','s11','s12','s13','s14','s15','s16','s17'): i=int(T0[s]*SR); inside[i:i+int(SH[s]/FPS*SR)]=.45
put(amb*inside,0,1)
for t in np.arange(.4,DUR-1,1.35):
    s=[k for k in T0 if T0[k]<=t][-1]
    if s not in('s08','s09','s10','s14'): put(bird(),t+r.uniform(-.4,.4),.9 if s in('s01','s02','s03','s04') else .4,r.uniform(-.8,.8))
# engine: idle/drive as pulse train through body resonances
def engine(t0,t1,rpm,load):
    m=int((t1-t0)*SR); tt=np.linspace(0,t1-t0,m); f=rpm(tt)/60*2; f=f*(1+.012*np.interp(tt,np.arange(0,t1-t0+.1,.04),r.normal(0,1,len(np.arange(0,t1-t0+.1,.04))))); p=np.cumsum(f)/SR; x=np.zeros(m)
    for k in range(1,15): x+=np.sin(2*np.pi*p*k+k*k)*(1/k**.85)*(1+.5*np.sin(2*np.pi*p/2*k))
    x+=filt(r.normal(0,1,m),60,500)*.8*(1+np.sin(2*np.pi*p)); x=filt(np.tanh(x*.6),38,650); return x*load(tt)*.10
E0=at('s07',50)
rp=lambda t:np.interp(t,[0,.25,.6,1.0,1.3,at('s09',0)-E0,at('s10',0)-E0,at('s10',50)-E0,at('s11',0)-E0,at('s11',40)-E0],[500,1900,1200,900,1500,1750,1850,1500,800,780])
ld=lambda t:np.interp(t,[0,.1,1,at('s08',4)-E0,at('s10',0)-E0,at('s11',0)-E0,at('s11',10)-E0,at('s11',90)-E0,at('s12',2)-E0],[0,1.2,.7,.8,.9,.55,.33,.28,0])
put(engine(E0,at('s12',4),rp,ld),E0)
st=int(.62*SR); tt=np.arange(st)/SR; put(fade(filt(np.tanh(np.sin(2*np.pi*118*tt)*2+np.sin(2*np.pi*236*tt+.5))*(.55+.45*np.sin(2*np.pi*9.5*tt)),90,1600)*.13),at('s07',40)); put(clack(1500,.7),at('s07',38)); put(clack(1100,.8),at('s07',46))
road=filt(nz((SH['s08']+SH['s09'])/24),90,900)*.022; put(fade(road,.1,.1),T0['s08'])
# s01-s03
for f in(33,45,68): put(slap(),at('s01',f),.42,.1)
for f in(56,): put(squish(.4),at('s01',f),.7)
for f,g in((11,1),(41,1),(50,.7)): put(slap(),at('s02',f),.95*g)
for f in(16,24,43,53): put(squish(.5),at('s02',f),1.1)
for f in(29,58): put(clack(760),at('s02',f),.55)
for f in(10,17,26): put(squish(.3),at('s03',f),.5)
# s04-s05 wriggle
for f,a_,b_,d in((3,420,560,.3),(16,500,380,.35),(30,440,640,.28),(44,560,400,.4),(60,430,600,.3),(72,600,420,.4)): put(squeak(a_,b_,d),at('s04',f),1)
for f in(8,22,38,55,70): put(filt(nz(.16),80,420)*env(int(.16*SR),.004,.04)*.35,at('s04',f))
for f in range(4,72,12): put(squeak(r.uniform(260,380),r.uniform(300,460),.28),at('s05',f),.8); put(slap(.9),at('s05',f+5),.32)
for f in(12,20,28,36,44,52): put(jingle(.4,6),at('s06',f),1.1); put(squish(.3),at('s06',f+2),.9)
put(slap(),at('s06',12),.6)
for f in(4,14,22): put(filt(nz(.1),120,900)*env(int(.1*SR),.01,.03)*.14,at('s07',f))
put(jingle(.6,7),at('s07',30),.8); put(jingle(.5,5),at('s07',42),.8)
for f in(18,39,60,81): put(slap(),at('s08',f),.55,.3 if f%2 else -.3); put(squish(.45),at('s08',f+4),.7)
# speech
def load(nm): x,s=sf.read(f'snd/{nm}.wav'); return resample_poly(x,SR,s)
def room(x,w=.10,d=.12): ir=nz(d*3)*np.exp(-np.arange(int(d*3*SR))/SR/d*2.2); ir=filt(ir,200,5000); ir/=np.sqrt((ir**2).sum()); y=np.concatenate([x,np.zeros(len(ir))]); return y+w*np.pad(fftconvolve(x,ir),(0,1))[:len(y)]
norm=lambda x,p:x/np.abs(x).max()*p
put(norm(room(load('bite')),.62),at('s09',18)); put(norm(room(load('cop')),.66),at('s11',15),1,.15)
b=filt(nz(.2),500,3500)*env(int(.2*SR),.002,.02)*.5; put(b,at('s09',71)); put(clack(210,1.4),at('s09',71)); 
for f in(76,88,99): put(squeak(170,230,.4),at('s09',f),1.6)
# siren and red/blue pass
m=int(SH['s10']/24*SR); tt=np.arange(m)/SR; f=np.where(tt%1.5<1.2,650+850*(tt%1.5)/1.2,600); f=np.convolve(f,np.ones(900)/900,'same'); sir=np.tanh(np.sin(2*np.pi*np.cumsum(f)/SR)*2.2); sir=filt(sir,500,3200)*np.interp(tt,[0,m/SR],[.03,.075]); put(fade(sir,.05,.12),T0['s10'],1,.25)
put(filt(nz(.5),600,2400)*env(int(.5*SR),.1,.12)*.05,at('s10',66)); put(clack(180,1.1),at('s11',2),.5)
# the yell: LPC envelope of the same voice, driven by a rough rising glottal pulse
x,s0=sf.read('snd/aah.wav'); seg=x[int(.27*s0):int(.5*s0)]; seg=lfilter([1,-.95],1,seg)*np.hanning(len(seg)); ac=np.correlate(seg,seg,'full')[len(seg)-1:][:29]; ac[0]*=1.002; lpc=np.r_[1,-solve_toeplitz(ac[:-1],ac[1:])]
d=(98-34)/24; m=int(d*s0); tt=np.arange(m)/s0; f0=np.interp(tt,[0,.12,.5,1.2,2.0,2.45,d],[170,270,325,345,372,350,210]); wn=np.interp(tt,np.arange(0,d+.1,.02),np.cumsum(r.normal(0,1,len(np.arange(0,d+.1,.02))))*.0+r.normal(0,1,len(np.arange(0,d+.1,.02)))); f0=f0*(1+.018*np.sin(2*np.pi*6.2*tt)*np.clip(tt,0,1)+.016*wn)
ph=np.cumsum(f0)/s0; fr=ph%1; g=np.where(fr<.55,.5*(1-np.cos(np.pi*fr/.55)),np.maximum(0,np.cos(np.pi*(fr-.55)/.24))*(fr<.67)); g=np.r_[0,np.diff(g)]; g*=1+.35*np.sign(np.sin(np.pi*ph))*np.clip(tt-.6,0,1)
g+=r.normal(0,1,m)*.02*(1+fr); y=lfilter([1],lpc*(.985**np.arange(len(lpc))),g); y/=np.abs(y).max(); y=np.tanh(y*3.2)*np.interp(tt,[0,.07,.4,2.2,d-.1,d],[0,.75,1,1,.55,0]); y=resample_poly(y,SR,s0); y=filt(y,150,7500); YELL=norm(room(y,.22,.2),.80); put(YELL,at('s14',34))
br=filt(nz(.75),700,3800)*np.sin(np.linspace(0,np.pi,int(.75*SR)))**2*.045; put(br,at('s14',15))
# s12/s13 beats, s15 quiet
put(squish(.5),at('s13',8),.8); put(squish(.4),at('s13',26),.6)
# s16
for f in(27,32): put(slap(.8),at('s16',f),1.15,.25 if f==27 else -.25); put(squish(.5),at('s16',f+2),1)
for f in(24,29): put(pop(),at('s16',f),.8,.25 if f==24 else -.25)
yes=load('yes'); put(norm(room(yes,.14),.82),at('s17',14))
# music: plucked strings, played straight
def pluck(mid,d=1.4,g=1,br_=.5):
    f=440*2**((mid-69)/12); N_=int(SR/f); b=filt(r.normal(0,1,N_+200),None,2400)[200:]; b-=b.mean(); m=int(d*SR); e=np.zeros(m); e[:N_]=b/np.abs(b).max(); a_=np.zeros(N_+2); a_[0]=1; a_[N_]=-.5*.996; a_[N_+1]=-.5*.996; return fade(lfilter([1],a_,e),.001,.2)*g*.16
def tune(t0,t1,bars,bpm=92,g=1):
    b=60/bpm; t=t0; i=0
    while t<t1-.15:
        ba,ch=bars[(i//4)%len(bars)]; k=i%4
        if k==0: put(pluck(ba,1.6),t,1.25*g)
        elif k==2: put(pluck(ba+7 if (i//4)%2==0 else ba-5,1.3),t,1.0*g)
        else:
            for c in ch: put(pluck(c,.35),t+r.uniform(0,.008),.55*g,.2)
        t+=b; i+=1
Am,Dm,E7,C=(45,(60,64,69)),(38,(57,62,65)),(40,(56,62,64)),(48,(60,64,67)); mel=[(76,0),(75,1),(76,1.5),(72,2.5),(69,4),(74,6),(72,7),(71,8),(68,9.5),(71,10.5),(69,12)]
tune(.3,at('s07',36),[Am,Dm,E7,Am],g=.8)
for r0 in(.3,.3+16*60/92):
    for p,bt in mel:
        t=r0+bt*60/92
        if t<at('s07',34): put(pluck(p,1.1),t,.75,-.2)
tune(T0['s08'],at('s10',70),[Am,Dm,E7,Am],bpm=112,g=.75)
for p,bt in mel:
    t=T0['s08']+bt*60/112
    if t<at('s09',10) or t>at('s09',62): put(pluck(p,1.0),t,.65,-.2)
put(pluck(33,2.5),at('s12',1),1.4); put(pluck(32,2.5),at('s13',1),1.4)
for i,p in enumerate((48,55,60,64,67,72)): put(pluck(p,3.2),at('s17',34)+i*.035,1.1,(i-3)*.12)
for i,(p,b_) in enumerate(((72,0),(76,.5),(79,1),(84,1.5),(48,1.5),(55,1.5),(60,1.5),(64,1.5))): put(pluck(p,2.6),T0['end']+.1+b_*60/130,1.1)
M=M[:int(DUR*SR)]; M*=.89/max(.89,np.abs(np.tanh(M)).max()); M=np.tanh(M*1.15)*.93; k=int(.4*SR); M[-k:]*=np.linspace(1,0,k)[:,None]
sf.write('snd/mix.wav',M.astype('f4'),SR); print('dur',DUR,'peak',abs(M).max())
for s in SH: i=int(T0[s]*SR); q=M[i:i+int(SH[s]/24*SR)]; print(s,round(T0[s],2),'rms dB',round(20*np.log10(np.sqrt((q**2).mean())+1e-9),1),'pk',round(abs(q).max(),2))
