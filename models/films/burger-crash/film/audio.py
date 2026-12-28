exec(open('~/w/alib.py').read())
OFF=dict(p1=('est',.75),f1=('f1',.75),p2=('p2',.45),f2=('f2',.5),p3=('p3',.45),f3=('f3',.95),f4=('f4',.2),p4=('pour',1.6),p5=('salt',1.3),e1=('e1',.45),e2=('e2',.7),e3=('e3',1.05),f5=('f5',.65),e4=('fry',.4),e5=('up',1.7),f6=('f6',.45),p6=('p6',.95))
def gurgle(a,d,g=.12,rate=16,lo=160,hi=520):
    for _ in range(int(d*rate)):bubble(a+rng.uniform(0,d),g*rng.uniform(.4,1),rng.uniform(lo,hi),rng.uniform(-.25,.25))
for k,(sh,o) in OFF.items():
    x=wav(f'tts/{k}.wav');t0=T(sh,o);w=k[0]
    if w=='f':x=x+.22*lp(x,300)
    if w=='p':   # said through the liquid: wobble plus bubbles
        e=np.arange(len(x))/SR;y=np.interp(np.arange(len(x))+SR*.0011*np.sin(2*np.pi*6.5*e)+SR*.0005*np.sin(2*np.pi*13*e),np.arange(len(x)),x);x=.8*y+.35*lp(y,700);gurgle(t0-.12,len(x)/SR+.35,.085)
    put('vox',t0,x,{'f':1.35,'p':1.45,'e':1.75}[w]*{'p4':1.35,'p5':1.35,'e5':1.45}.get(k,1),{'f':-.10,'p':.08,'e':0}[w])
def fire(a,b,g):
    d=b-a;n=int(d*SR);e=np.arange(n)/SR;slow=lp(rng.standard_normal(n),5);slow=1+.45*slow/np.abs(slow).max();x=(lp(noise(d)[:n],220)*5.5+bp(noise(d)[:n],250,1100)*.55)*slow*np.minimum(1,np.minimum(e/.05,(d-e)/.05));put('fx',a,x,g);crisp(a,d-.02,g*.55,26)
FG=dict(door=.09,f1=.12,p2=.03,f2=.07,p3=.03,f3=.08,f4=.11,sign=.03,pour=.07,burg=.03,salt=.07,rum=.03,rise=.06,e1=.03,e2=.03,phone=.02,e3=.03,f5=.12,fry=.06,dunk=.03,wait=.07,up=.06,crisp=.03,f6=.12,p6=.03)
for k,g in FG.items():fire(T(k),end(k),g)
def smoke(k,a=.1):suck(T(k,a),.45,.07);puff(T(k,a+.5),.7,.08,-.1)
smoke('f1',.05);smoke('f5',.02);smoke('f6',1.35)
# the room and the door
gurgle(T('est'),3.3,.05,7);fire(T('est',1.8),end('est'),.045)
def creak(t0,d,g):
    n=int(d*SR);e=np.arange(n)/SR;f=190+90*np.sin(2*np.pi*.9*e)+60*e/d;s=2*((np.cumsum(f)/SR)%1)-1;put('fx',t0,bp(s*(.5+.5*np.sin(2*np.pi*23*e)),500,3200)*np.hanning(n)**.5,g,.05)
tick(T('est',2.38),.5,700);creak(T('est',2.45),.7,.07);creak(T('door',.15),.6,.14);whoosh(T('door',.2),1.0,.7,60,900);put('fx',T('door',.78),thud(95,.05,.3),.7)
for k in range(3):put('fx',T('door',.95+.42*k),thud(120,.03,.2),.42);tick(T('door',.95+.42*k),.07,900)
# burp
def burp(t0,d=.42,g=.8):n=int(d*SR);e=np.arange(n)/SR;f=95-35*e/d;p=2*np.pi*np.cumsum(f*(1+.18*np.sin(2*np.pi*27*e)))/SR;x=np.sign(np.sin(p))*.5+np.sin(p);put('fx',t0,room(lp(x*np.minimum(1,e/.03)*np.minimum(1,(d-e)/.12),900),.3,.1),g*.35)
burp(T('p3',1.75));gurgle(T('p3',1.75),.6,.2,24)
# bags, fries, burgers, salt
def rustle(t0,d,g):
    for _ in range(int(d*38)):q=t0+rng.uniform(0,d);n=int(rng.uniform(.01,.05)*SR);put('fx',q,bp(rng.standard_normal(n),1500,8000)*np.hanning(n),g*rng.uniform(.3,1),rng.uniform(-.4,.1))
rustle(T('f3',.2),.7,.30);rustle(T('f4',.0),1.6,.07);rustle(T('pour',0),2.9,.20)
def patter(a,d,g,rate=60):
    for _ in range(int(d*rate)):q=a+rng.uniform(0,d);n=int(.04*SR);put('fx',q,bp(noise(.04)[:n],250,2200)*env(n,.001,.008),g*rng.uniform(.3,1),rng.uniform(-.2,.3))
patter(T('pour',.55),2.6,.22);patter(T('burg',.0),1.9,.16,45)
for i in range(11):
    t0=T('burg',.05+.5+.24*i)
    if t0<end('burg'):splat(t0,.55);put('fx',t0,thud(105,.05,.25),.55)
for i in range(15):
    t0=T('salt',.2+i*2*np.pi/21/2);
    if t0<T('salt',2.0):n=int(.10*SR);put('fx',t0,bp(noise(.10)[:n],3500,11000)*env(n,.012,.03),.34,-.15)
