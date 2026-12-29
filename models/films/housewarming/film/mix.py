"""mix.py OUT.wav : HOUSEWARMING soundtrack. The voices are recorded with Kokoro; every effect and all the music are made here."""
import sys,os,re,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS
from edit import TOTAL,START,EDL
SRC=os.path.dirname(H)+'/'; SR=44100; END=4.0; N=int((TOTAL+END)*SR); rng=np.random.default_rng(3); D={s['id']:s['s'] for s in SHOTS}
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{SRC}{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
fx,mu,vo,amb=(np.zeros((N,2)) for _ in range(4))
def put(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR)); a=a[-i:] if i<0 else a; i=max(i,0); a=a[:max(0,N-i)]*g; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.004,o=.05): a=a.copy(); n,m=max(1,int(i*SR)),max(1,int(o*SR)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def filt(a,lo=0,hi=20000): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X/(1+(q/hi)**4)*(1-1/(1+(q/max(lo,1))**4)),len(a))
def band(a,f,w): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X*np.exp(-((q-f)/w)**2),len(a))
def speed(a,r): return np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a)
noise=lambda d:rng.normal(size=int(d*SR)); X=lambda d:np.arange(int(d*SR))/SR
hz=lambda m:440*2**((m-69)/12)
def pno(m,d,g=1.): t=X(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.4+.9*k))/k**1.25 for k in range(1,8)),.003,.08)*g
def uke(m,d=.35): t=X(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(7+3.*k))/k**.9 for k in range(1,9)),.002,.05)
def glk(m,d=1.1): t=X(d); f=hz(m); return fade((np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*9)+.15*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*20))*np.exp(-t*4.5),.001,.1)
def whi(m,d): t=X(d); f=hz(m)*(1-.03*np.exp(-t*40)); return fade(np.sin(2*np.pi*np.cumsum(f*(1+.006*np.sin(2*np.pi*5.6*t)*np.minimum(1,t*5)))/SR)+.05*filt(noise(d),1500,5000),.03,.06)
def bs(m,d): t=X(d); f=hz(m); return fade((np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*5)+.2*np.sin(6*np.pi*f*t)*np.exp(-t*9))*np.exp(-t*3.),.005,.06)
def pizz(m,d=.45): t=X(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(8+4*k))/k**.8 for k in range(1,10))+.25*filt(noise(d),200,1800)*np.exp(-t*90),.002,.05)
def clar(m,d): t=X(d); f=hz(m)*(1+.004*np.sin(2*np.pi*5*t)); p=2*np.pi*np.cumsum(f)/SR; return fade(np.sin(p)+.45*np.sin(3*p)+.22*np.sin(5*p)+.08*np.sin(7*p),.02,.05)*.6
def strg(m,d,g=1.,a=.12):
    t=X(d); o=0
    for dt in(-.06,.0,.07): f=hz(m+dt); p=2*np.pi*np.cumsum(f*(1+.005*np.sin(2*np.pi*(5.3+dt*4)*t+dt*20)))/SR; o=o+sum(np.sin(k*p+k*dt*30)/k**1.35 for k in range(1,9))
    return fade(o/3,min(a,d/3),min(.18,d/3))*g
def choir(m,d,a=.25,o=.5):
    """a small choir singing aah"""
    t=X(d); y=0
    for i in range(6): f=hz(m+rng.normal(0,.09))*(1+.007*np.sin(2*np.pi*rng.uniform(4.6,6.2)*t+rng.uniform(0,6))); p=2*np.pi*np.cumsum(f)/SR+rng.uniform(0,6); y=y+sum(np.sin(k*p)/k for k in range(1,int(min(24,5200/hz(m)))+1))
    Y=np.fft.rfft(y); q=np.fft.rfftfreq(len(y),1/SR); H_=np.exp(-((q-760)/210)**2)+.55*np.exp(-((q-1180)/230)**2)+.25*np.exp(-((q-2700)/420)**2)+.35*np.exp(-(q/420)**2); y=np.fft.irfft(Y*H_,len(y)); y=y/(np.sqrt((y**2).mean())+1e-9)*.35; return fade(y,min(a,d/3),min(o,d/3))
