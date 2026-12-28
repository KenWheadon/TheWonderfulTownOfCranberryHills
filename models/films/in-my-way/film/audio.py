"""sound: voices, engine, crashes, fire, smoking, station, music -> mix.wav"""
import json,numpy as np,soundfile as sf
src=open('~/w/audio_fire.py').read()
exec(src[:src.index('OFF=dict(')])          # helpers from the previous film
HIT=json.load(open('hits.json'));ORDER=sorted(ED,key=lambda k:ED[k][0]);END=max(a+k for a,k in ED.values())
hel=src[src.index('def snap('):src.index('# --- smoking')];exec(hel)
smk=src[src.index('def puff('):src.index('puff(T(')];exec(smk)
exec(src[src.index('def whoosh('):src.index('put(',src.index('def whoosh(')+60) if 0 else src.index('\n',src.index('def whoosh('))])
exec(src[src.index('def fire('):src.index('FG=dict')])
exec(src[src.index('def pluck('):src.index('BAS=')]);
OFF=dict(o1=('cu1',.35),o2=('cu2',.25),o3=('plat',.3),o4=('ais',.2),o5=('f5',.35),o6=('cu3',.2),o7=('f7',.35),o8=('end',1.35),d1=('dave1',.35),d2=('dup',.55),k1=('kit1',.35),b1=('boss',.85),a1=('door',.35),a2=('tr1',.25))
for k,(sh,o) in OFF.items():
    x=wav(f'tts/{k}.wav');g=.86;pan=.1
    if k[0]=='o':x=x+.22*lp(x,300);g=1.0;pan=0
    if k[0]=='a':x=np.tanh(bp(x,420,3200)*3.2)*.55;x=room(x,.5,.22);g=.62;pan=0
    put('vox',T(sh,o),x,g*dict(o3=1.95,o4=1.95,a1=1.8,d1=1.35,o6=1.25).get(k,1),pan)
# short cries from the people he runs into
cry=['h1','h2','h5','h3','h6','h4'];ci=0;last=-9
def crash(t0,g=1,pan=0):
    put('fx',t0,thud(72,.10,.5),1.15*g,pan);n=int(.18*SR);put('fx',t0,bp(noise(.18)[:n],250,2600)*env(n,.001,.04),.55*g,pan);put('fx',t0+.01,ring([410,655,1130],[.05,.04,.03],[.4,.3,.2],.3),.35*g,pan);swish(t0+.03,.55,300,1600,.16*g,pan)
for n in('con','side','edge','escw','dhit','jump','plat','pins','door','ais','top'):
    for i,h in enumerate(HIT[n]):
        if h is None and n!='pins':continue
        if n=='pins':h=HIT[n][0]+[0,.12,.14,.24,.27,.30,.37,.39,.42,.44][i]
        pan=[-.35,.35,0][i%3];crash(T(n,h),1 if n!='pins' else .6,pan)
        t1=T(n,h)+.10
        if t1-last>.42 and n!='dhit' and not any(T(s_,o_)-.35<t1<T(s_,o_)+LN[k_]['dur'] for k_,(s_,o_) in OFF.items()):
            x=wav(f'tts/{cry[ci%6]}.wav',1+.05*((ci*5)%5-2));put('vox',t1,x,.50,pan);last=t1;ci+=1
        d=T(n,h+.95)
        if d<end(n):put('fx',d,thud(58,.08,.35),.5,pan)
h=HIT['dhit'][0];put('vox',T('dhit',h+.16),wav('tts/h3.wav'),.7,.15);splat(T('dhit',h+.75),.4)
# bowling pins
t0=T('pins',HIT['pins'][0])
for k in range(14):put('fx',t0+.02+rng.uniform(0,.55),ring([720,1190,1740],[.035,.025,.02],[.5,.35,.2],.2),.30*rng.uniform(.5,1),rng.uniform(-.6,.6))
# engine: pitch and level through the film
REV=dict(con=(70,125,.45),cu1=(120,128,.30),hyp1=(126,130,.26),side=(125,138,.5),edge=(128,120,.5),escw=(118,132,.42),cu2=(122,126,.30),dave1=(80,118,.22),dhit=(120,128,.45),jump=(135,150,.5),plat=(122,134,.42),hyp2=(130,134,.26),pins=(126,140,.45),door=(130,38,.42),tr1=(36,36,.16),kit1=(36,36,.08),f5=(36,38,.12),ais=(110,138,.45),stuck=(140,146,.36),cu3=(142,144,.24),dup=(136,136,.16),hyp3=(110,185,.30),rkt=(175,215,.6),top=(210,110,.5),boss=(90,38,.35),f7=(36,36,.13),end=(36,38,.14))
f=np.zeros(N);g_=np.zeros(N)
for n,(a,b,g) in REV.items():
    i,j=int(T(n)*SR),min(N,int(end(n)*SR));u=np.linspace(0,1,j-i)
    if n=='door':u=np.clip(u/.55,0,1)
    if n=='boss':u=np.clip(u/.2,0,1)
    f[i:j]=a+(b-a)*u;g_[i:j]=g