crisp(T('salt',.6),1.9,.05,60)
# something is coming up
n=int(2.0*SR);e=np.arange(n)/SR;put('fx',T('rum'),lp(noise(2.0)[:n],90)*(e/2)**1.2*np.minimum(1,(2-e)/.15),3.6);gurgle(T('rum',.1),1.7,.26,34,120,420);patter(T('rum',.4),1.3,.20,40)
t0=T('rise',.15);put('fx',t0,thud(46,.30,1.1),1.0);whoosh(t0,1.2,.8,80,1600);splat(t0+.05,1.1);splat(t0+.16,.8);patter(t0+.4,1.0,.34,70);gurgle(t0,1.4,.2,26)
n=int(.9*SR);e=np.arange(n)/SR;put('fx',t0+.22,bp(noise(.9)[:n],700,3800)*np.sin(np.pi*e/.9)**.7,.22)    # a very dry gasp
crisp(T('e1',.05),.5,.08,60);rustle(T('e2',.1),.4,.05)
tick(T('phone',.12),.25,1700);put('fx',T('phone',.5),ring([523,415],[.30,.30],[.5,.5],1.),.24);put('fx',T('phone',.78),ring([392,311],[.5,.5],[.5,.5],1.4),.26)
for o in(.44,2.22):tick(T('e3',o),.10,420)
# frying
def fryer(a,b,g):
    d=b-a;n=int(d*SR);e=np.arange(n)/SR;put('fx',a,bp(noise(d)[:n],2200,10000)*(1+.25*lp(rng.standard_normal(n),9)*8)*np.minimum(1,np.minimum(e/.04,(d-e)/.04)),g);crisp(a,d-.02,g*2.2,110);gurgle(a,d,g*.9,22,220,700)
fryer(T('fry'),end('fry'),.055);fryer(T('dunk'),end('dunk'),.20);fryer(T('wait'),end('wait'),.15);fryer(T('up'),end('up'),.055);fryer(T('crisp'),end('crisp'),.05);fryer(T('f6'),end('f6'),.035);fryer(T('p6'),end('p6'),.022)
splat(T('fry',2.6),.6);whoosh(T('fry',2.55),1.1,.35,900,7000);whoosh(T('dunk',.1),1.6,.40,1200,8000)
put('fx',T('wait',2.02),ring([2093,4186,6300],[.55,.3,.15],[.5,.25,.12],1.6),.42,.15)     # ding
t0=T('up',.2);whoosh(t0,1.0,.8,200,3500);splat(t0+.05,.9);crisp(t0+.3,1.6,.28,130)
for o in(.25,.62,1.0,1.3):crisp(T('crisp',o),.12,.35,240)
gurgle(T('p6',.0),3.2,.05,8);splat(T('p6',.55),.28);crisp(T('p6',2.4),.35,.16,120)
nn=N+SR*4;am=lp(rng.standard_normal(nn),380)*.010+.0026*np.sin(2*np.pi*120*np.arange(nn)/SR);B['amb'][:,0]+=am;B['amb'][:,1]+=np.roll(am,911)
# --- music: the family's walking bass; low strings for the resurrection
def pad(t0,d,ms,g):
    n=int(d*SR);e=np.arange(n)/SR;x=np.zeros(n)
    for m in ms:
        f=440*2**((m-69)/12)
        for dt in(-.12,.0,.11):ph=2*np.pi*(f*2**(dt/12)*e)+.12*np.sin(2*np.pi*5.1*e+m);x+=sum(np.sin(k*ph)/k**1.5 for k in range(1,7))
    x=lp(x,2200)/len(ms)/3*np.minimum(1,np.minimum(e/.35,(d-e)/.5));put('mus',t0,x,g*.8,-.25);put('mus',t0+.011,x,g*.8,.25)
walk(T('est',.1),T('est',2.35),.52,.22,0,0,0);hit(T('door',.2),(33,45,51,57),.42)
for i in range(4):put('mus',T('door',.95+.42*i),pluck(45-i,1.0,.2),.34)
hit(T('f1',1.95),(45,52),.2);hit(T('p2',1.55),(44,51),.2);walk(T('f2',.1),end('f2'),.46,.18,0,4,0);hit(T('p3',2.25),(45,51),.25)
walk(T('f3',.0),end('f4'),.40,.24,1,0);hit(T('sign',.02),(45,52,57,61),.32)
walk(T('pour',.05),end('salt'),.30,.36,1,0)
pad(T('rum'),1.9,(33,39,45),.26)
for i,(o,ms) in enumerate(((0,(45,57,61,64,69)),(1.35,(50,57,62,66,74)))):pad(T('rise',.12+o),1.9,ms,.34)
for k,m in enumerate((69,73,76,81,85)):put('mus',T('rise',.2+.13*k),pluck(m,1.6,.7),.30,.2)
walk(T('e1',.1),end('e2')-.3,.52,.17,1,0,0)
hit(T('e3',2.0),(44,51),.22);hit(T('f5',1.6),(45,52),.18)
walk(T('fry',.05),T('fry',2.5),.46,.22,0,8,0)
for k in range(9):put('mus',T('fry',2.55)+k*.13,pluck(69-k,.4,.5),.20)
walk(T('wait',.05),T('wait',1.9),.46,.18,1,4)
pad(T('up',.15),2.9,(45,57,61,64,73),.26);walk(T('crisp',.05),end('f6'),.36,.26,1,0)
hit(T('p6',.05),(45,52),.18);hit(T('p6',2.62),(33,45,57,61,64,69),.44)
# --- mix
src=open('~/w/audio_mix.py').read();exec(src[src.index('# --- mix'):])
print()
for k,(sh,o) in OFF.items():
    i,j=int(T(sh,o)*SR),int((T(sh,o)+LN[k]['dur'])*SR);r=lambda x:20*np.log10(np.sqrt((x[i:j]**2).mean())+1e-9);print(k,round(r(v)-r(B['fx']+B['mus']*duck[:,None]),1),end=' | ')
