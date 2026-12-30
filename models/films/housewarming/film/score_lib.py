def spec(a,f): A=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(A*f(q),len(a))
def voice(a):
    a=spec(a,lambda q:(1/(1+(95/np.maximum(q,1))**6))*(1+.75*np.exp(-(np.log2(np.maximum(q,1)/3200)/.75)**2))*(1-.22*np.exp(-(np.log2(np.maximum(q,1)/320)/.5)**2)))
    k=int(.012*SR); e=np.sqrt(np.convolve(a**2,np.ones(k)/k,'same')+1e-9); r=np.sqrt(np.mean(a[e>.25*e.max()]**2)); a=a/r*.17; e=e/r*.17
    return a*np.minimum(1,(np.maximum(e,1e-5)/.12)**(1/2.6-1))
sin,pi=np.sin,np.pi
def swp(f,d): return sin(2*pi*np.cumsum(f)/SR)
def loopn(d,lo,hi,seed=0,rate=0,dep=0): x=filt(np.random.default_rng(seed).normal(size=int(d*SR)),lo,hi); x/=np.sqrt((x**2).mean()); return x*(1+dep*sin(2*pi*rate*X(d)))
night_=lambda d:(loopn(d,60,350,1)*.10+sum(np.where((X(d)*r+p)%1<.32,1,0)*sin(2*pi*f*X(d))*(.5+.5*sin(2*pi*31*X(d)))*.035 for f,r,p in((4150,1.05,.1),(4620,.8,.5))))
def street(d):
    x=loopn(d,70,500,2)*.12; r=np.random.default_rng(5)
    for k in range(int(d*1.1)):
        t=r.uniform(0,d-.4); m=int(r.integers(2,5)); f=r.uniform(3000,4600)
        for j in range(m): u=X(.07); i=int((t+.095*j)*SR); y=swp(f*(1+.25*sin(u*45)),.07)*np.sin(pi*u/.07)**2*.05*r.uniform(.4,1); x[i:i+len(y)]+=y[:max(0,len(x)-i)]
    return x
clock=lambda d:sum((lambda z,i:np.concatenate([np.zeros(i),z,np.zeros(max(0,int(d*SR)-i-len(z)))])[:int(d*SR)])(fade(sin(2*pi*(2100,1700)[k%2]*X(.03))*np.exp(-X(.03)*160),.001,.01)*.10,int((.25+.5*k)*SR)) for k in range(int(d/.5)))
room_=lambda d:loopn(d,60,260,4)*.05+clock(d)
def crackle(d,dens=16,seed=0,lo=1200,hi=6500):
    r=np.random.default_rng(seed); x=loopn(d,70,420,seed)*.16*(1+.5*np.interp(X(d),np.linspace(0,d,int(d*7)+2),r.uniform(-1,1,int(d*7)+2)))
    for k in range(int(d*dens)): u=X(r.uniform(.004,.02)); i=int(r.uniform(0,d-.03)*SR); y=filt(r.normal(size=len(u)),lo,hi)*np.exp(-u*r.uniform(200,600)); x[i:i+len(y)]+=y/(abs(y).max()+1e-9)*r.uniform(.05,.45)
    return x
def roar(d,seed=0,lo=90,hi=1500): return loopn(d,lo,hi,seed)*.24*(1+.35*np.interp(X(d),np.linspace(0,d,int(d*22)+2),np.random.default_rng(seed).uniform(-1,1,int(d*22)+2)))
def F(a,s,t,g=1.,pan=0.): put(fx,a,T(s,t),g,pan)
def whomp(s,t,g=.8): x=X(.9); F(fade(np.sin(2*pi*np.cumsum(42+80*np.exp(-x*9))/SR)*np.exp(-x*4.5)+.9*filt(noise(.9),80,1100)*np.exp(-x*5),.004,.2),s,t,g)
def click(s,t,g=.4,f=2600,pan=0.): u=X(.09); F(fade((sin(2*pi*f*u)+.6*sin(2*pi*f*1.51*u)+.4*sin(2*pi*f*2.3*u))*np.exp(-u*70)+.5*noise(.09)*np.exp(-u*300),.0005,.02),s,t,g,pan)
def step(s,t,g=.3,pan=0.,soft=False): u=X(.13); F(fade(sin(2*pi*np.cumsum(95*np.exp(-u*18)+45)/SR)*np.exp(-u*30)+(.12 if soft else .45)*filt(noise(.13),300,3000)*np.exp(-u*(60 if soft else 45)),.002,.03),s,t,g,pan)
def squish(s,t,g=.12,pan=0.): u=X(.30); F(fade(band(noise(.30),620+0*u[0],260)*sin(pi*u/.3)**2*(1+.8*sin(2*pi*19*u))*3+.4*swp(240+160*sin(pi*u/.3),.3)*sin(pi*u/.3)**2*.25,.02,.05),s,t,g,pan)
def cloth(s,t,d=.25,g=.12,pan=0.): F(fade(filt(noise(d),700,4200)*sin(pi*X(d)/d)**2,.01,.03),s,t,g,pan)
def shim(s,t,g=.05,n=9,up=True):
    for k in range(n): u=X(.5); f=2400*2**(rng.integers(0,20)/12); F(fade(sin(2*pi*f*u)*np.exp(-u*11),.001,.05),s,t+.045*k,g*rng.uniform(.4,1),rng.uniform(-.6,.6))
