"""mix.py OUT.wav : the soundtrack of I DON'T KNOW. Everything that is not a voice is played here, in code; the spoken lines come from vo/.
Two sounds matter most: the bars (steel, bending, always just out of sight) and Juggernaut's walk, a slow double bass with finger snaps that comes in when she has done it again. The rest is a quiet room."""
from master import *; from shots import ID
S1=lambda n,t=0:START[ID[n]]+t
x_=X(.16); SNAP=nz(fade(band(rng.normal(size=len(x_)),2300,700)*np.exp(-x_*75)+.5*band(rng.normal(size=len(x_)),1300,300)*np.exp(-x_*55),.0004,.03)); BRSH=brush(.20)
def upright(m,d): x=X(d+.12); p=np.cumsum(hz(m)*(1+.015*np.exp(-x*30)))/SR; return fade(nz(np.sin(2*np.pi*p)+.55*np.sin(4*np.pi*p)*np.exp(-x*5)+.25*np.sin(6*np.pi*p)*np.exp(-x*9)+.12*filt(rng.normal(size=len(x)),300,2500)*np.exp(-x*60))*np.exp(-x*2.6),.003,.06)
def clar(m,d): x=X(d); p=np.cumsum(hz(m+.10*np.sin(2*np.pi*5*x)*np.clip(x*4-.6,0,1)))/SR; return fade(nz(sum(np.sin(2*np.pi*k*p)*a for k,a in((1,1.),(3,.42),(5,.20),(7,.08)))+.03*filt(rng.normal(size=len(x)),1500,6000))*np.clip(x/.03,0,1),.004,.06)
B=.56      # her walk: seconds a step
def strut(t,n=8,g=1.,mel=True):
    """C minor, two steps to the bar: down, and a little further down"""
    L=(36,43,39,42,41,36,38,43)
    for i in range(n):
        put(mu,upright(L[i%8],B*.85),t+i*B,.95*g); put(mu,BRSH,t+i*B,.12*g,.2); i%2 and put(mu,SNAP,t+i*B,.42*g,-.3); i%4==3 and put(mu,upright(L[(i+1)%8]-1 if i%8!=7 else 35,.16),t+(i+.67)*B,.5*g)
    if mel:
        for b,m,d in((.67,60,.22),(1,63,.35),(1.67,62,.18),(2,60,.5),(4.67,67,.2),(5,66,.35),(5.67,65,.2),(6,63,.6)):
            if b<n: put(mu,clar(m,d),t+b*B,.17*g,.3)
def button(t,g=1.): [put(mu,upright(m,.5),t+d*B,.9*g) for d,m in((0,43),(.67,36))]; put(mu,SNAP,t+1.34*B,.45*g,-.2)
def steel(t,d,g=.5,pan=.3,f=1.):
    """a bar that would rather not"""
    n=int(d*SR); a=np.zeros(n); p=.02
    while p<d-.03: a[int(p*SR)]=rng.uniform(.5,1); p+=1/(24+34*np.sin(np.pi*p/d))*rng.uniform(.8,1.25)
    x=X(d)[:n]; b=sum(band(a,q*f,w)*k for q,w,k in((410,60,1.),(980,60,.9),(1730,90,.6),(2680,120,.35))); w=np.sin(2*np.pi*np.cumsum(f*(230+150*np.sin(np.pi*x/d)**2+12*np.sin(2*np.pi*7*x)))/SR); w=nz(np.tanh(w*2)*np.sin(np.pi*x/d)**1.5); put(fx,fade(nz(b)+.20*w,.03,.10),t,g,pan)
