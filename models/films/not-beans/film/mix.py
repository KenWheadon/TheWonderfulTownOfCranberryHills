"""mix.py OUT.wav : the sound of NOT BEANS. The lines come from vo/; everything else is played here, in code. The shop has its own music, out of a loudspeaker in the ceiling, and it never stops for anybody.
The Zebra brings his own music (strut.py) and it is taken off him at the door."""
import sys,re; import sound; from sound import *
sound.SRC=H+'/../' if os.path.exists(H+'/../vo') else H+'/'
import strut as Z
S={s['id']:s for s in SHOTS}; A=lambda i,t=0.:START[i]+t; Eo=lambda i:START[i]+S[i]['s']
shop,own=np.zeros((N,2)),np.zeros((N,2))
hz=lambda m:440*2**((m-69)/12)
# ---------------------------------------------------------------- the shop's music: a slow bossa on an organ that nobody has listened to since it was put in
MB=60/104
def organ(m,d): x=X(d); f=hz(m)*(1+.004*np.sin(2*np.pi*6*x)); p=2*np.pi*np.cumsum(f)/SR; return fade((np.sin(p)+.35*np.sin(2*p)+.18*np.sin(3*p)+.08*np.sin(4*p))*(.8+.2*np.sin(2*np.pi*6*x)),.02,.06)
def flute(m,d): x=X(d); p=2*np.pi*np.cumsum(hz(m)*(1+.007*np.sin(2*np.pi*5.2*x)*np.clip(x*3-.4,0,1)))/SR; return fade((np.sin(p)+.18*np.sin(2*p)+.03*nz(rng.normal(size=len(x)))),.04,.08)
CHM=[(48,(64,67,71)),(45,(64,67,72)),(50,(65,69,72)),(43,(65,69,71)),(48,(64,67,71)),(52,(62,67,71)),(53,(65,69,72)),(43,(62,65,71))]
TUNE=[(0,79,1.4),(1.5,76,.45),(2,74,.9),(3,72,.9),(4,76,2.4),(6.5,74,.4),(7,72,.9),(8,77,1.4),(9.5,74,.45),(10,72,.9),(11,69,.9),(12,74,2.6),(15,71,.45),(15.5,72,.4),(16,74,1.4),(17.5,72,.45),(18,71,.9),(19,67,.9),(20,71,1.9),(22,74,.9),(23,76,.9),(24,77,1.4),(25.5,76,.45),(26,74,.9),(27,69,.9),(28,71,2.8)]
def muzak(L,start=0.):
    o=np.zeros(int(L*SR)+3*SR)
    def ad(a,b,g):
        i=int(round((b-start)*MB*SR))
        if 0<=i<int(L*SR): a=a[:len(o)-i]; o[i:i+len(a)]+=a*g
    n=int(L/MB+start)+1
    for b in range(n):
        r,c=CHM[(b//4)%8]; q=b%4
        if q in(0,2): ad(bass(r if r>=43 else r+12,.5),b,.55); ad(bass((r if r>=43 else r+12)+7,.3),b+1.5,.35)
        for u in((0,1.5) if q==0 else (0,.5) if q==2 else ()): [ad(organ(m,.26),b+u,.10) for m in c]
        for u in(0,.5): ad(noise(.05,5000,12000)*np.exp(-X(.05)*60),b+u,.05 if u else .09)
        if (b%8) in(0,3,6): ad(fade(np.sin(2*np.pi*1650*X(.06))*np.exp(-X(.06)*70),.001,.02),b,.16)
        for a,m,d in TUNE:
            if int(a)==b%32: ad(flute(m,d*MB),b-b%32+a,.20)
    return filt(o[:int(L*SR)],330,3600)
def ceiling(t0,t1,g=.5,start=0.,die=0.):
    """from t0 to t1; die: seconds in which it runs down at the end, when the power goes"""
    a=muzak(t1-t0,start)
    if die: k=len(a)-int(die*SR); b=a[k:]; u=np.cumsum(np.linspace(1,.12,len(b))); a=np.concatenate([a[:k],np.interp(u,np.arange(len(b)),b)*np.linspace(1,.0,len(b))**.7])
    put(shop,fade(a,.02,.03),t0,g)
night=A('S26',S['S26']['clunk'][-1])
ceiling(0,night,.50,0.,.75); ceiling(A('S31'),Eo('S33'),.50,16.)
# ---------------------------------------------------------------- the Zebra's music
def lay(x,a,g,i=.01,o=.05): x=x.copy()*g; m,k=int(o*SR),int(i*SR); x[-m:]*=np.linspace(1,0,m)[:,None]; x[:k]*=np.linspace(0,1,k)[:,None]; j=int(a*SR); x=x[:N-j]; own[j:j+len(x)]+=x
def stab(t,ms=(52,58,64,70),g=.26,d=.5): put(own,Z.brass(ms,d),t,g); put(own,Z.KI,t,.7); put(own,Z.SN,t,.28)
def vib(t,ms,g=.07,d=2.4,k=.05): [put(own,Z.vibes(m,d),t+k*i,g,-.2+.1*i) for i,m in enumerate(ms)]
B102=60/102
lay(Z.groove(2.9,102,1,1,1,1),0,.50,.01,.02); stab(2.9,(52,55,59,64),.2,.3)                                      # he walks up to the till with it
d_=A('S16',S['S16']['thud'][0])-A('S15'); lay(Z.groove(d_,102,1,0,1,1,start=0),A('S15'),.50,.01,.012)                # he takes it home, as far as the door
put(own,band(rng.normal(size=int(.30*SR)),1500,700)*np.exp(-X(.30)*6)*np.linspace(1.6,.4,int(.30*SR)),A('S16',S['S16']['thud'][0]),.10)
# in the dark: his own tune, one note at a time
for t,m in((.10,76),(.75,79),(1.0+2.55,74),(1.0+3.0,71)): put(own,Z.vibes(m,2.2),A('S27',t),.12,-.1)
[put(own,strs(m,Eo('S27')-A('S27')+.4),A('S27'),.10,p) for m,p in((40,0),(52,-.3),(59,.3))]
[put(own,strs(m,3.6),A('S28',.6),.07,p) for m,p in((45,0),(57,.3))]; vib(A('S28',2.35),(76,80,83,88,92),.055,2.6,.07)        # something with a horn
for k,(t,m) in enumerate(((.15,64),(.9,64),(1.55,67),(2.25,64),(2.9,64))): put(own,pluck_(m) if 0 else Z.pluck(m,.5),A('S29',t),.20,.1)
vib(A('S30',.70),(52,59,64,67,71),.075,2.4,.03); [put(own,strs(m,1.6),A('S30',1.0),.07) for m in(40,52,55)]
# a hundred
t=A('S33',1.65)
for k,(c,d) in enumerate((((48,55,64,67,72),.55),((53,57,65,69,77),.55),((55,59,67,74,79),1.1))): put(own,Z.brass(c,d,1.),t+(0,.55,1.1)[k],.20,-.1); [put(own,strs(m,d+.1),t+(0,.55,1.1)[k],.12) for m in c[:3]]
put(own,noise(1.4,4000,14000)*np.exp(-X(1.4)*3),t+1.1,.04)
g0,g1=A('S34'),Eo('S35'); lay(Z.groove(g1-g0,144,1,1,1,1),g0,.50,.01,.05); stab(g1-.02,(52,56,59,64),.22,.6)
vib(A('S36',.15),(52,59,64,68,71),.05,3.2,.05); vib(A('S36',3.5),(57,61,64,69,73,76),.06,3.,.06)
q=A('S38',S['S38']['ting']); lay(Z.groove(q-A('S37'),102,0,0,1,1,start=0),A('S37'),.36,.01,.012); put(own,band(rng.normal(size=int(.30*SR)),1500,700)*np.exp(-X(.30)*6),q,.12)
[put(own,strs(m,Eo('S39')-q-.25,9.),q+.15,.05,p) for m,p in((64,-.3),(65,.3))]
lay(Z.groove(3.55,102,1,1,1,1,start=0),A('S41',.15),.52,.004,.02); stab(A('S41',3.72),(52,56,59,64,68),.28,.8)
# ---------------------------------------------------------------- noises
def beep(t,g=.30): x=X(.13); put(fx,fade(np.sin(2*np.pi*1480*x)+.25*np.sin(2*np.pi*2960*x),.002,.012),t,g)
def clop(t,g=.5,pan=0.,f=620): x=X(.11); put(fx,fade(np.sin(2*np.pi*f*(1+.5*np.exp(-x*140))*x)*np.exp(-x*46)+.5*np.sin(2*np.pi*f*2.32*x)*np.exp(-x*70)+.35*nz(noise(.11,700,5000))*np.exp(-x*110),.0008,.02),t,g,pan)
def hum(t0,t1,g=.03,f=60): x=X(t1-t0); put(fx,fade(np.sin(2*np.pi*f*2*x)+.5*np.sin(2*np.pi*f*4*x)+.3*nz(noise(t1-t0,3000,9000)),.05,.05),t0,g)
def belt(t0,t1,g=.10): x=X(t1-t0); put(fx,fade(nz(noise(t1-t0,60,420))*(.8+.2*np.sin(2*np.pi*7*x))+.25*np.sin(2*np.pi*98*x),.06,.08),t0,g)
def rustle(t,d=.35,g=.12,pan=0.): x=X(d); put(fx,fade(nz(noise(d,1800,11000)*(rng.random(len(x)//900+1).repeat(900)[:len(x)]**3))*np.sin(np.pi*x/d)**.7,.01,.05),t,g,pan)
def metal(t,g=.2,f=1900,pan=0.): x=X(.35); put(fx,fade(sum(np.sin(2*np.pi*f*r*x)*w*np.exp(-x*k) for r,w,k in((1,1,18),(1.47,.7,22),(2.09,.6,28),(3.3,.4,40))),.0006,.05),t,g,pan)
def footsteps(t0,t1,every,g=.20,pan=0.): [step(t,g,pan) for t in np.arange(t0,t1,every)]
def motor(t0,t1,g=.22):
    x=X(t1-t0); f=190+60*(1-np.exp(-x*9))+4*np.sin(2*np.pi*11*x); p=np.cumsum(f)/SR; put(fx,fade(filt((2*(p%1)-1)+.6*np.sign(np.sin(2*np.pi*p*2.01)),160,4200)*(.85+.15*np.sin(2*np.pi*31*x)),.03,.02),t0,g)
hum(0,night,.012); hum(A('S31'),Eo('S33'),.012)
for s in SHOTS:
    i=s['id']; [beep(A(i,t)) for t in s.get('beep',[])]
    if 'alarm' in s: a0=A(i,s['alarm']); alarm(a0,Eo(i)-a0+(.0 if i=='S16' else -.02),.075,0,1900); 
    for t in s.get('thud',[]): thump(A(i,t),1.1); put(fx,nz(noise(.25,200,3000))*np.exp(-X(.25)*22),A(i,t),.55); metal(A(i,t)+.02,.10,900)
    for t in s.get('clunk',[]): bang(A(i,t),.55); put(fx,fade(np.sin(2*np.pi*70*X(.5))*np.exp(-X(.5)*9),.002,.1),A(i,t),.5)
    for k,t in enumerate(s.get('hoof',[])): clop(A(i,t),.30+.07*k,.65-.08*k,640 if k%2 else 560)
    if s.get('gallop'):
        for k in range(int(s['s']/.5)+1): [clop(A(i,k*.5+o),.42,.1,f) for o,f in((0,560),(.09,640),(.20,600),(.29,700)) if k*.5+o<s['s']]
belt(A('S01',.0),A('S03',.35),.05); belt(A('S31'),A('S31',1.85),.10); thump(A('S31',1.87),.15)
footsteps(.15,2.5,.545,.24,-.15); footsteps(A('S15',.15),A('S16',1.35),.46,.24)
metal(A('S03',.35),.12); metal(A('S03',1.45),.22,1500); cloth(A('S04',.1),.6,.12); cloth(A('S06',.95),.3,.08)
swoosh(A('S08',.15),.25,.08); swoosh(A('S10',.1),.3,.07); metal(A('S10',.25),.06,2300); cloth(A('S11',.05),.4,.12); cloth(A('S13',.05),.4,.12); cloth(A('S14',1.75),.35,.12)
air(A('S16',.95),.42,300,2600,.16); squeak=lambda t:creak(t,.35,.10,0,60,90)
mic=A('S17',.05); click(mic+.05,.25)
air(A('S20'),1.05,120,900,.20); thump(A('S20',1.08),.35); cloth(A('S21',.1),.4,.12)
swoosh(A('S22',1.05),.8,.24); air(A('S23',.05),1.5,120,900,.16,.3,.4); cloth(A('S23',1.0),1.6,.12)
swoosh(A('S24',.10),.45,.26); click(A('S24',1.15),1.0); thump(A('S24',1.16),.35); metal(A('S24',1.17),.10,1100); cloth(A('S25',.05),.6,.14)
footsteps(A('S26',.1),A('S26',4.0),.62,.16,.2); hum(night,Eo('S30'),.006)
rustle(A('S28',2.4),.4,.06,.4); rustle(A('S29',1.45),.4,.08,.2)
x=X(.55); put(fx,fade(nz(noise(.55,200,1800))*np.sin(np.pi*x/.55)**2*(.6+.4*np.sin(2*np.pi*23*x)),.02,.1),A('S29',2.55),.22,.25)       # it breathes out
cloth(A('S30',.6),.3,.10); rustle(A('S32',.2),.7,.12); swoosh(A('S32',.25),.6,.06); cloth(A('S33',1.6),.4,.12)
[rustle(A('S34')+t,.22,.07,-.1) for t in np.arange(0,Eo('S35')-A('S34'),.25)]
birds(A('S36'),S['S36']['s'],.03); creak(A('S36',3.5),.55,.28); [clop(A('S36',t),.2,.4,f) for t,f in((4.9,560),(5.25,640))]
metal(A('S37',.15),.16,1700); metal(A('S37',.5),.14,1500); click(A('S37',.75),1.3); metal(A('S37',.75),.40,1300); thump(A('S37',.76),.3); cloth(A('S38',.05),.45,.12)
ding(q,.34,2637); cloth(A('S39',.2),.3,.08); tick(A('S39',.30),.12)
[motor(A('S39',a),A('S39',b),.24) for a,b in S['S39']['whirr']]; metal(A('S39',2.05),.10,2100)
air(A('S40'),S['S40']['s'],90,600,.10,.3,.4); birds(A('S40'),S['S40']['s'],.03)
for a,b in S['S40']['rattle']:
    for t in np.arange(a,b,.085): put(fx,fade(nz(noise(.09,80,900))*np.exp(-X(.09)*42),.001,.02),A('S40',t),.42*rng.uniform(.7,1.1)); metal(A('S40',t+.02),.07*rng.uniform(.5,1.2),1300*rng.uniform(.95,1.05))
y=X(2.9); mo=filt(sum(np.sign(np.sin(2*np.pi*(240*k)*y)) for k in(1,2.01)),120,700); put(fx,fade(mo,.05,.1),A('S40',.1),.035)       # and, inside, the motor
# ---------------------------------------------------------------- the lines
def indoors(v): return filt(v,140,2400)+.38*filt(v,2400,8500)          # through a front door
def tannoy(v): return filt(np.tanh(filt(v,380,3400)*4),350,3600)
def rug(v): return filt(v,90,1500)+.22*filt(v,1500,4500)
voices(gain=dict(z23=1.05,b07=.9,z14=.95,z22=1.),pan=dict(b01=.12,b02=.15,b09=.25,z16=-.05),through=dict(z23=indoors,b07=tannoy,z12=rug))
# ---------------------------------------------------------------- one mix, loud enough for a phone: the words on top, everything else makes room
env=lambda b,w:np.convolve(np.abs(b).sum(1),np.ones(w)/w,'same')
talk=np.convolve(np.clip(env(vo,3000)/.03,0,1),np.ones(3500)/3500,'same')[:,None]; has=np.convolve(np.clip(env(own,6000)/.03,0,1),np.ones(9000)/9000,'same')[:,None]
bed_=room(shop,.6,.30)*.90*(1-.62*has)*(1-.45*talk)+room(own,.3,.10)*1.10*(1-.58*talk)+room(fx,.45,.18)*1.35*(1-.42*talk); wet_=room(vo,.38,.10)*1.35; out=bed_+wet_
e=np.sqrt(np.convolve((out**2).sum(1),np.ones(2200)/2200,'same'))+1e-6; out*=np.minimum(1,(.32/e))[:,None]**.5; out=np.tanh(out*1.05); out[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))[:,None]; raw=out.astype(np.float32).tobytes()
def loudness(p): r=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; r=r[r.rindex('Summary'):]; return float(re.search(r'I:\s+(-?[\d.]+)',r)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',r)[1])
g=0.
for _ in range(5):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',f'volume={g}dB,alimiter=limit=0.84:attack=4:release=60:level=false','-ar','48000',sys.argv[1]],input=raw,check=True); L,P=loudness(sys.argv[1]); print('loudness',L,'peak',P,'gain',round(g,2))
    if abs(L+14)<.15: break
    g+=-14-L
pres=lambda a:np.stack([filt(a[:,k],400,5000) for k in(0,1)],1); dB=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-6); vv,rr,al=pres(wet_),pres(bed_),out
for s in SHOTS:
    i,j=int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR); on=np.abs(vv[i:j]).sum(1)>.03; print(s['id'],f'{dB(al[i:j]):.0f}',s['name'],'words over the rest %.0f dB'%(dB(vv[i:j][on])-dB(rr[i:j][on])) if on.sum()>3000 else '',flush=True)
