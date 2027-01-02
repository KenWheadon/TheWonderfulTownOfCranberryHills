"""mix.py OUT.wav : the soundtrack of NOW WITH HAM. A small, very proud theatre band in C major: tuba, banjo, piano, two trumpets, a trombone that gives up, drums. Everything that is not a voice is played here, in code.
Bernard comes from song.py (out/b_song.npy, out/b_no.npy), the spoken lines from vo/. From the sliding spotlight to the last NO there is no music at all."""
from master import *; import beats as BE; at=BE.at; SB=lambda n,t=0.:START[n]+t
drums,low_,keys,brass,vox=bus(),bus(),bus(),bus(),bus(); Q=at
def dr(f0,f1,k,d,q=0.,lo=800,hi=9000): x=X(d); return fade((np.sin(2*np.pi*np.cumsum(f0*np.exp(-x*k)+f1)/SR)+q*nz(noise(d,lo,hi))*np.exp(-x*k*.8))*np.exp(-x*8/d*.8),.001,.02)
KICK=np.tanh(dr(110,46,24,.30)*1.7); _x=X(.20); SNARE=nz(nz(noise(.20,900,9500))*np.exp(-_x*21)+.6*np.sin(2*np.pi*205*_x)*np.exp(-_x*24)); CRASH=nz(noise(2.2,3000,14000)*np.exp(-X(2.2)*2.3)); CHOKE=CRASH[:int(.30*SR)]*np.linspace(1,0,int(.30*SR))**1.5
def block(t,f=900,g=.3,pan=.3): x=X(.09); put(drums,fade(np.sin(2*np.pi*f*x)*np.exp(-x*60)+.4*np.sin(2*np.pi*f*2.7*x)*np.exp(-x*90),.0005,.02),t,g,pan)
def tuba(m,d=.30): x=X(d); p=2*np.pi*np.cumsum(hz(m)*(1-.03*np.exp(-x*60)))/SR; return fade(np.tanh(1.5*(np.sin(p)+.6*np.sin(2*p)+.35*np.sin(3*p)+.18*np.sin(4*p)))*np.exp(-x*3.2),.012,.06)
def pluck(m,d=.34,b=.5):
    """a banjo string (Karplus-Strong)"""
    n=int(SR/hz(m)); r=np.random.default_rng(int(m*7)); y=np.zeros(int(d*SR)); y[:n]=r.uniform(-1,1,n); k=n
    while k<len(y): j=min(n,len(y)-k); a=y[k-n:k-n+j]; c=np.r_[y[max(0,k-n-1)],a[:-1]]; y[k:k+j]=.987*(b*a+(1-b)*c); k+=j
    return fade(filt(y,180,6500),.001,.05)
def piano(m,d=.5): x=X(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*x+k)*np.exp(-x*(3+1.6*k))/k**1.1 for k in range(1,8)),.002,.06)
def tpt(m,d,m0=None,br=4200):
    """an open trumpet, proud"""
    x=X(d); b=(m0 if m0 else m-.5)+(m-(m0 if m0 else m-.5))*np.clip(x/.05,0,1); f=hz(b+.18*np.clip((x-.18)/.2,0,1)*np.sin(2*np.pi*5.8*x)); p=2*np.pi*np.cumsum(f)/SR; a=sum(np.sin(p*k)*w for k,w in((1,.7),(2,.9),(3,1.),(4,.85),(5,.65),(6,.45),(7,.3),(8,.2),(9,.12))); return fade(filt(a,200,br)*(.8+.2*np.exp(-x*9)),.018,.05)*.2
def bone(ns,vib=.35):
    """a trombone from note to note: (seconds, note)"""
    T_=[a for a,_ in ns]; d=T_[-1]; x=X(d); m=np.interp(x,T_,[b for _,b in ns]); p=2*np.pi*np.cumsum(hz(m+vib*np.sin(2*np.pi*5.5*x)))/SR; wah=.55+.45*np.sin(2*np.pi*3.3*x-1.2); a=sum(np.sin(p*k)/k**.7 for k in range(1,9)); return fade(filt(a,90,900)*.6+filt(a,600,2600)*wah*.6,.02,.08)*.28