def clang(t,g=.4,pan=.3): x=X(1.6); put(fx,fade(sum(np.sin(2*np.pi*f*x)*np.exp(-x*k)*q for f,k,q in((212,5,1.),(398,6,.8),(731,8,.7),(1180,11,.5),(2260,16,.3)))+.7*nz(noise(1.6,200,5000))*np.exp(-x*45),.001,.1),t,g,pan); thump(t,g*1.6)
def shot(t,g=1.): bang(t,.55*g); x=X(.25); put(fx,fade(nz(noise(.25,800,9000))*np.exp(-x*30),.0005,.05),t,.35*g)
def squeak(t,g=.12,pan=0.,f=900): x=X(.12); put(fx,fade(np.sin(2*np.pi*np.cumsum(f*(1+.5*np.sin(np.pi*x/.12)))/SR)*np.sin(np.pi*x/.12),.01,.03),t,g,pan)
def pick(t,d,g=.07,pan=.5): u=0; [tick(t+q,g*rng.uniform(.5,1),rng.uniform(2600,3900),pan) for q in np.arange(.1,d-.05,.19)]
def chew(t,n=3,g=.12): [wet(t+.24*i,.10,g*1.6,40) for i in range(n)]
def paws(t,n,d=.45,g=.5): [thump(t+d*i,g*.5) or step(t+d*i,g*.35) for i in range(n)]
voices(gain={'s_sun':1.05,'c_right':.95},pan={'c_right':-.3,'t_right':.2,'b_right':.4})
# ---- the street
e=S1("That's my hat"); air(0,e,90,420,.030); birds(0,S1("That's theft"),.028)
a=S1('His sun'); paws(a+.35,5,.46,.7); strut(a+.15,5,.75,False)
a=S1("That's theft"); cloth(a+.75,.3,.16); click(a+1.12,.5); shot(a+1.45)
a=S1('Oh, good'); wet(a+.05,.5,.5); cloth(a+2.5,.3,.12); x=X(.95); put(fx,fade(nz(filt(noise(.95,500,3400)*(.6+.4*np.sin(2*np.pi*17*x)),500,3400))*(x/.95)**1.2,.05,.03),a+3.35,.16); pop(a+4.33,.25); chew(a+4.6,2)
a=S1('Five more'); [(shot(a+t,.85),wet(a+t+.08,.2,.3)) for t in(.35,.70,1.05,1.40,1.75)]; click(a+2.25,.8); click(a+2.6,.8)
a=S1('Six patches'); [cloth(a+1.45+.13*i,.16,.22,(-1)**i*.4) for i in range(9)]; wet(a+1.6,1.1,.6,40); [tick(a+rng.uniform(1.9,3.1),.05,1400,rng.uniform(-.6,.6)) for _ in range(12)]
a=S1('Resisting'); wet(a+.15,.25,.25); wet(a+3.05,.2,.2)
a=S1('She knows the way'); strut(a+.05,5,.9); paws(a+.1,6,.45,.5); [step(a+.12+.27*i,.12,-.5) for i in range(9)]
# ---- the station
s0=e; air(s0,S1("I Don't Know",3.4)-s0,70,300,.030)
def clock_(n,k=None): a=S1(n); d=next(s['s'] for s in SHOTS if s['name']==n); [tick(a+q,.05,2300,-.4) for q in np.arange(.5,d,1.)]
a=S1("That's my hat"); clock_("That's my hat"); cloth(a+1.9,.7,.20); cloth(a+2.7,.9,.22); [squeak(a+t,.03,.1,500) for t in(2.9,3.2)]; pop(a+3.72,.35); cloth(a+4.6,.25,.12)
a=S1('Clang'); steel(a,.28,.12,.1,.7); clang(a+.30,.42,.2); pick(a+.9,1.7,.10); button(a+1.05,.8)
a=S1('A good day'); [cloth(a+.75,.2,.1)]; click(a+1.35,.6); steel(a+2.75,.95,.42,.6); clock_('A good day')
a=S1("How'd you do that?"); strut(a,6,.95); pick(a,3.2,.06); chew(a+.2,2,.08)
a=S1("I don't know"); chew(a+.3,3,.12); clock_("I don't know")
a=S1('Hours'); cloth(a+.15,.25,.18); x=X(.35); put(fx,fade(nz(noise(.35,1200,6000))*np.exp(-x*4),.01,.05),a+.55,.12); thump(a+.95,.25)
a=S1('Nobody look away'); steel(a+4.62,.55,.45,-.2)
a=S1("It's a bow"); strut(a,5,.95); pick(a,2.8,.05)
a=S1('Is it?'); clock_('Is it?'); cloth(a+2.0,.3,.08)
a=S1('I never blink'); creak(a+.35,.5,.12,.3); pick(a,2.8,.06,-.3)
a=S1('He does not blink'); trem(a,2.55,(48,51,54),.06); put(mu,strs(60,2.5),a,.03)
a=S1('She does not either')
a=S1('Four hours'); [tick(a+q,.16,2300,0) for q in np.arange(.05,1.85,.11)]; pick(a,1.9,.05)
a=S1('How long?'); trem(a+.1,3.7,(47,50,53),.05); [drip(a+t,.10,.1) for t in(.85,2.2,3.45)]; [tick(a+.9+.5*i,.06,2300,-.4) for i in range(5)]
a=S1('All day'); shot(a+.55); wet(a+.65,.35,.6); steel(a+1.0,.55,.40,.5); clang(a+1.65,.16,.5); [squeak(a+1.95+.13*i,.10,.5,800+90*i) for i in range(4)]; steel(a+2.4,.35,.25,.5,1.3)
a=S1('The bars'); cloth(a+.05,.3,.1); button(a+.45,.7)
a=S1('A birdcage'); strut(a,8,.95); squeak(a+.4,.06,.6,650); squeak(a+1.5,.05,.6,600)
air(S1('We have it on tape'),S1('He did it')-S1('We have it on tape'),5000,9000,.010,.1); click(S1('We have it on tape')+1.9,.6)
a=S1('Exhibit A'); d=6.4; hum=X(d); put(fx,fade(.6*np.sin(2*np.pi*60*hum)+.3*np.sin(2*np.pi*180*hum)+.25*nz(noise(d,2000,8000)),.02,.02),a,.035); steel(a+1.2,1.2,.22,.1,1.1); a=S1('Exhibit B'); x=X(.17); put(fx,fade(nz(noise(.17,500,9000)),.002,.02),a,.16); [steel(a+.1+.45*i,.35,.13,.1,1.3+.1*i) for i in range(3)]
a=S1('Everybody looks'); click(a+.1,.5); [cloth(a+.9+.22*i,.2,.10,.5-.3*i) for i in range(4)]
a=S1('She has a closer look'); cloth(a+.6,.8,.10); clock_('She has a closer look')
a=S1("Even she doesn't know"); [cloth(a+.7+.1*i,.2,.05) for i in range(3)]
a=S1('He did it'); pick(a,.6,.16,0); click(a+.70,1.2,0); steel(a+.8,.32,.10,.1,1.5); ding(a+.72,.10,1568); [put(mu,vibe(m,.5),a+.78+.09*i,.12) for i,m in enumerate((60,64,67,72))]
a=S1('Clang again'); clang(a+.25,.50,0)
a=S1('Next time'); chew(a+.55,3,.13); clock_('Next time')
a=S1("I Don't Know"); strut(a-.25,6,1.05); steel(a+2.15,.9,.35,.7)
master(sys.argv[1],np.zeros((N,2)),np.zeros((N,2)),quiet=())