i=int(T('end',3.05)*SR);j=int(end('end')*SR);u=np.linspace(0,1,j-i);f[i:j]=38+120*np.abs(np.sin(u*np.pi*2.5))**.7*(.5+.5*u);g_[i:j]=.14+.36*u
sm=lp(np.r_[f[0]*np.ones(SR),f],9)[SR:];gs=lp(g_,14);wob=lp(rng.standard_normal(N),16);wob/=abs(wob).max();ph=2*np.pi*np.cumsum(sm*(1+.03*wob))/SR
bz=((ph/(2*np.pi))%1)*2-1;x=np.tanh(1.8*bz+.9*np.sin(ph*2)+.6*np.sin(ph*.5));x=.7*lp(x,1500)+.25*bp(rng.standard_normal(N),300,2200)*(.5+.5*np.sin(ph));put('fx',0,x*gs,.30)
def skid(t0,d,g):
    n=int(d*SR);e=np.arange(n)/SR;fr=1150+130*np.sin(2*np.pi*7*e)-260*e/d;x=np.sin(2*np.pi*np.cumsum(fr)/SR)*.6+.4*np.sin(2*np.pi*np.cumsum(fr*1.51)/SR);x=x*(.6+.4*rng.random(n))+bp(noise(d)[:n],900,3500)*.5;put('fx',t0,x*np.minimum(1,np.minimum(e/.03,(d-e)/.1)),g)
skid(T('door',.55),.75,.16);skid(T('boss',.02),.45,.22);skid(T('side',.0),.3,.08);skid(T('top',1.1),.5,.14);skid(T('jump',1.05),.4,.12)
put('fx',T('jump',.97),thud(50,.12,.6),1.4);clatter(T('jump',.98),.35);put('fx',T('top',.96),thud(50,.12,.6),1.4);clatter(T('top',.97),.35)
# rattling down / up the steps
def rattle(a,b,r,g):
    t=a
    while t<b:put('fx',t,thud(95,.025,.12),g*rng.uniform(.7,1.2),rng.uniform(-.2,.2));tick(t,.12*g,rng.uniform(900,1500));t+=1/r
rattle(T('escw',.2),end('dave1'),11,.5);rattle(T('dhit'),end('dhit'),12,.55);rattle(T('stuck'),end('hyp3'),17,.30);rattle(T('rkt',.1),T('rkt',.95),24,.5)
# fire all the way through, louder close up
CU={'cu1','hyp1','cu2','hyp2','f5','cu3','hyp3','f7'}
for n in ORDER:fire(T(n),end(n),.10 if n in CU else .045)
# smoking: drags everywhere, a steam train when he hyper-smokes
def chuff(a,b,per,g):
    t=a;i=0
    while t<b:suck(t,per*.42,g*.9);puff(t+per*.45,per*.9,g*1.25,.35*(-1)**i);crisp(t,per*.4,g*.5,150);tick(t+per*.95,.10,2300);t+=per;i+=1
chuff(T('hyp1'),end('hyp1'),.36*.6,.22);chuff(T('hyp2'),end('hyp2'),.28*.6,.24);chuff(T('end',3.1),end('end'),.20,.22)
for n in('cu1','cu2','cu3','f5','f7','tr1','boss','stuck','dup','plat'):
    d=ED[n][1]
    for o in np.arange(.05,d-.4,.95):suck(T(n,o),.22,.05);puff(T(n,o+.25),.5,.07)
suck(T('hyp3',.15),1.65,.50);crisp(T('hyp3',.2),1.6,.26,220);t0=T('hyp3',1.85);put('fx',t0,thud(46,.25,1.),1.4);whoosh(t0,1.4,1.5,40,800);whoosh(t0,.9,.6,400,4000);whoosh(T('rkt',.05),1.3,1.0,80,2400);swish(T('rkt',.55),.8,200,2500,.35)
# train
def chime(t0,ms=(76,72)):
    for k,m in enumerate(ms):f_=440*2**((m-69)/12);put('fx',t0+k*.34,ring([f_,f_*2,f_*3.01],[.35,.18,.1],[.5,.18,.06],1.0),.30)