C=(36,(60,64,67)); G=(31,(59,62,65,67)); F=(41,(60,65,69)); D=(38,(57,60,62,66)); A=(33,(60,64,69))
def oom(b,ch,k=1.,alt=None):
    """one beat: tuba on it, banjo, piano and snare after it"""
    r,cd=ch; r=alt if alt else r; r=r if r>=36 else r+12; put(low_,tuba(r-0),Q(b),.62*k); put(drums,KICK,Q(b),.55*k)
    for i,m in enumerate(cd): put(keys,pluck(m+0),Q(b+.5)+.004*i,.24*k,-.45); put(keys,piano(m+12,.22),Q(b+.5),.085*k,.4)
    put(drums,SNARE[:int(.09*SR)]*np.linspace(1,0,int(.09*SR)),Q(b+.5),.30*k); [put(keys,pluck(cd[j%len(cd)]+12),Q(b+.25*j),.11*k,-.45) for j in(1,3)]
def hit(b,ch,d=.28,g=1.,top=0): [put(brass,tpt(m+top,d),Q(b),.30*g,p) for m,p in zip(ch[1],(-.4,.1,.4,.2))]; put(low_,tuba(ch[0] if ch[0]>=36 else ch[0]+12,d+.1),Q(b),.75*g); put(drums,KICK,Q(b),.9*g); put(drums,SNARE,Q(b),.55*g); [put(keys,piano(m+12,.6),Q(b),.10*g) for m in ch[1]]
def run(b0,ns,d=.25,g=.20,pan=.35): [put(brass,tpt(m,at(d)*.9),Q(b0+d*i),g,pan) for i,m in enumerate(ns)]
# ---- the song
put(drums,CRASH,Q(0),.34); hit(0,C); oom(1,C,1.,31+12); oom(2,G); hit(3,G,.34,1.05); put(drums,CRASH,Q(3),.28); run(3.5,(71,74),.25,.16)
oom(4,A); put(low_,tuba(38),Q(5),.5); put(brass,bone([(0,55),(.07,55),(.16,53),(.30,53),(.40,50),(.46,46)]),Q(5)+.02,1.45,-.1)      # the trombone gives up with the noodle
hit(6,C,.14,.9); hit(6.5,D,.14,.7); hit(7,G,.34,1.1); put(drums,CRASH,Q(7),.3); run(7.5,(67,71),.25,.16)
[oom(b,c,.62) for b,c in((8,C),(9,C),(10,F),(11,G))]; run(11.5,(67,69),.25,.14)
[oom(b,c,.85) for b,c in((12,C),(13,C),(14,F),(15,F))]; hit(13.5,C,.18,.6); hit(15.5,F,.18,.7); put(drums,CRASH,Q(13.5),.16); put(drums,CRASH,Q(15.5),.18); [put(drums,SNARE,Q(13.5+.125*i),.16+.03*i) for i in range(4)]; run(13.25,(76,79,76),.25,.12); run(15.25,(77,81,77),.25,.12)
[oom(b,c,1.05) for b,c in((16,C),(17,C),(18,F),(19,G))]; [put(brass,tpt(m,at(.9)),Q(b),.16,.3) for b,m in((16,72),(17,71),(18,69),(19,74))]
n=14; [put(drums,SNARE,Q(18.25+1.75*i/n),.08+.34*(i/n)**1.6,.1) for i in range(n)]
E1=21.62; x=X(at(E1-20)); tr=.72+.28*np.sin(2*np.pi*11*x); put(drums,CRASH,Q(20),.42); hit(20,C,.3,1.2); [put(brass,tpt(m,at(E1-20))*tr,Q(20),.25,p) for m,p in((64,-.5),(67,.1),(72,.5),(76,.2))]; put(low_,tuba(36,at(E1-20)),Q(20),.6); [put(keys,piano(60+(0,4,7,12)[i%4]+12*(i%8>3),.3),Q(20)+.062*i,.11,.4*(-1)**i) for i in range(11)]; [put(drums,SNARE,Q(20)+.055*i,.10+.02*i) for i in range(13)]
for b in(drums,low_,keys,brass): i=int(Q(E1)*SR); k=int(.05*SR); b[i-k:i]*=np.linspace(1,0,k)[:,None]; b[i:]=0
# ---- the last chord, and the sting
a=SB('S10'); CM=(36,(60,63,67,72)); put(drums,CRASH,a,.55); put(drums,KICK,a,1.1); [put(brass,tpt(m,1.45)*(.75+.25*np.sin(2*np.pi*10*X(1.45))),a,.27,p) for m,p in((60,-.5),(63,.5),(67,-.2),(72,.3))]; put(low_,tuba(36,1.4),a,.8); put(low_,tuba(24+12,1.4),a,.3); [put(mu,strs(m,1.5,9.5),a,.5,p) for m,p in((48,-.3),(51,.3),(55,0),(60,.2),(67,-.2))]; [put(drums,SNARE,a+.06*i,.12*(1-i/26)) for i in range(24)]
a=SB('S12'); q=at(.5)
for i,(t,m,c) in enumerate(((0,67,G),(q,69,F),(q*1.5,71,G),(q*2.,72,C))):
    d=.15 if i<3 else .5; [put(brass,tpt(m+o,d),a+t,g,p) for o,g,p in((0,.34,-.2),(-12+(0 if i<3 else 7),.2,.3))]; put(low_,tuba((c[0]+12) if c[0]<36 else c[0],d),a+t,.62); [put(keys,pluck(m_),a+t,.2,-.4) for m_ in c[1]]; put(drums,SNARE if i<3 else KICK,a+t,.3 if i<3 else .9)
