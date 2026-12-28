import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;rng=np.random.default_rng(3);W='~/w/';ED={n:(a/24,k/24) for n,a,k in json.load(open(W+'edit.json'))};LN=json.load(open(W+'tts/lines.json'))
TOT=max(a+k for a,k in ED.values());N=int(TOT*SR);B={k:np.zeros((N+SR*4,2)) for k in('vox','fx','mus','amb')}
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def put(b,t,x,g=1,pan=0):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,len(B[b])-i)];B[b][i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.2;B[b][i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.2
def wav(p):a,sr=sf.read(p);n=int(len(a)*SR/sr);return np.interp(np.linspace(0,len(a)-1,n),np.arange(len(a)),a)
noise=lambda s:rng.standard_normal(int(s*SR));ex=lambda s:np.arange(int(s*SR))/SR
def T(n,o=0):return ED[n][0]+o
def end(n):return sum(ED[n])
def room(x,w,d):
    r=noise(d*3)*np.exp(-ex(d*3)[:int(d*3*SR)]/d);r=bp(r,250,3800);r/=np.sqrt((r**2).sum());return np.r_[x,np.zeros(len(r))]+w*fftconvolve(np.r_[x,np.zeros(len(r))],r)[:len(x)+len(r)]
def bubble(t0,g=.2,f=None,pan=0,d=.09):f=f or rng.uniform(220,620);t=ex(d);put('fx',t0,np.sin(2*np.pi*(f*t+f*3.2*t*t))*np.hanning(len(t))**.6*np.exp(-t/.045),g,pan)
def tick(t0,g=.2,f=2600,pan=0):e=ex(.05);put('fx',t0,(np.sin(2*np.pi*f*e)*.6+np.sin(2*np.pi*f*1.52*e)*.4)*np.exp(-e/.007)+bp(noise(.05),2000,8000)*np.exp(-e/.002)*.3,g,pan)
def foot(t0,g=.2,pan=0):e=ex(.08);put('fx',t0,bp(noise(.08),700,3800)*np.exp(-e/.006)+.5*np.sin(2*np.pi*rng.uniform(300,420)*e)*np.exp(-e/.014),g,pan)
def thud(t0,g,f=70,d=.12):e=ex(.6);put('fx',t0,np.sin(2*np.pi*(f*e+f*.05*(1-np.exp(-e/.02))))*np.exp(-e/d)+.25*lp(noise(.6),500)*np.exp(-e/.05),g)
def swish(t0,d,lo,hi,g,pan=0):n=noise(d);put('fx',t0,bp(n,lo,hi)*np.hanning(len(n)),g,pan)
def snap(t0,g=.4,pan=0):e=ex(.10);put('fx',t0,bp(noise(.10),1400,7000)*np.exp(-e/.004)+.6*np.sin(2*np.pi*760*e)*np.exp(-e/.012),g,pan)
def squish(t0,g=.2,pan=0):e=ex(.10);f=rng.uniform(180,420);put('fx',t0,bp(noise(.10),350,2600)*np.exp(-e/.022)*np.minimum(1,e/.004)*.7+np.sin(2*np.pi*(f*e+f*2*e*e))*np.exp(-e/.03)*.5,g,pan)
def creak(t0,d,g):
    e=ex(d);f=230+70*np.sin(np.pi*e/d)+16*np.sin(2*np.pi*5*e);p=2*np.pi*np.cumsum(f)/SR;x=np.sign(np.sin(p))*(.5+.5*np.sin(p*.083))**4;put('fx',t0,room(bp(x,350,2600)*np.minimum(1,np.minimum(e/.08,(d-e)/.1)),.4,.2),g)
def chew(t0,d,g=.16):
    for k in range(int(d/.24)):squish(t0+k*.24+rng.uniform(0,.03),g)
def pluck(m,d=1.2,b=.5):
    f=440*2**((m-69)/12);p=int(SR/f);L=int(d*SR);x=lp(rng.uniform(-1,1,p),2000+b*3000);o=np.zeros(L);o[:p]=x-x.mean();k=p
    while k<L:
        e=min(k+p,L);q=o[k-p:e-p];r=np.r_[o[k-p-1] if k>p else 0,q[:-1]];o[k:e]=.4985*(q+r);k=e
    return o*np.minimum(1,(L-np.arange(L))/(.05*SR))
def tuba(m,d):
    f=440*2**((m-69)/12);e=ex(d);s=sum(np.sin(2*np.pi*f*k*e)*a for k,a in((1,1),(2,.55),(3,.32),(4,.16),(5,.08)));return s*np.minimum(1,e/.025)*np.exp(-e/(d*.55))*np.minimum(1,(d-e)/.04)*.4
def pad(t0,d,ms,g):
    e=ex(d);x=sum(np.sin(2*np.pi*440*2**((m-69+dt)/12)*e*k+k)*a for m in ms for dt in(-.08,.07) for k,a in((1,1),(2,.4),(3,.18)));put('mus',t0,lp(x,1500)*np.minimum(1,np.minimum(e/min(.9,d/3),(d-e)/min(.9,d/3))),g/len(ms))

def comp(x,th=.10,ratio=3.5):
    e=np.sqrt(np.maximum(lp(x*x,18,1),1e-9));g=np.minimum(1,(e/th)**(1/ratio-1));return x*g
def voice(x):
    """phone-friendly: rumble out, presence up, evened out, every line at the same level"""
    x=sosfilt(butter(2,110,'high',fs=SR,output='sos'),x);x=x+.55*bp(x,1800,4800,1)-.25*bp(x,220,420,1);x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.16;x=comp(x);return x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.17
def ding(t0,g,f=2093,d_=.6):
    for r_,a,d in((1,1,d_),(2.76,.5,d_*.6),(5.4,.25,d_*.3)):e=ex(1.6);put('fx',t0,np.sin(2*np.pi*f*r_*e)*np.exp(-e/d)*a,g,.05)

OFF=dict(a1=('walk',.55),k1=('mypie',.35),a2=('deny',.35),a2b=('deny',4.3),a3=('notball',.4),s1=('notball',1.65),k2=('apple',.95),a4=('new',.55),h1=('bald',.55),c1=('chick',.3),m1=('mom',.95),a5=('full',.4),a6=('baby',.65),a7=('scream',.12),s2=('scream',1.15),s3=('momscr',.08),b1=('again',2.0),a8=('cured',.45),q1=('king',.65),a9=('ohno',.95),a10=('end',1.15))
PAN=dict(k1=-.1,k2=0,h1=.05,c1=-.5,m1=-.15,s3=0,b1=0,q1=0)
for k,(sh,o) in OFF.items():
    x=voice(wav(W+f'tts/{k}.wav'));hall=sh in('cured','king','ohno','end');x=room(x,.16 if hall else .06,.30 if hall else .14);put('vox',T(sh,o),x,.82 if k in('s1','s2','s3') else 1.,PAN.get(k,0))
hold={'walk':0}
def bells(t0,g=.05,n=5,sp=.05,pan=0):
    for _ in range(n):
        e=ex(.22);f=rng.uniform(3300,5600);put('fx',t0+abs(rng.normal(0,sp)),(np.sin(2*np.pi*f*e)+.5*np.sin(2*np.pi*f*1.51*e))*np.exp(-e/rng.uniform(.02,.06)),g*rng.uniform(.4,1),pan+rng.uniform(-.2,.2))
def pat(t0,g=.16,pan=0):e=ex(.09);put('fx',t0,lp(noise(.09),1700)*np.exp(-e/.010)*1.5+.6*np.sin(2*np.pi*rng.uniform(190,250)*e)*np.exp(-e/.018),g,pan)
def slap(t0,g=.3,pan=0):
    e=ex(.16);put('fx',t0,bp(noise(.16),700,5200)*np.exp(-e/.012)+.8*bp(noise(.16),250,1200)*np.exp(-e/.03)+.6*np.sin(2*np.pi*(170*e-150*e*e))*np.exp(-e/.03),g,pan)
def catches(sh,t0,t1,tau,dw,ph=0,g=.13,fish=False):
    n=int(np.floor(ph/tau))-1
    while True:
        tc=n*tau-dw-ph;n+=1
        if tc>t1:break
        if tc<t0:continue
        (slap if fish else pat)(T(sh,tc),g*rng.uniform(.8,1.1),.18*(-1)**n)
        if n%2:bells(T(sh,tc),.016,3,.03)
def steps(sh,v,d0=0,g=.14):
    d=.62*np.ceil(d0/.62+.01);du=ED[sh][1]
    while (d-d0)/v<du:t0=T(sh,(d-d0)/v);foot(t0,g);bells(t0+.02,.03,4,.05);d+=.62
def yell(t0,d,f0,g,pan=0,wob=11):
    e=ex(d);u=e/d;f=f0*(1+.28*np.minimum(1,e/.12)-.12*u)*(1+.045*np.sin(2*np.pi*wob*e));p=2*np.pi*np.cumsum(f)/SR;s_=(p/np.pi%2-1)+.25*noise(d)[:len(e)];y=bp(s_,700,1300)+.9*bp(s_,1700,3000)+.4*bp(s_,3200,4500);y*=np.minimum(1,np.minimum(e/.03,(d-e)/.08));put('fx',t0,room(y/np.abs(y).max(),.15,.2),g,pan)
def giggle(t0,n=5,f0=430,g=.16,pan=0,sp=.135):
    for k in range(n):
        d=.10;e=ex(d);f=f0*(1.12-.035*k)*(1.15-.9*e/d*.25);p=2*np.pi*np.cumsum(f*np.ones(len(e)))/SR;s_=(p/np.pi%2-1)+.35*noise(d)[:len(e)];y=bp(s_,850,1500)+.6*bp(s_,2400,3800);y*=np.sin(np.pi*np.minimum(1,e/d))**.7;put('fx',t0+k*sp+rng.uniform(0,.012),room(y/np.abs(y).max(),.1,.12),g*(1-.06*k),pan)
def cluck(t0,g=.15,big=False,pan=0):
    d=.42 if big else .11;e=ex(d);f=(620+520*np.minimum(1,e/.16)-250*np.maximum(0,e-.2)) if big else 640-900*e;p=2*np.pi*np.cumsum(f)/SR;s_=(p/np.pi%2-1)+.2*noise(d)[:len(e)];y=bp(s_,800,2600);y*=np.minimum(1,np.minimum(e/.008,(d-e)/.05))*(np.exp(-e/.05) if not big else 1);put('fx',t0,room(y/np.abs(y).max(),.08,.12),g,pan)
def slide(t0,d,f0,f1,g,vib=0):
    e=ex(d);f=f0*(f1/f0)**(e/d)*(1+vib*np.sin(2*np.pi*6*e));p=2*np.pi*np.cumsum(f)/SR;put('fx',t0,room((np.sin(p)+.18*np.sin(2*p)+.03*noise(d)[:len(e)])*np.minimum(1,np.minimum(e/.04,(d-e)/.04)),.2,.2),g)
def blast(t0,g=1.,nf=11,big=False,dur=2.4,hall=False):
    e=ex(1.2);put('fx',t0,np.sin(2*np.pi*(52*e+5*(1-np.exp(-e/.03))))*np.exp(-e/.20),1.15*g);put('fx',t0,np.sin(2*np.pi*(120*e+6*(1-np.exp(-e/.02))))*np.exp(-e/.09),.8*g)
    x=bp(noise(1.2),180,3200)*np.exp(-e/.10)+.55*bp(noise(1.2),600,6500)*np.exp(-e/.05)+.35*bp(noise(1.2),350,2200)*np.exp(-e/.32)*(.6+.4*np.sin(2*np.pi*17*e));put('fx',t0,room(x,.35 if hall else .16,.45 if hall else .22),.60*g)
    f_=ex(.55);y=np.sin(2*np.pi*np.cumsum(240-300*f_+60*np.sin(2*np.pi*14*f_))/SR)*np.exp(-f_/.14);put('fx',t0+.02,y,.45*g)       # the wet part
    for k in range(26):
        o=.12+1.1*rng.random()**1.4
        if o<dur:squish(t0+o,.22*g*(1-o*.45),rng.uniform(-.7,.7))
    for k in range(nf):
        o=rng.uniform(.75,1.35)
        if o<dur:slap(t0+o,.34*g,rng.uniform(-.7,.7))
        for q in range(4):
            oo=o+.18+q*.16+rng.uniform(0,.06)
            if oo<dur:slap(t0+oo,.10*g*(1-.2*q),rng.uniform(-.6,.6))
# ---- picture sound
steps('walk',.75);catches('walk',0,5.5,.34,.42);steps('grab',.75);catches('grab',0,3.2,.34,.42);pat(T('grab',1.80),.24,.2);bells(T('grab',1.80),.03);
for o,g in((2.02,.16),(2.45,.10),(2.86,.06)):pat(T('grab',o),g,.2)
steps('deny',.6);catches('deny',0,5.4,.36,.44);tick(T('deny',3.5),.05,1400);tick(T('deny',4.45),.07,900)
swish(T('notball',.08),.25,500,3000,.12);bells(T('notball',.4),.05,8,.08);bells(T('notball',1.65),.08,18,.35);yell(T('notball',1.65),.85,520,.20)
yell(T('boom1',0),.80,560,.13,.35);slide(T('boom1',.1),.82,1500,420,.10);bells(T('boom1',.1),.05,16,.4,.4);blast(T('boom1',.92),1.,13,dur=2.15)
for o in(.35,1.0,1.75,2.3):squish(T('apple',o),.10)
slap(T('apple',.12),.22);slap(T('apple',.30),.12);slap(T('apple',.78),.10);squish(T('apple',2.45),.2)
steps('new',.75);catches('new',0,3.2,.34,.42)
for o in(.3,1.13,1.95,2.78):squish(T('new',o),.08)
steps('hat',.75);catches('hat',0,2.0,.34,.42);swish(T('hat',.98),.25,600,3500,.16,.1);pat(T('hat',1.45),.12);e=ex(1.2);put('fx',T('bald',.10),(np.sin(2*np.pi*1980*e)+.4*np.sin(2*np.pi*4100*e))*np.exp(-e/.28)*np.minimum(1,e/.05),.05)
for sh,ti in(('boom2',.22),('boom3',.18)):yell(T(sh,0),.42,560,.22);bells(T(sh,0),.05,9,.1);blast(T(sh,ti),1.,7,dur=ED[sh][1]-ti-.1)
steps('chick',.6);catches('chick',0,2.4,.36,.44,.3)
for o in(.05,.95,1.12,1.3,1.62):cluck(T('chick',o),.13,False,.2)
cluck(T('chick',1.95),.20,True,.2);cluck(T('boom3',.0),.22,True)
steps('mom',.85*.65);catches('mom',0,3.4,.37,.46,.2,.10);giggle(T('mom',.25),4,g=.10,pan=.4);giggle(T('mom',2.95),3,g=.07,pan=.6);creak(T('mom',.1),.5,.025)
steps('full',.45);catches('full',0,3.6,.37,.46,.1);giggle(T('full',.02),3,g=.11,pan=.2);giggle(T('full',3.05),4,g=.13,pan=.2)
tick(T('baby',.35),.05,1200);giggle(T('baby',2.05),4,g=.16,pan=.2)
bells(T('scream',.1),.05,8,.08);yell(T('scream',1.15),.95,560,.22);bells(T('scream',1.15),.08,18,.4);yell(T('momscr',.05),.80,760,.12,0,7)
swish(T('up',0),.5,400,2600,.14);giggle(T('up',.30),5,460,.17);giggle(T('up',1.42),5,480,.15);slide(T('up',.05),1.25,520,1500,.07)
slide(T('boom4',.0),1.30,1650,330,.12);giggle(T('boom4',1.0),2,500,.10);blast(T('boom4',1.35),1.1,13,dur=2.1)
for o in(.25,.55):squish(T('again',o),.12)
for k in range(5):squish(T('again',.75+k*.055),.26)
ding(T('again',1.02),.10,1568) if 'ding' in globals() else None
slap(T('again',1.10),.20);slap(T('again',1.75),.09);giggle(T('again',2.80),5,450,.20)
catches('cured',0,4.6,.50,.52,0,.12);catches('king',0,2.6,.50,.52,.62,.17);catches('wide',0,2.5,.50,.52,.1,.20)
for o in(.4,1.9,3.4):swish(T('cured',o),.5,250,1400,.07)
for o in(.2,1.5):swish(T('king',o),.6,250,1500,.10);swish(T('wide',o),.6,250,1500,.09)
bells(T('ohno',.35),.04,6,.1)
swish(T('boom5',.1),.55,200,1300,.2);yell(T('boom5',0),.55,560,.16,.2);blast(T('boom5',.62),1.25,13,dur=1.6,hall=True);e=ex(1.6)
for k,o in enumerate((.95,1.18,1.33,1.43,1.5,1.55,1.59)):ding(T('boom5',o),.10*(1-.1*k),1250+30*k,.25)
catches('end',0,3.5,.30,.36,0,.17,True);squish(T('end',.3),.12);squish(T('end',2.4),.10);yell(T('end',3.6),.50,560,.24);bells(T('end',3.6),.07,12,.2)
blast(T('card',.0),1.1,3,dur=1.0);slide(T('card',.95),.95,900,300,.05,.02);slap(T('card',2.02),.2)
# ---- the air: a quiet town with birds, then a stone hall
nn=N+SR*4;h_=np.arange(nn)/SR;am=lp(rng.standard_normal(nn),380)*.006+bp(rng.standard_normal(nn),500,2400)*.0012;am[int(TOT*SR):]=0;am[int(T('card')*SR):]=0;B['amb'][:,0]+=am;B['amb'][:,1]+=np.roll(am,911)
for k in range(46):
    t0=rng.uniform(0,T('again',3.4));f=rng.uniform(2800,4600);p_=rng.uniform(-.8,.8)
    for q in range(rng.integers(2,5)):e=ex(.09);put('amb',t0+q*.13,np.sin(2*np.pi*(f*e+rng.uniform(-1,1)*5000*e*e))*np.hanning(len(e)),.012,p_)
# ---- music: lute, recorder and tabor in three, one beat for every catch
def lute(t0,m,g,d=.9,pan=-.15):put('mus',t0,pluck(m,d,.75),g,pan);put('mus',t0+.004,pluck(m+12,d*.7,.8),g*.25,pan)
def rec(t0,d,m,g,pan=.2):
    e=ex(d);f=440*2**((m-69)/12)*(1+.005*np.sin(2*np.pi*5.2*e)*np.minimum(1,e/.25));p=2*np.pi*np.cumsum(f)/SR;x=np.sin(p)+.10*np.sin(2*p)+.12*np.sin(3*p)+.03*bp(noise(d)[:len(e)],1500,6000);put('mus',t0,room(x*np.minimum(1,np.minimum(e/.025,(d-e)/.05)),.18,.2),g,pan)
def tabor(t0,g):e=ex(.25);put('mus',t0,np.sin(2*np.pi*(105*e+3*(1-np.exp(-e/.015))))*np.exp(-e/.07)+.35*bp(noise(.25),900,5000)*np.exp(-e/.018),g)
def horn(t0,d,m,g,pan=0):
    e=ex(d);f=440*2**((m-69)/12)*(1+.004*np.sin(2*np.pi*5.5*e)*np.minimum(1,e/.3));p=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(p*k)*a for k,a in((1,1),(2,.8),(3,.6),(4,.35),(5,.22),(6,.12)));put('mus',t0,room(bp(x,350,2600)*np.minimum(1,e/.03)*np.minimum(1,(d-e)/.07)*(.6+.4*np.exp(-e/.12)),.3,.35),g,pan)
CH=[(50,57,62,65),(48,55,60,64),(50,57,62,65),(45,57,61,64)]
MEL=[(74,1),(77,.5),(76,.5),(74,1),(72,1),(76,.5),(74,.5),(72,1),(74,1),(69,1),(74,1),(73,1.5),(74,.5),(76,1)]
def dance(a,b,bt,g=1.,mel=True,drum=True,start=0):
    k=start
    while a+(k-start)*bt<b-.04:
        t=a+(k-start)*bt;c=CH[(k//3)%4]
        if k%3==0:lute(t,c[0],.30*g);drum and tabor(t,.20*g)
        else:lute(t,c[2],.15*g);lute(t+.006,c[3],.13*g);drum and tabor(t,.07*g)
        k+=1
    if mel:
        q=0.;i=0;t=a-start*bt
        while t+q*bt<b-.05:
            m,l=MEL[i%len(MEL)];x=t+q*bt
            if x>=a-.01:rec(x,min(l*bt*.92,b-x),m,.085*g)
            q+=l;i+=1
bt=.34
dance(T('walk',.05),T('mypie',.0),bt,1.)
for o,m in((.15,50),(2.5,49)):lute(T('mypie',o),m,.26)
dance(T('deny',.05),T('deny',4.15),.36,.8,True,True)
lute(T('deny',4.95),44,.30,1.6)
for k in range(9):lute(T('notball',.0)+k*.045,56+k,.05+.006*k,.3)
lute(T('apple',1.9),45,.24,1.4);lute(T('apple',2.35),50,.2,1.2)
dance(T('new',.05),T('hat',1.95),bt,.9,True,True)
lute(T('bald',.15),57,.18,1.4);lute(T('bald',1.70),56,.18,.6)
dance(T('chick',.05),T('chick',1.85),.36,.85)
dance(T('mom',.05),T('mom',3.3),.37,.7,False,True);rec(T('mom',2.95),.30,74,.06)
dance(T('full',.05),T('full',3.55),.37,.85)
for o in(.1,.75,1.9):lute(T('baby',o),50 if o<1 else 49,.2,1.4)
pad(T('up',.0),2.5,(62,66,69,74),.17);
for k,m in enumerate((74,78,81,86,81,78)):lute(T('up',.15)+k*.3,m,.10,1.2,.2)
for k,m in enumerate((62,66,69,74)):lute(T('again',2.75)+k*.09,m,.16,1.)
for o,d,m in((.0,.16,65),(.18,.16,65),(.36,.55,69)):
    for q in(0,-5,-12):horn(T('cured',.0)+o,d,m+q,.028,.1)
for k in range(8):lute(T('cured',.95)+k*.5,(50,57,53,57)[k%4],.17,.8)
lute(T('king',.15),45,.24,1.4);lute(T('king',2.25),44,.22,.6)
dance(T('wide',.05),T('wide',2.45),.25,1.1);
for q in(50,57,62):horn(T('wide',.05),.45,q,.04)
lute(T('ohno',.45),56,.2,1.2);lute(T('ohno',1.0),44,.28,1.4)
dance(T('end',.35),T('end',2.9),.30,.5,False,True)
for o,m in((.55,62),(.72,66),(.89,69),(1.06,74)):lute(T('card',o),m,.24,1.2)
for q in(50,57,62,66):horn(T('card',1.24),.75,q,.05,(q-58)*.03)
tabor(T('card',1.24),.35)
# ---- mix: bed ducks well under every line
v=np.abs(B['vox']).max(1);hop=480;ev=np.array([v[i:i+hop].max() for i in range(0,len(v),hop)]);k=np.exp(-.5*(np.arange(-40,41)/13)**2);ev=np.interp(np.arange(len(v)),np.arange(len(ev))*hop,np.convolve(np.minimum(1,ev*8),k/k.sum(),'same'))[:,None];ev=np.clip(ev*1.25,0,1)
bed=(B['fx']*.62*(1-.86*ev)+B['mus']*.95*(1-.87*ev)+B['amb']*1.2*(1-.5*ev))[:N];vx=B['vox'][:N]
fade=np.minimum(1,(N-np.arange(N))/(.12*SR))[:,None];m=(vx+bed)*fade
# gentle bus compression, then a true limiter with look-ahead
e=np.sqrt(np.maximum(lp((m**2).mean(1),6,1),1e-9));g=np.minimum(1,(e/.12)**(1/2.0-1));m=m*g[:,None]
from scipy.ndimage import minimum_filter1d,uniform_filter1d,maximum_filter1d
def limit(x,c):p=maximum_filter1d(np.abs(x).max(1),5);q=np.minimum(1,c/np.maximum(p,1e-9));q=uniform_filter1d(minimum_filter1d(q,481),241);return x*q[:,None]
import subprocess,re
def lufs(p):s=subprocess.run(['ffmpeg','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;s=s[s.rindex('Summary'):];return [float(re.search(q+r':\s+(-?[\d.]+)',s)[1]) for q in('I','LRA','Peak')]
G=1.5
for it in range(6):
    y=limit(m*G,.74);sf.write(W+'mix.wav',y,SR,subtype='PCM_24');L=lufs(W+'mix.wav')
    if abs(L[0]+14)<.15:break
    G*=10**((-14-L[0])/20)
print('LUFS, LRA, true peak',L,'len',len(y)/SR,'clipped',int((np.abs(y)>.99).sum()))
# how far each line sits above everything else, in the band a phone speaker plays
for k,(sh,o) in OFF.items():
    i=int(T(sh,o)*SR);j=i+int(LN[k]['dur']*SR);r=lambda x:np.sqrt((bp(x[i:j].mean(1),400,5000)**2).mean());print(k,'voice over bed %.1f dB'%(20*np.log10(r(vx)/r(bed))),'OVER SHOT' if o+LN[k]['dur']>ED[sh][1] else '')