def croak(s,t,g=.25): u=X(.28); F(fade(sum(sin(2*pi*92*k*u)/k for k in range(1,14))*(.5+.5*np.sign(sin(2*pi*31*u)))*sin(pi*u/.28)**1.2,.01,.03),s,t,g)
def ding(s,t,g=.2,m=93): u=X(1.6); F(fade(sum(sin(2*pi*hz(m)*r*u)*np.exp(-u*(3+2*i))/(1+i) for i,r in enumerate((1,2.01,2.76,5.4))),.001,.3),s,t,g)
def jingle_(s,t,g=.12,n=7,pan=0.): [click(s,t+.05*k+rng.uniform(0,.02),g*rng.uniform(.4,1),rng.uniform(3200,6400),pan) for k in range(n)]
def page(s,t,g=.35): F(fade(filt(noise(.36),1400,8000)*(sin(pi*X(.36)/.36)**2)*(1+.7*sin(2*pi*13*X(.36))),.01,.05),s,t,g,-.1)
def whoop(s,t,g=.10): u=X(.62); F(fade(filt(np.tanh(2.2*swp(620+880*np.minimum(1,u/.42),.62)),200,3500),.01,.18),s,t,g,.6)
bpm=60/104.; WC=[(45,(60,64,67,71)),(50,(60,65,69,72)),(43,(59,65,69,71)),(48,(59,64,67,71))]; WM=[(0,76,1.5),(1.5,74,.5),(2,72,1),(3,71,1),(4,69,2.5),(7,72,.5),(7.5,74,.5),(8,74,1.5),(9.5,72,.5),(10,71,1),(11,69,1),(12,67,3)]
def lounge(a,b,g=1.,drums=1.,lead=1.,up=0,start=0,st=0.,fin=.02,fo=.06):
    """the two of them at home: an electric piano, a round bass, a brush on a cymbal"""
    L=b-a; o=np.zeros((int(L*SR)+SR,2))
    for k in range(int(L/(4*bpm))+1):
        r,c=WC[(k+start)%4]; t=k*4*bpm
        for q,m,v in((0,r,.42),(1.5,r+7,.26),(2,r,.36),(3.5,r+12,.22)): ad(o,bs(m+up,.7),t+q*bpm,v)
        for q in(0,2.5): [ad(o,pno(m+up,1.5),t+q*bpm+.012*j,.050,(-.3,-.1,.1,.3)[j]) for j,m in enumerate(c)]
        if st: [ad(o,strg(m+up,4*bpm*.98,1.,.4),t,.030*st,(-.4,-.1,.1,.4)[j]) for j,m in enumerate(c)]
        if drums:
            for q in range(8): ad(o,hatc,t+q*.5*bpm,(.05,.09)[q%2]*drums,-.3)
            for q in(0,2): ad(o,kick,t+q*bpm,.26*drums)
            for q in(1,3): ad(o,clap,t+q*bpm,.05*drums,.1)
    for k in range(int(L/(16*bpm))+2):
        for q,m,d in WM:
            t=(16*k+q-4*start)*bpm
            if lead and 0<=t<L: ad(o,pno(m+up,min(2.2,d*bpm*2)),t,.16*lead,.05); ad(o,glk(m+12+up,.9),t,.035*lead,.25)
    bake(a,b,o*g,fin,fo)
def hit(t,ns,g=.07,d=1.2): [put(mu,strg(m,d,1.,.01),t,g) for m in ns]; [put(mu,brass(m,min(d,.8)),t,g*1.2) for m in ns[:3]]
def sting(s,t,ns=(57,60,64),g=.30,gap=.14): [put(mu,pizz(m,.5),T(s,t+gap*i),g) for i,m in enumerate(ns)]
def pad(s,t,d,ns,g=.05,a=.4): [put(mu,strg(m,d,1.,a),T(s,t),g,(-.4,0,.4)[i%3]) for i,m in enumerate(ns)]
def muzak(a,b,g=1.,start=0):
    E=60/126.; o=np.zeros((int((b-a)*SR)+SR,2)); CH=[(48,(64,67,71)),(45,(60,64,67)),(50,(60,65,69)),(43,(59,65,69))]; ME=[(0,79,1),(1.5,76,.5),(2,74,1),(3,76,1),(4,72,2),(6.5,71,.5),(7,72,.5),(8,74,1),(9.5,77,.5),(10,76,1),(11,74,1),(12,71,2.5)]
    for k in range(int((b-a)/(4*E))+1):
        r,c=CH[(k+start)%4]; t=4*k*E
        for q,m in((0,r),(1.5,r+7),(2,r+7),(3.5,r)): ad(o,bs(m,.5),t+q*E,.30)
        for q in(0,1.5,3,): [ad(o,uke(m,.4),t+q*E,.09,.3) for m in c]
        for q in range(8): ad(o,hatc,t+q*.5*E,.05,-.3)
    for q,m,d in ME:
        t=(q-4*start)*E
        if 0<=t<b-a: ad(o,whi(m,d*E*.9),t,.07,-.1); ad(o,glk(m+12,.8),t,.04,.2)
    bake(a,b,o*g,.03,.05)