def ad(o,a,t,g,p=0.):
    i=int(t*SR); a=a[:max(0,len(o)-i)]; o[i:i+len(a),0]+=a*g*(1-max(0,p)); o[i:i+len(a),1]+=a*g*(1+min(0,p))
def bake(a,b,o,fin=.01,fo=.04):
    m,n=int(fo*SR),int(fin*SR); o=o[:int((b-a)*SR)].copy(); o[-m:]*=np.linspace(1,0,m)[:,None]; o[:n]*=np.linspace(0,1,n)[:,None]; i=int(a*SR); o=o[:N-i]; mu[i:i+len(o)]+=o
# sneaking about: plucked strings and a clarinet
E=60/112.; SB=[(38,45),(38,44),(36,43),(33,40)]; SM=[(0,62),(.5,65),(1,69),(1.5,68),(2,69),(3,65),(4,62),(4.5,64),(5,65),(5.5,64),(6,61),(8,60),(8.5,64),(9,67),(9.5,66),(10,67),(11,64),(12,57),(12.5,61),(13,64),(13.5,67),(14,70),(15,69)]
def sneak(a,b,g=1.,start=0,up=0,fo=.06):
    L=b-a; o=np.zeros((int(L*SR)+SR,2))
    for k in range(int(L/(4*E))+1):
        t=k*4*E; r,f=SB[(k+start)%4]
        for q,m in((0,r),(1,f),(2,r),(3,f)): ad(o,pizz(m+up+12*0,.6),t+q*E,.42)
        for q in(1.5,3.5): ad(o,pizz(r+24+up,.3),t+q*E,.12,.3); ad(o,pizz(r+27+up,.3),t+q*E,.12,.3)
    for k in range(int(L/(16*E))+2):
        for q,m in SM:
            u=(16*k+q-4*start)*E
            if 0<=u<L: ad(o,clar(m+up,E*.38),u,.10,-.2); ad(o,pizz(m+12+up,.3),u,.05,.2)
    bake(a,b,o*g,.01,fo)

ES=START; BY={x['c']:x for x in EDL}
def C(c,t=0): return max(0.,ES[c]+t-BY[c]['a'])
T=lambda c,t: C(c,t)
exec(open(H+'/score_lib.py').read(),globals())
def F(a,c,t,g=1.,pan=0.): put(fx,a,C(c,t),g,pan)
def A(a,c,t,g=1.,pan=0.): put(amb,a,C(c,t),g,pan)
# ---------------------------------------------------------------- the voices
LINES=[]
for x in EDL:
    s=next(q for q in SHOTS if q['id']==x['s'])
    for n,t in s.get('vo',[]):
        a=voice(load('vo/'+n)); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17; put(vo,fade(a,.005,.05),C(x['c'],t),1.,0); LINES.append((n,x['c'],t-x['a'],len(a)/SR,x['len']))