put(drums,CRASH,a+q*2,.34)
bandm=drums*.62+low_*.62+room(keys,.4,.14)*1.0+room(brass,.5,.16)*.95
# ---- Bernard. Under the verse about arms and legs the band steps back, or nobody hears the consonants
bandm*=(1-.45*np.interp(np.arange(N)/SR,(Q(11.9),Q(12.1),Q(15.9),Q(16.1)),(0,1,1,0)))[:,None]
from scipy.signal import resample_poly
for nme,t,g in(('b_song',0.,1.95),('b_no',SB('S10'),2.9)):
    y=resample_poly(np.load(H+f'/../out/{nme}.npy').astype(float),147,80)
    if nme=='b_song': y=y*np.interp(np.arange(len(y))/SR,(Q(11.8),Q(12),Q(15.9),Q(16.1)),(1,1.3,1.3,1))
    put(vox,squash(presence(y)),t,g)
# ---- spoken, and what happens
voices(gain=dict(b_song=0,b_no=0,k_business=1.06,s_nospag=1.05,s_crime=1.05,s_nowspag=1.08))
def clunk(t,g=.6): thump(t,g*.5); tick(t,g,420); tick(t+.012,g*.6,1150)
def klonk(t,g=1.):
    """ham, on wood"""
    x=X(.35); put(fx,fade(np.tanh(2*(np.sin(2*np.pi*np.cumsum(170*np.exp(-x*9)+105)/SR)*np.exp(-x*15)+.5*np.sin(2*np.pi*540*x)*np.exp(-x*32)+.35*np.sin(2*np.pi*910*x)*np.exp(-x*45)+.3*nz(noise(.35,300,3000))*np.exp(-x*70))),.0008,.05),t,g); [tick(t+.05+.03*i,.08,2600+300*i,.4) for i in range(3)]
def splat(t,g=.6,pan=0.): wet(t,.28,g,46,pan); thump(t+.02,.35*g)
def ting(t,g=.34): ding(t,g,3136); ding(t+.01,g*.5,4699); ding(t+.06,g*.25,6272)
clunk(.01,.5); swoosh(SB('S01',at(1.85)),.22,.28,.3); cloth(SB('S02'),.15,.15); wet(SB('S02',.42),.30,.34,26); klonk(SB('S03',.14),1.15)
pop(SB('S03',.0),.25,.3); ting(SB('S04',at(3.15))); [klonk(SB('S04',at(b)),.16) for b in(1,2)]
swoosh(SB('S05',at(1)-.2),.26,.26,-.3); pop(SB('S05',at(2.25)),.62,.3,300); swoosh(SB('S05',at(2.3)),.5,.42,.2); swoosh(SB('S05',at(3)-.2),.24,.22,-.3)
[thump(SB('S06',at(b)),.16) for b in(1,2,3,3.97)]; swoosh(SB('S06',.3),.5,.10); swoosh(SB('S07',.02),.34,.34); klonk(SB('S07',.36),.35)
a=SB('S07'); swoosh(a+at(1.35),.24,.16,-.3); clunk(a+at(1.75),.45); creak(a+at(2.6),.35,.10,-.2); air(a+at(1.7),SB('S10')-a-at(1.7),120,600,.010)
a=SB('S08'); cloth(a+1.38,.16,.20); click(a+2.24,.8); a=SB('S09'); bang(a+.30,1.25); splat(a+.38,1.15); wet(a+.5,.75,.75,34); splat(a+.86,.55,-.3); x=X(.34); put(fx,fade(np.sin(2*np.pi*np.cumsum(np.linspace(330,120,len(x)))/SR)*np.exp(-x*4)*.6,.01,.08),a+.72,.30); [wet(a+t,.08,.35,40) for t in(1.15,1.3)]
a=SB('S11'); wet(a+.05,.9,.26,18); [tick(a+t,.10,3300,.3) for t in(.06,.38,.72)]; wet(a+1.38,.14,.25,40); a=SB('S12'); [thump(a+t,.30) for t in(.46,.92)]; ting(a+1.36,.42)
master(sys.argv[1],bandm,vox)