chime(T('door',.0));n=int(.5*SR);put('fx',T('door',1.75),bp(noise(.5)[:n],500,3000)*np.hanning(n),.28);put('fx',T('door',2.18),thud(85,.06,.3),.8);chime(T('tr1',.0),(81,))
ta,tb=T('tr1'),end('ais');n=int((tb-ta)*SR);e=np.arange(n)/SR;put('fx',ta,(lp(noise(tb-ta)[:n],160)*2.6+bp(noise(tb-ta)[:n],300,900)*.20)*(1+.25*np.sin(2*np.pi*.7*e))*np.minimum(1,np.minimum(e/.1,(tb-ta-e)/.05)),.17)
t=ta
while t<tb-.2:
    for o in(0,.14):put('fx',t+o,thud(110,.03,.15),.42);tick(t+o,.09,700)
    t+=.86
# escalator hum and room tone
nn=N+SR*4;tt=np.arange(nn)/SR;am=lp(rng.standard_normal(nn),380)*.016+.0035*np.sin(2*np.pi*120*tt);mur=bp(rng.standard_normal(nn),250,900)*(1+.6*np.sin(2*np.pi*.9*tt)*np.sin(2*np.pi*.37*tt))*.006;B['amb'][:,0]+=am+mur;B['amb'][:,1]+=np.roll(am+mur,911)
def hum(a,b,g):n=int((b-a)*SR);e=np.arange(n)/SR;put('amb',a,(np.sin(2*np.pi*74*e)*.5+lp(noise(b-a)[:n],240)*1.2+.3*np.sin(2*np.pi*148*e))*np.minimum(1,np.minimum(e/.05,(b-a-e)/.05)),g)
hum(T('escw'),end('dhit'),.05);hum(T('stuck'),end('hyp3'),.07)
# --- music: walking bass and brushes, faster when he drives, silent when people are deadpan
BAS=[45,48,52,51,50,53,57,56,45,48,52,54,52,50,47,44];TOP=[(None,69),(72,None),(None,76),(75,None),(None,74),(77,None),(76,74),(None,71),(None,69),(72,74),(None,76),(None,78),(76,None),(None,74),(71,None),(None,68)]
exec(src[src.index('def walk('):src.index("walk(.15,")])
def drive(a,b,g=.34,st=0):
    walk(a,b,.27,g,1,st)
    t=a;i=0
    while t<b-.05:
        n=int(.09*SR);put('mus',t,bp(noise(.09)[:n],1500,8000)*env(n,.001,.022),g*(.42 if i%2 else .14));t+=.27;i+=1
drive(T('con',1.58),T('cu1',.3));walk(T('cu1',.3),end('cu1'),.27,.17,0,4);drive(T('hyp1'),end('escw'),.34);walk(T('cu2'),end('cu2'),.27,.17,0,4)
hit(T('dave1',.02),(45,51),.22);drive(T('dhit',HIT['dhit'][0]),end('hyp2'),.32,2);hit(T('pins',.05),(57,60,64),.25);drive(T('pins',HIT['pins'][0]),T('door',1.3),.36);hit(T('door',2.2),(45,51,57),.3)
hit(T('tr1',2.0),(45,52),.16);hit(T('kit1',.05),(44,50),.16);hit(T('f5',1.75),(45,51),.24);drive(T('ais',.05),end('ais'),.36,8)
walk(T('stuck'),T('cu3'),.27,.26,0,0);walk(T('cu3'),end('cu3'),.27,.16,0,0);walk(T('dup',.3),end('dup'),.52,.20,1,0,0)
for k in range(12):put('mus',T('hyp3',.2)+1.6*(k/12)**.75,pluck(57+k,.4,.6),.18+.022*k)
drive(T('rkt',.05),T('top',1.5),.40);hit(T('boss',.42),(45,51,57),.3);hit(T('f7',2.35),(45,52),.2);hit(T('end',.35),(44,51),.18)
for k in range(8):put('mus',T('end',3.2)+.9*(k/8)**.8,pluck(57+k,.35,.6),.16+.02*k)
crash(END+.0,1.25);t0=END+.02;clatter(t0+.45,.3);hit(t0+.75,(33,45,57,60,64,69),.42);put('vox',END+.32,wav('tts/h4.wav'),.0)
mixsrc=src[src.index('# --- mix'):].replace("rev(B['fx'],.16)","rev(B['fx'],.16)*(1-.72*np.clip(ve/(ve.max()*.35),0,1))[:,None]");exec(mixsrc)
for k,(sh,o) in OFF.items():
    i,j=int(T(sh,o)*SR),int((T(sh,o)+LN[k]['dur'])*SR);r=lambda x:20*np.log10(np.sqrt((x[i:j]**2).mean())+1e-9);print('\n',k,'voice over the rest, dB',round(r(rev(v,.13)[:N])-r((rev(B['fx'],.16)*(1-.72*np.clip(ve/(ve.max()*.35),0,1))[:,None]+rev(B['mus'],.12)*duck[:,None])[:N]),1),end='')