# ---------------------------------------------------------------- sounds
def ding(c,t,f,g=.35,d=1.6): u=X(d); F(fade(sum(np.sin(2*pi*f*k*u)*np.exp(-u*(1.6+1.3*k))/k**1.1 for k in(1,2.76,5.4))*1.,.001,.2),c,t,g)
def doorbell(c,t): ding(c,t,659.3,.30); ding(c,t+.42,523.3,.30)
def handbell(c,t): [ding(c,t+.13*i,1568*(1+.004*i),.10,.7) for i in range(5)]
def bikebell(c,t): [ding(c,t+.16*i,2100,.13,.5) for i in range(2)]; [ding(c,t+.9+.16*i,2100,.11,.5) for i in range(2)]
def creak(c,t,d=.7,g=.10,f0=520): u=X(d); F(fade(band(noise(d),f0,140)*(1+np.sin(2*pi*(28+18*u)*u))*3+.4*np.sin(2*pi*np.cumsum(f0*(1+.25*np.sin(2*pi*1.3*u)))/SR)*np.abs(np.sin(2*pi*31*u)),.05,.15),c,t,g)
def thud(c,t,g=.45): u=X(.35); F(fade(np.sin(2*pi*np.cumsum(70*np.exp(-u*6)+40)/SR)*np.exp(-u*12)+.3*filt(noise(.35),80,900)*np.exp(-u*20),.002,.08),c,t,g)
def whoosh(c,t,d=.4,g=.12,f=900): u=X(d); F(fade(band(noise(d),f,500)*np.sin(pi*u/d)**2*3,.01,.05),c,t,g)
def flop(c,t,g=.25): u=X(.18); F(fade(filt(noise(.18),150,1800)*np.exp(-u*28)*2,.002,.04),c,t,g)
def roll(c,t,d,g=.10,rate=7.): u=X(d); F(fade(filt(noise(d),90,700)*(1+.6*np.sin(2*pi*rate*u))+.3*np.where((u*rate*2)%1<.08,1,0)*filt(noise(d),1500,5000),.2,.3),c,t,g)
def freewheel(c,t,d,g=.10,rate=14.): u=X(d); F(fade(np.where((u*rate)%1<.15,1.,0)*filt(noise(d),2500,8000)*1.5+.3*filt(noise(d),100,500),.1,.3),c,t,g)
def squeal(c,t,d=.5,g=.08): u=X(d); F(fade(np.sin(2*pi*np.cumsum(2400+300*np.sin(2*pi*9*u))/SR)*np.sin(pi*u/d),.02,.1),c,t,g)
def flint(c,t,g=.35): u=X(.06); F(fade(filt(noise(.06),2500,9000)*np.exp(-u*120)*2+(np.sin(2*pi*4200*u))*np.exp(-u*200)*.4,.0005,.01),c,t,g)
def beep(c,t,f=1336,g=.05): u=X(.09); F(fade(np.sin(2*pi*f*u)+np.sin(2*pi*770*u),.005,.02),c,t,g)
def jet_(c,t,d,g=.30): u=X(d); F(fade(filt(noise(d),150,2500)*(1+.3*np.sin(2*pi*11*u))+.5*filt(noise(d),2000,6000),.05,.15),c,t,g)
def hose(c,t,d,g=.22): u=X(d); F(fade(filt(noise(d),900,9000)*(1+.15*np.sin(2*pi*6*u))+.4*filt(noise(d),120,600),.08,.3),c,t,g)
def sizzle(c,t,d,g=.10): u=X(d); F(fade(filt(noise(d),3000,11000)*(.6+.4*np.sin(2*pi*.7*u))*np.exp(-u/d*1.5),.2,.6),c,t,g)
def drip(c,t,g=.12): u=X(.12); F(fade(np.sin(2*pi*np.cumsum(900+1400*u/.12)/SR)*np.exp(-u*45),.001,.02),c,t,g)
def scribble(c,t,d,g=.10): u=X(d); F(fade(band(noise(d),3200,900)*(.4+.6*np.abs(np.sin(2*pi*5.5*u)))*2,.02,.05),c,t,g)
def fire_bed(c,t,d,g=1.,fi=.3,fo=.5): a=crackle(d,18,int(t*7))*.8+roar(d,int(t*5))*.9; put(amb,fade(a,fi,fo),C(c,t),g)
def steps(c,t0,t1,rate=1.36/.73,g=.20):
    t=t0
    while t<t1: step(c,t,g,soft=False); t+=1/rate
