import re,os,sys,types,numpy as np,soundfile as sf,math
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; rng=np.random.default_rng(3)
src=open('film.py').read(); LEN={m[1]:int(m[0]) for m in re.findall(r'@sh\((\d+)\)\s*\ndef (b\d\d)',src)}; ORD=sorted(LEN); ST={}; a=0
for n in ORD: ST[n]=a/24; a+=LEN[n]
TOT=a/24+.8; N=int(TOT*SR); B={k:np.zeros((N+SR*5,2)) for k in('vox','fx','mus','amb','wat')}
bp=lambda x,lo,hi,o=2:sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
lp=lambda x,f,o=2:sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def put(b,t,x,g=1,pan=0):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    x=x[:max(0,len(B[b])-i)]; B[b][i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.2; B[b][i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.2
def wav(n): a,sr=sf.read(f'snd/{n}.wav'); return np.interp(np.arange(int(len(a)*SR/sr))*sr/SR,np.arange(len(a)),a)
noise=lambda s:rng.standard_normal(int(s*SR)); env=lambda n,a,d:np.minimum(np.arange(n)/SR/a,1)*np.exp(-np.arange(n)/SR/d)
def ring(fs,ds,gs,s=1.5): t=np.arange(int(s*SR))/SR; return sum(g*np.sin(2*np.pi*f*t)*np.exp(-t/d) for f,d,g in zip(fs,ds,gs))
def thud(f=80,d=.09,s=.4): t=np.arange(int(s*SR))/SR; return np.sin(2*np.pi*(f*t+f*.04*(1-np.exp(-t/.02))))*np.exp(-t/d)
T=lambda s,f:ST[s]+f/24
def clank(t,g=1,pan=0): put('fx',t,thud(72,.08),.5*g,pan); put('fx',t,ring([311,742,1190,1873,2710],[.16,.12,.09,.06,.04],[.4,.35,.25,.18,.1],.8),.13*g,pan); put('fx',t+.03,bp(noise(.16),300,1600)*env(int(.16*SR),.01,.05),.12*g,pan)
def plop(t,g=1,pan=0): 
    f=rng.uniform(260,620); n=int(.07*SR); u=np.arange(n)/SR; put('fx',t,np.sin(2*np.pi*(f*u+f*5*u*u))*np.exp(-u/.014)+.5*bp(noise(.07)[:n],500,3000)*np.exp(-u/.007),.16*g,pan)
def scrape(t,d,g,lo,hi,pan=0): x=noise(d); n=len(x); am=.6+.4*lp(noise(d),18)*6; put('fx',t,bp(x,lo,hi)*np.clip(am,.1,1.5)*np.hanning(n)**.5,g,pan)
def fan(m,t,g,d=.5): pass
# voices
for k,s,f,g,p in(('h1','b03',4,.55,.75),('w1','b03',68,1,-.1),('w2','b05',60,1,.05),('h2','b11',4,.55,.75),('w3','b11',42,1,.1),('a1','b13',14,1,.05),('w4','b14',34,1,0),('a2','b17',4,1,.05),('a3','b17',68,1,.05),('h3','b18',10,.6,.75),('w5','b18',58,1,-.3)):
    x=wav(k); x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.12
    if k[0]=='h': x=lp(x,1500)*1.35
    if k[0]=='a': x=x+.35*lp(x,220)
    put('vox',T(s,f),x,g,p)
# hops
for k in range(1,10):
    t=k*11
    if t-2<72: clank(T('b01',t-2),.75,.5-.12*k); [plop(T('b01',t+rng.uniform(5,12)),.6,.5-.1*k) for _ in range(5) if t+12<74 and k>1]
    if 56<=t<100: clank(T('b02',t-56),1.15,.2); [plop(T('b02',t-56+rng.uniform(5,13)),1.1,rng.uniform(-.2,.6)) for _ in range(7)]
scrape(T('b03',6),.6,.05,1500,6000,-.3)
scrape(T('b05',8),1.6,.10,200,1400,.2); put('fx',T('b05',44),thud(65,.07)+.3*bp(noise(.4),200,1500)*env(int(.4*SR),.002,.05),.35,-.1)
for k in range(1,6): clank(T('b06',11*k-4),1.0*(1-.17*k) if k>1 else 1,.3-.25*k)
plop(T('b06',30),2.2); plop(T('b06',34),.9)
L=14+24*math.sqrt(.604/4.9)
for d,g in((0,1),(4.2,.45),(8.4,.2)): put('fx',T('b07',L+d),ring([540,1310,2240,3900],[.05,.04,.03,.02],[.5,.4,.3,.2],.3)+.6*thud(170,.03,.3),.30*g)
def buzz(t0,t1,g): 
    n=int((t1-t0)*SR); u=np.arange(n)/SR; f=118+3*np.sin(u*5)+4*np.exp(-u/.1)*-8; ph=np.cumsum(f)/SR*2*np.pi; x=sum(np.sin(ph*k)/k**.7 for k in range(1,14))+.4*bp(rng.standard_normal(n),1800,6000)*(1+np.sin(ph)); x*=np.minimum(1,u/.02)*np.minimum(1,(u[-1]-u)/.03)*(1+.25*np.sin(2*np.pi*13*u)); put('fx',t0,x,g)
buzz(T('b07',54),T('b07',110),.040); buzz(T('b08',0),T('b08',36),.018); put('fx',T('b07',53.5),ring([2400,3800],[.01,.01],[.5,.4],.1),.2)
for a,b in((4,15),(22,33),(40,52),(58,68)): scrape(T('b09',a),(b-a)/24+.05,.16,250,1500,-.2); f=noise((b-a)/24); n=len(f); u=np.arange(n)/SR; put('fx',T('b09',a),np.sin(2*np.pi*(900*u+260*u*u))*np.hanning(n)*(.6+.4*np.sin(2*np.pi*31*u)),.018,-.1); clank(T('b09',b),.45,-.3)
for i in range(3): s=noise(.09); put('fx',T('b10',53+i*3.3),bp(s,500,3200)*np.hanning(len(s)),.16)
s=noise(.35); put('fx',T('b10',18),bp(s,900,4000)*np.hanning(len(s))*(np.sin(np.arange(len(s))/SR*2*np.pi*9)**2),.06)
scrape(T('b11',72),.9,.22,150,900,.1); [plop(T('b11',76+rng.uniform(4,24)),1.1,rng.uniform(0,.4)) for _ in range(46)]
for a,b in((3,16),(23,37),(44,60)): scrape(T('b12',a),(b-a)/24+.05,.34,70,520,0); scrape(T('b12',a),(b-a)/24,.05,1200,4000,0); clank(T('b12',b),.5,-.35)
# newsroom sting
def tone(m,d,k=5): u=np.arange(int(d*SR))/SR; f=440*2**((m-69)/12); return sum(np.sin(2*np.pi*f*h*u)/h**1.2 for h in range(1,k+1))*np.minimum(1,u/.008)*np.exp(-u/(d*.35))
def sting(t,g):
    for i,m in enumerate((62,62,69,74)): put('mus',t+i*.105,tone(m,.35 if i<3 else 1.3),g,-.1); put('mus',t+i*.105,tone(m-12,.35 if i<3 else 1.3),g*.8,.1)
    put('mus',t+.315,tone(66,1.3),g*.5,.3); put('mus',t+.315,thud(60,.2,.8),g*3)
sting(T('b13',-1),.045); sting(T('b17',-6),.045)
# shower water
def water(t0,t1,g,lo,hi,fi=.3,fo=.3):
    n=int((t1-t0)*SR); u=np.arange(n)/SR; e=np.minimum(1,u/fi)*np.minimum(1,(u[-1]-u)/fo)
    for c in(0,1): i=int(t0*SR); B['wat'][i:i+n,c]+=(bp(rng.standard_normal(n),lo,hi)+.5*bp(rng.standard_normal(n),200,900))*e*g
water(T('b14',-3),T('b16',0),.075,900,7500,.25,.05); water(T('b16',0),TOT,.022,700,3500,.05,1.0); scrape(T('b14',66),1.0,.13,1500,6500,0); [put('fx',T('b14',68+i*2),ring([3100+rng.uniform(-300,300),5200],[.02,.015],[.5,.3],.1),.05,rng.uniform(-.4,.4)) for i in range(11)]
for t in 6+54*rng.uniform(0,1,120)**.7: plop(T('b15',t+rng.uniform(4,8)),.8,rng.uniform(-.5,.5))
water(T('b15',0),T('b15',60),.03,150,700,.2,.1)
def rumble(t0,t1,g0,g1): n=int((t1-t0)*SR); g=np.linspace(g0,g1,n); put('fx',t0,(lp(rng.standard_normal(n),160)*2.2+bp(rng.standard_normal(n),300,1800)*.6)*g*(1+.35*np.clip(lp(rng.standard_normal(n),9)*25,-1,1)),1,-.25)
rumble(T('b16',4),T('b17',0),.02,.11); rumble(T('b17',0),T('b18',0),.06,.03); rumble(T('b18',0),T('b18',90),.03,.0)
t=T('b16',5)
while t<T('b18',70):
    u=t-T('b16',5); den=1.0 if t<T('b17',0) else .35 if t<T('b18',0) else .2; plop(t,rng.uniform(.3,.9)*(1 if den==1 else .7),rng.uniform(-.8,.3)); t+=rng.exponential(.018/den)
scrape(T('b18',28),.55,.10,1500,6000,-.5)
for i in range(4): s=noise(.08); put('fx',T('b18',94+i*3.4),bp(s,400,2600)*np.hanning(len(s)),.14,.1)
# room tone, plucked waltz shared with the sister film's style
nn=len(B['amb']); am=lp(rng.standard_normal(nn),420)*.010; B['amb'][:,0]=am; B['amb'][:,1]=np.roll(am,911)
def pluck(m,d=1.2,b=.5):
    f=440*2**((m-69)/12); p=int(SR/f); L_=int(d*SR); x=lp(rng.uniform(-1,1,p),2200+b*3500); o=np.zeros(L_); o[:p]=x-x.mean(); k=p
    while k<L_: e=min(k+p,L_); q=o[k-p:e-p]; r=np.r_[o[k-p-1] if k>p else 0,q[:-1]]; o[k:e]=.4985*(q+r); k=e
    return o*np.minimum(1,(L_-np.arange(L_))/(.05*SR))
C={'C':(48,55,60,64),'G7':(43,55,59,65),'F':(41,57,60,65),'Am':(45,57,60,64),'Dm':(50,57,62,65)}
def waltz(t0,t1,beat,g,mel=True):
    ch=['C','Am','Dm','G7','C','F','G7','C']; ML=[(67,None,72),(76,None,72),(74,None,69),(71,74,None),(72,None,76),(77,None,74),(71,None,74),(72,None,None)]; t=t0;i=0
    while t<t1-.1:
        c=C[ch[i//3%8]]; b=i%3; h=rng.uniform(0,.008)
        if b==0: put('mus',t+h,pluck(c[0],1.3,.2),g*.9)
        else: [put('mus',t+h,pluck(m,.35,.2),g*.26,-.25) for m in c[1:]]
        m=ML[i//3%8][b]
        if mel and m: put('mus',t+h,pluck(m,.9,.7),g*.5,.3)
        t+=beat; i+=1
waltz(.2,T('b03',2),.44,.40); waltz(T('b04',0),T('b06',0),.44,.26); waltz(T('b06',0),T('b07',14),.44,.18,False); waltz(T('b09',0),T('b11',0),.44,.30); waltz(T('b12',0),T('b13',-6),.44,.34); waltz(T('b14',4),T('b15',0),.50,.26)
e0=T('b18',112); [put('mus',e0+i*.06,pluck(m,1.8,.4),.36) for i,m in enumerate((48,55,60,64,72))]
ir=np.stack([bp(noise(.7)*np.exp(-np.arange(int(.7*SR))/SR/.17),300,6000) for _ in range(2)],1); ir/=np.sqrt((ir**2).sum(0))
rev=lambda x,w:x+w*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in range(2)],1)
v=B['vox']; ve=lp(np.abs(v).sum(1),4); duck=1-.6*np.clip(ve/(ve.max()*.3),0,1)
mix=rev(v,.20)*1.5+(rev(B['fx'],.22)+rev(B['mus'],.10)+B['wat'])*duck[:,None]+B['amb']; mix=mix[:N]; f=int(.8*SR); mix[-f:]*=np.linspace(1,0,f)[:,None]
mix=np.tanh(mix*1.2/np.quantile(abs(mix),.9995))*.88; sf.write('mix.wav',mix,SR)
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1); vv=(rev(v,.2)*1.5)[:N]; bg=((B['fx']+B['mus']+B['wat'])*duck[:,None])[:N]
print(TOT); 
for n in ORD: q=slice(int(ST[n]*SR),int((ST[n]+LEN[n]/24)*SR)); print(n,round(ST[n],1),'mix',db(mix[q]),'vox',db(vv[q]),'bg',db(bg[q]))
