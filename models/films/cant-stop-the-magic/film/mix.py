"""mix.py OUT.wav : the soundtrack of Can't Stop the Magic. Everything that is not a voice is played here, in code.
He brings his own music: a skate punk band that is loud whenever we are with him, and far away and dull whenever we are with the people who have to watch. It stops dead when he looks down (S19). Nothing plays until he comes out of the cloud."""
from master import *; from shots import SHOTS as _S
S1=lambda n,t=0.:START['S%02d'%n]+t; E1=lambda n:S1(n+1) if n<24 else TOTAL
dr_,gt_,bs_,ld_,sl_=bus(),bus(),bus(),bus(),bus(); BPM=184.; B=60/BPM
# ---- the band
def drum(f0,f1,k,d,nzq=0.,lo=800,hi=9000): x=X(d); return fade((np.sin(2*np.pi*np.cumsum(f0*np.exp(-x*k)+f1)/SR)+nzq*nz(noise(d,lo,hi))*np.exp(-x*k*.8))*np.exp(-x*6/d*.8),.001,.02)
KICK=np.tanh(drum(150,50,34,.26)*1.8+.35*nz(noise(.26,1800,7000))*np.exp(-X(.26)*220)); SNARE=np.tanh(1.5*nz(nz(noise(.24,700,9500))*np.exp(-X(.24)*17)+.7*np.sin(2*np.pi*205*X(.24))*np.exp(-X(.24)*20))); HAT=nz(noise(.07,6000,15000))*np.exp(-X(.07)*48); CRASH=nz(noise(1.9,3000,14000)*np.exp(-X(1.9)*2.2)); STICK=fade(nz(noise(.05,1500,6000))*np.exp(-X(.05)*120)+np.sin(2*np.pi*1650*X(.05))*np.exp(-X(.05)*80),.0005,.01)
TOM=lambda f:drum(f*.8,f*.62,15,.26,.12)
_g={}
def chord5(m,d,mute=False):
    """a power chord through a small amplifier that is turned all the way up"""
    k=(m,round(d,3),mute)
    if k not in _g:
        x=X(d); s=0
        for i,(q,w) in enumerate(((0,1.),(7,.85),(12,.7),(.07,.6),(12.06,.4))): p=hz(m+q)*x+i*.37; s=s+w*(2*(p%1)-1)
        e=np.exp(-x*(22 if mute else 1.3)); y=np.tanh(filt(s,90,5200)*e*2.6); y=filt(y,95,3900); y+=.5*band(y,2300,700); _g[k]=fade(nz(y)*(1 if not mute else .8),.002,.02 if mute else .04)
    return _g[k]
def bassg(m,d): x=X(d); p=hz(m)*x; return fade(nz(filt(np.tanh(1.6*(2*(p%1)-1)+np.sin(2*np.pi*p)),35,1500)+.15*noise(d,1500,4000)*np.exp(-x*60))*np.exp(-x*2.5),.002,.02)
def surf(m,d,pick=True):
    """the lead: picked very fast, with a spring in it"""
    x=X(d); f=hz(m)*(1+.006*np.sin(2*np.pi*6*x)); p=np.cumsum(f)/SR; a=sum(np.sin(2*np.pi*p*k)/k**1.1*(1 if k%2 else .6) for k in range(1,9)); r=4/B
    if pick and d>B*.8: u=(x*r)%1/r; a=a*np.exp(-u*9)*np.clip(u/.002,0,1)
    return fade(nz(np.tanh(filt(a,250,5200)*1.3))*np.exp(-x*(.5 if pick and d>B*.8 else 3.)),.002,.03)