# S01: the door, his boots, the door shuts
creak('S01',.15,.65,.09); steps('S01',.75,3.6); thud('S01',3.92,.30)
# S03, S07, S10: the phone, a few beeps before he speaks
for c in('S03','S07','S10'): [beep(c,.05+.10*i,(1209,1336,1477)[i%3]) for i in range(3)]
doorbell('S04',.12); creak('S04',.45,.55,.08,610)
whoosh('S05',.62,.40,.14,700); flop('S05',1.0,.40); flop('S05',1.42,.18)
for i in range(4): beep('S06',1.0+.12*i,(1209,1477,1336,1209)[i])
handbell('S08',.15); roll('S08',.35,2.3,.13)
bikebell('S11',.18); freewheel('S11',.35,3.3,.10,13.); roll('S11',.35,3.3,.05,5.); squeal('S11',3.15,.55,.07)
for t in(.25,.65): flint('S15',t)
jet_('S16',1.15,.65,.28); whomp('S16',1.42,1.0)
fire_bed('S16',1.45,1.4,.45,.3,.1); fire_bed('S17',0,3.6,.14,.05,.1); fire_bed('S18',0,2.6,.25,.05,1.6)
hose('S18',0,3.0,.26); sizzle('S18',.4,2.8,.14)
sizzle('S19',0,3.0,.07); drip('S19',1.4); drip('S19',3.1,.09); drip('S20',1.9,.07)
scribble('S20',2.45,.95,.10)
# room tone: a quiet house at night
put(amb,loopn(TOTAL+END,60,260,4)*.035,0.)
# ---------------------------------------------------------------- music. Each delivery lifts the plucked theme one semitone
def chord(ms,d,g): return sum(pno(m,d,g) for m in ms)
o=np.zeros((int(9*SR),2))
for i,(t,ms) in enumerate(((0,(48,55,64)),(2.1,(45,52,60)),(4.2,(41,48,57)),(6.3,(43,50,59)))): ad(o,chord(ms,2.6,.20),t,1.)
bake(C('S01',.3),C('S02',3.4),o[:int((C('S02',3.4)-C('S01',.3))*SR)],.02,1.2)
sneak(C('S04',.12),C('S06',2.8),.55,0,0); sneak(C('S08',.15),C('S09',4.6),.55,1,1); sneak(C('S11',.18),C('S13',3.6),.6,2,2)
o=np.zeros((int(5*SR),2)); ad(o,chord((48,55,60,64),3.6,.16),.1,1.); ad(o,pno(72,2.5,.10),.9,1.); bake(C('S14',.9),C('S14',4.2),o,.02,.8)
# the end: a little sting on the last word, then the end card
o=np.zeros((int(4*SR),2)); [ad(o,pizz(m,.5),i*.14,.35) for i,m in enumerate((60,64,67,72))]; ad(o,chord((48,60,64,67),2.8,.18),.6,1.); bake(C('S20',4.55),TOTAL+END,o,.005,1.5)

exec(open(H+'/score_tail.py').read(),globals())
vx=room(vo,.3,.05); bd=room(fx,.4,.12)*.62*(1-.80*ev)+room(mu,.35,.10)*.62*(1-.83*ev)+amb*(1-.5*ev)
m=(vx+bd)*np.minimum(1,(N-np.arange(N))/(.15*SR))[:,None]
w=int(.03*SR); e_=np.sqrt(np.convolve((m**2).mean(1),np.ones(w)/w,'same')+1e-9); m=m*np.minimum(1,(e_/.15)**(1/1.8-1))[:,None]
G=1.3; O=sys.argv[1]
for it in range(8):
    y=limit(m*G,.80); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-ar','48000','-c:a','pcm_s24le',O],input=y.astype(np.float32).tobytes(),check=True); L=lufs(O)
    if abs(L[0]+14)<.15: break
    G*=10**((-14-L[0])/20)
print('LUFS, LRA, true peak',L,'len',len(y)/SR,'clipped',int((np.abs(y)>.99).sum()))
bp=lambda x:np.fft.irfft(np.fft.rfft(x)*((lambda q:(q>400)&(q<5000))(np.fft.rfftfreq(len(x),1/SR))),len(x)); r=lambda x:np.sqrt((x**2).mean())
for n,c,t,d,ln in LINES: a=int((ES[c]+t)*SR); b=a+int(d*SR); print(n,'over the rest %.0f dB'%(20*np.log10(r(bp(vx[a:b].mean(1)))/r(bp(bd[a:b].mean(1))+1e-12))),'CUT' if t+d>ln+.08 else '',end=' | ')
print(); print(len(LINES),'lines')