# em: E G D A / E G C B, and a tune over it
A_=[40,43,38,45]; B_=[40,43,36,47]
T1=[(0,76,.5),(.5,79,.5),(1,83,1.5),(2.5,81,.5),(3,79,1),(4,83,.5),(4.5,86,.5),(5,83,1.5),(6.5,81,.5),(7,79,1),(8,78,.5),(8.5,81,.5),(9,78,1.5),(10.5,76,.5),(11,74,1),(12,76,1.),(13,73,1),(14,76,.5),(14.5,81,1.5)]
T2=[(0,76,.5),(.5,79,.5),(1,83,1.5),(2.5,81,.5),(3,79,1),(4,83,.5),(4.5,86,.5),(5,83,1),(6,88,2),(8,84,1),(9,83,.5),(9.5,81,.5),(10,79,1),(11,76,1),(12,75,1),(13,78,1),(14,83,2)]
def band_(t0,nb,prog,tune=None,parts='dgbl',k=1.,b0=0):
    """nb beats from second t0"""
    for q in range(nb):
        t=t0+q*B; b=b0+q; m=prog[(b//4)%4]; i=b%4
        if 'd' in parts:
            put(dr_,KICK,t,.95*k) if i in(0,2) else put(dr_,SNARE,t,.75*k); i==2 and put(dr_,KICK,t+B/2,.8*k); [put(dr_,HAT,t+j*B/2,(.30,.20)[j]*k,.3) for j in(0,1)]; b%16==0 and put(dr_,CRASH,t,.34*k,-.25)
            if b%16==15: [put(dr_,TOM(f),t+j*B/4,.6*k,-.4+.25*j) for j,f in enumerate((240,200,160,125))]
        if 'g' in parts:
            if i==0: put(gt_,chord5(m,B*1.45),t,.42*k,-.45); put(gt_,chord5(m+.06,B*1.45),t+.011,.40*k,.45)
            elif i==2: put(gt_,chord5(m,B*.95),t-B/2,.42*k,-.45); put(gt_,chord5(m+.06,B*.95),t-B/2+.009,.40*k,.45); [put(gt_,chord5(m,B*.45,True),t+B/2+j*B/2,.36*k,-.45+.9*(j%2)) for j in range(3)]
        if 'b' in parts: [put(bs_,bassg(m-12 if m>43 else m,B*.48),t+j*B/2,.55*k) for j in(0,1)]
    if tune and 'l' in parts:
        for o,m,d in tune:
            if b0<=o<b0+nb: put(ld_,surf(m,d*B),t0+(o-b0)*B,.40*k,.12)
def stop(b,t,w=.006):
    i,j=int(t*SR),int(w*SR); b[i-j:i]*=np.linspace(1,0,j)[:,None]; b[i:]=0
# he lands on the sign, a chord rings, four clicks, and off
a=S1(1,.86); put(gt_,chord5(40,1.1),a,.5,-.4); put(gt_,chord5(40.06,1.1),a+.01,.48,.4); put(dr_,CRASH,a,.32); put(dr_,KICK,a,.9)
t0=S1(2); [put(dr_,STICK,t0-(4-i)*B,.5,.1) for i in range(4)]
n=0; t=t0; end=S1(17)
sec=[(A_,T1),(B_,T2),(A_,T1),(B_,T2)]; i=0
while t<end-.01:
    p,u=sec[i%4]; nb=min(16,int(round((end-t)/B))); band_(t,nb,p,u); t+=16*B; i+=1
# "simple do": the band tries to follow him, and only the hi-hat can
i,j=int(S1(10)*SR),int(E1(10)*SR)
for b in(gt_,ld_): b[i:j]*=.0
bs_[i:j]*=.5; q=dr_[i:j].copy(); dr_[i:j]=each(q,lambda x:filt(x,2500,20000))*.9
# reverse Tuesday: everything slows down and it is suddenly very beautiful
a=S1(17); [stop(b,a) for b in(dr_,gt_,bs_,ld_)]; put(dr_,CRASH,a,.4); put(dr_,KICK,a,1.)
SB=.62
def choir(m,d): x=X(d); p=2*np.pi*np.cumsum(hz(m)*(1+.005*np.sin(2*np.pi*4.8*x+m)))/SR; y=sum(np.sin(p*k)/k**.8 for k in range(1,14)); y=band(y,750,260)+.7*band(y,1150,260)+.35*band(y,2800,500)+.3*filt(y,80,500); return fade(nz(y),.16,.25)
for i,(ns,r) in enumerate((((64,67,71,76),40),((64,67,72,76),36),((62,67,71,79),43),((62,66,69,74),38),((64,67,71,76),40),((64,69,72,76),45),((63,66,71,75),47),((63,66,71,78),47))):
    t=a+i*SB; 
    if t>S1(19,.5): break
    [put(sl_,choir(m,SB+.28),t,.085,-.5+.3*j) for j,m in enumerate(ns)]; put(sl_,strs(r,SB+.2),t,.8); put(sl_,strs(r+12,SB+.2),t,.5); put(sl_,KICK,t,.35); put(sl_,nz(noise(.25,4000,12000))*np.exp(-X(.25)*14),t+SB/2,.05,.3)
for o,m,d in((0,83,1.5),(1.5,81,.5),(2,79,1),(3,78,.6),(3.5,81,.5),(4,83,1),(5,84,1),(6,83,1.),(7,87,1)): t=a+o*SB; t<S1(19,.4) and put(sl_,surf(m,d*SB+.15,False)*1.,t,.17,.15) ; t<S1(19,.4) and put(sl_,vibe(m,1.4),t,.20,-.2)
# he looks down: the tape runs out
i,j=int(S1(19,.30)*SR),int(S1(19,.72)*SR); n=j-i; r=np.cumsum(np.linspace(1,.12,n)); w=np.stack([np.interp(i+r,np.arange(N),sl_[:,k]) for k in(0,1)],1); sl_[i:j]=w*np.linspace(1,.7,n)[:,None]; stop(sl_,S1(19,.72),.02)
# and back
t=S1(22,.05); n=int((S1(23)-t)/B)+1; [put(dr_,SNARE,t-.0+.0*i,.0) for i in range(1)]
band_(t,48,B_,T2+[(o+16,m,d) for o,m,d in T1]+[(o+32,m,d) for o,m,d in T2]); e=S1(24,2.05); q=t+round((e-t)/B)*B; [stop(b,q) for b in(dr_,gt_,bs_,ld_)]
put(gt_,chord5(40,.95),q,.5,-.4); put(gt_,chord5(40.06,.95),q+.01,.48,.4); put(dr_,CRASH,q,.4); put(dr_,KICK,q,1.); put(ld_,surf(88,.8,False),q,.35)
voices(gain=dict(t_oh=.62,t_far=.92,t_cow=1.1,t_sow=1.1,t_simple=1.0,f_use=1.,f_here=1.),pan=dict(m_park=.12,d_rats=-.05,t_far=.35))
tk=np.convolve(np.clip(env(vo,2500)/.03,0,1),np.ones(3500)/3500,'same')[:,None]
# ---- how loud it is: his music when we are with him, somebody else's problem when we are not
HIM=(1,2,4,5,7,8,9,10,14,16,22,24); FAR={3:.34,6:.30,11:.30,12:.26,13:.20,15:.16,23:.24}
mus=dr_*.62+bs_*.50+gt_*.62*(1-.12*tk); spr=room(ld_,.9,.5)*.85*(1-.6*tk); mus=mus+spr; thin=each(mus,lambda x:filt(x,160,900)); w_=np.zeros(N); f_=np.zeros(N)
for k in range(1,25):
    i,j=int(S1(k)*SR),int(E1(k)*SR) if k<24 else N
    if k in FAR: f_[i:j]=FAR[k]
    elif k in HIM: w_[i:j]=1.
sm=lambda a:np.convolve(a,np.ones(700)/700,'same'); w_,f_=sm(w_),sm(f_); i=int(S1(5)*SR); j=int(E1(5)*SR); w_[i:j]*=.55
music=mus*w_[:,None]+thin*2.2*f_[:,None]+room(sl_,1.2,.45)*.72*(1-.35*tk)
# ---- noises
def roll(t,d,v,g=.3,pan=0.,cr=1.):
    """a taco on a ramp: v(t) how fast"""
    x=X(d); s=np.array([abs(v(u)) for u in np.linspace(0,d,200)]); s=np.interp(x,np.linspace(0,d,200),s/(s.max()+1e-6)); k=np.where(rng.random(len(x))<.0022*(.2+s),rng.uniform(.3,1,len(x)),0); k=np.convolve(k,np.exp(-np.arange(260)/50.),'same'); y=filt(rng.normal(size=len(x))*k,900,7500); y=nz(y)*.8*cr+.30*nz(noise(d,90,700))*(.3+.7*s); put(fx,fade(y*(.25+.75*s),.03,.05),t,g,pan)
def crunch(t,g=.5,pan=0.,n=9,d=.17):
    for q in np.sort(rng.uniform(0,d,n)): x=X(.035); put(fx,fade(nz(noise(.035,1100,7500))*np.exp(-x*110),.0005,.01),t+q,g*rng.uniform(.4,1.),pan)
def squeak(t,g=.1,pan=0.,f=3300): d=rng.uniform(.05,.11); x=X(d); put(fx,fade(np.sin(2*np.pi*np.cumsum(f*(1+.28*np.sin(np.pi*x/d)+.03*np.sin(2*np.pi*60*x)))/SR),.008,.02),t,g,pan)
def patter(t,d,g=.2,rate=60,up=None,pan=.6):
    for k in range(int(d*rate)):
        u=rng.random(); 
        if up and rng.random()>u**up: continue
        x=X(.02); put(fx,fade(nz(noise(.02,700,4200))*np.exp(-x*240),.0004,.004),t+u*d,g*rng.uniform(.2,1),rng.uniform(-pan,pan))
def grind(t,d,g=.3,pan=0.): x=X(d); y=sum(band(noise(d,300,9000),f*(1),90)*k for f,k in((1240,1.),(1890,.8),(2730,.8),(4100,.6))); put(fx,fade(nz(nz(y)*(.7+.3*np.sin(2*np.pi*31*x))+.35*nz(noise(d,2500,9000))*(rng.random(len(x))<.3)),.01,.05),t,g,pan)
def grate(t,d,g=.3,hz_=11): [put(fx,fade(nz(noise(.07,1800,6500))*np.sin(np.pi*X(.07)/.07)*(.5+.5*np.sign(np.sin(2*np.pi*170*X(.07)))),.005,.01),t+i/hz_,g*rng.uniform(.7,1),.1) for i in range(int(d*hz_))]
def soft(t,g=.1,pan=0.): x=X(.06); put(fx,fade(nz(noise(.06,250,2200))*np.exp(-x*60),.002,.02),t,g,pan)
def whistle(t,d,g=.1,f0=1900,f1=520): x=X(d); put(fx,fade(np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**(x/d)*(1+.004*np.sin(2*np.pi*6*x)))/SR),.05,.03),t,g)
birds(0.,S1(2)+.5,.05); air(0,TOTAL,150,700,.010)
a=S1(1); crunch(a+.84,1.3,0,16,.20); thump(a+.85,.8); grind(a+.88,.74,.26); [tick(a+.90+.045*i,.10*np.exp(-i*.2),900+60*(i%2),.1) for i in range(14)]; patter(a+1.0,1.3,.20,45); swoosh(a+1.60,.35,.22,.3)
roll(S1(2),3.,lambda t:np.sin(1.22*t),.42); swoosh(S1(2,.1),.5,.18,-.3); thump(S1(2,.02),.3)
roll(S1(3),3.5,lambda t:np.sin(1.1*t),.10,-.2); [swoosh(S1(3,x),.35,.05,p) for x,p in((.3,-.4),(1.6,.4),(2.8,-.4))]
a=S1(4); swoosh(a,.5,.34); air(a,3.5,300,2200,.05); patter(a+.3,3.,.10,18)
a=S1(5); grind(a,1.8,.34); grate(a+.05,1.7,.42); roll(a,1.8,lambda t:1.,.18)
a=S1(6); [soft(a+rng.uniform(0,3.),rng.uniform(.05,.14),rng.uniform(-.7,.7)) for _ in range(70)]
a=S1(7); swoosh(a,.45,.4,-.5); [swoosh(a+x,.42,.34,p) for x,p in((.35,-.4),(1.40,-.1),(2.42,.2))]; patter(a+.5,2.6,.16,30); crunch(a+3.10,.5,.3,8,.08); thump(a+3.10,.5)
for k in(8,9): swoosh(S1(k),.35,.30,(-.3,.3)[k-8])
a=S1(10); roll(a,2.4,lambda t:1.,.34)
roll(S1(11),2.2,lambda t:1.,.10,.1)
a=S1(13); cloth(a+.33,.25,.20); soft(a+.60,.25); birds(a,3.,.025,7)
a=S1(14); swoosh(a,.5,.3,.3); air(a,2.8,300,2200,.05)
a=S1(15); put(fx,fade(nz(noise(2.4,50,240)),.3,.1),a,.10); squeak(a+.18,.10,-.1); squeak(a+.55,.12,0.); [pop(a+.72+.03*i,.07,rng.uniform(-.4,.4),900+40*(i%9)) for i in range(16)]; patter(a+.9,1.5,.55,420,1.3); [squeak(a+1.1+1.2*rng.random()**.6,rng.uniform(.03,.09),rng.uniform(-.6,.6),rng.uniform(2600,4300)) for _ in range(22)]
a=S1(16); roll(a,3.2,lambda t:np.cos(1.3*(t-.45)),.34); patter(a,3.2,.50,300); rumble(a,3.2,.16,.2,.2); [squeak(a+rng.uniform(0,3.1),rng.uniform(.03,.08),rng.uniform(-.7,.7),rng.uniform(2500,4400)) for _ in range(34)]
a=S1(17); air(a,2.6,250,1600,.07); [squeak(a+rng.uniform(.1,2.5),rng.uniform(.02,.05),rng.uniform(-.2,.5),rng.uniform(2300,3600)) for _ in range(9)]
a=S1(18); [crunch(a+x,g,p,18,.16) for x,g,p in((.24,.8,-.3),(.50,1.,-.2),(.70,1.7,-.2),(1.02,.8,.3),(1.30,1.,.3),(1.55,1.7,.25),(1.86,.5,0),(2.02,.4,0))]; [thump(a+x,.35) for x in(.70,1.55)]; patter(a+.72,1.4,.22,50)
a=S1(19); air(a+.6,1.6,200,1200,.04)
a=S1(20); whistle(a+.9,1.13,.12,1500,520); air(a,2.,300,1800,.07); cloth(a+.02,.14,.06)
a=S1(21,.01); stop(fx,a-.005); thump(a,1.5); boomth(a,1.); crunch(a,1.,0,22,.25); wet(a+.02,.35,.55,30); x=X(.5); put(fx,fade(nz(noise(.5,300,5000))*np.exp(-x*9),.001,.1),a,.5); tick(a+.10,.35,2600,.2); ding(a+.10,.10,2900,.2)
[soft(a+.45+.9*rng.random(),.07,rng.uniform(-.5,.3)) for _ in range(9)]; [crunch(a+x,.12,-.7,4,.05) for x in(.75,1.0,1.25,1.5)]
a=S1(22); swoosh(a,.5,.4,-.4); roll(a,2.8,lambda t:1.,.14,0,.2); [crunch(a+.3+.31*i,.07,-.8,4,.05) for i in range(8)]; patter(a+.1,1.6,.14,26)
a=S1(23); x=X(4.4); put(fx,fade(nz(noise(4.4,120,1100))*(.7+.3*np.sin(2*np.pi*2.1*x)),.05,.1),a,.10); cloth(a+.02,.15,.10,.2)
a=S1(24); roll(a,2.2,lambda t:np.cos(.95*t+.42),.12,.3,.3); swoosh(a+.5,.6,.10,.5); stop(fx,S1(24,2.25),.15); [crunch(S1(24,2.42+.16*i),.22,-.6,5,.05) for i in range(3)]
if __name__=='__main__': master(sys.argv[1],music,bus(),kb=.45)
