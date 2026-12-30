"""mix.py OUT.wav : the soundtrack of Time Out. Everything that is not a voice is played here, in code.
The diner has a radio. The radio stops when Vice Principal Void comes, and nothing plays in the shadow dimension but the dark. Everybody who comes back comes up like a lift, with a bar of lift music and a ding. After its holiday there is a steel drum."""
from master import *; from shots import ID, IN
radio_,lift_,drum_=bus(),bus(),bus(); S1=lambda n,t=None:START[ID[n]]-IN[ID[n]]+(0 if t is None else t); L1=lambda n:next(s['s'] for s in SHOTS if s['name']==n)
def pluck(m,d=.5): x=X(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*x)*np.exp(-x*(5+3*k))/k for k in range(1,6)),.002,.05)
def steel(m,d=1.1): x=X(d); f=hz(m); return fade((np.sin(2*np.pi*f*x)+.55*np.sin(2*np.pi*f*2.003*x)*np.exp(-x*2)+.30*np.sin(2*np.pi*f*3.01*x)*np.exp(-x*5))*np.exp(-x*4.2)*(1+.12*np.sin(2*np.pi*7*x)),.002,.1)
def organ(m,d): x=X(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*x+.3*np.sin(2*np.pi*.7*x))*g for k,g in((.5,.5),(1,1.),(2,.35),(3,.14))),.25,.35)
BRSH=brush(.18)
# ---- the radio: a slow, contented waltz
W3=.52; TUNE=[(76,2),(74,1),(72,2),(69,1),(71,1),(72,1),(74,1),(67,3),(76,2),(77,1),(79,2),(76,1),(74,1),(72,1),(71,1),(72,3)]; CH3=[(48,64,67),(45,60,64),(50,65,69),(43,59,65)]
def radio(a,b,g=1.):
    n=0; t=a
    while t<b-.05:
        c=CH3[(n//3)%4]; put(radio_,pluck(c[0],.7) if n%3==0 else pluck(c[1],.3)+pluck(c[2],.3),t,(.34 if n%3==0 else .13)*g,-.2); n%3 and put(radio_,BRSH,t,.05*g,.3); n+=1; t+=W3
    t=a; i=0
    while t<b-.1: m,l=TUNE[i%len(TUNE)]; put(radio_,vibe(m,min(l*W3+.5,1.8)),t,.13*g,.2); t+=l*W3; i+=1
    i,j=int(b*SR),int(.012*SR); radio_[i-j:i]*=np.linspace(1,0,j)[:,None]; radio_[i:]=0 if b>TOTAL-1 else radio_[i:]*0
def dread(t,d,g=1.,ns=(29,36,41)): [put(mu,organ(m,d),t,.050*g,p) for m,p in zip(ns,(0,-.3,.3))]; rumble(t,d,.05*g,.3,.5)
def rise(t,d=1.1,pan=0.,g=1.):
    """a lift, with its music"""
    for i,(m,q) in enumerate(((72,0),(76,.16),(79,.32),(77,.55),(74,.70),(76,.86))): put(lift_,vibe(m,.5),t+q*d,.085*g,pan)
    [put(lift_,pluck(m,.3),t+q*d,.10*g,pan) for m,q in((48,0),(55,.5))]; x=X(d); put(fx,fade(filt(sum(np.sin(2*np.pi*(58+6*np.minimum(1,x*2))*k*x)/k for k in(1,2,3)),40,400),.1,.12),t,.06*g,pan); ding(t+d,.20*g,1568,pan); ding(t+d+.004,.10*g,1976,pan)
def opens(t,pan=0.,g=1.): x=X(.5); put(fx,fade(np.sin(2*np.pi*np.cumsum(420*np.exp(-x*5)+60)/SR)*np.exp(-x*4.5)+.15*nz(noise(.5,80,900))*np.exp(-x*6),.004,.1),t,.42*g,pan)
def down(t,pan=0.,g=1.): x=X(.55); put(fx,fade(np.sin(2*np.pi*np.cumsum(900*np.exp(-x*4.4)+90)/SR)*np.exp(-x*3.4),.004,.12),t,.13*g,pan); swoosh(t,.4,.16*g,pan)
def closes(t,pan=0.,g=1.): pop(t,.30*g,pan,190)
def crunch(t,g=.5,pan=0.):
    for q in np.sort(rng.uniform(0,.17,9)): x=X(.03); put(fx,fade(nz(noise(.03,1400,8000))*np.exp(-x*130),.0005,.01),t+q,g*rng.uniform(.4,1.),pan)
def sec(t,g=.45): tick(t,g,1500); tick(t+.012,g*.5,900)
def hoof(t,g=.18,pan=-.4): tick(t,g,620,pan); tick(t+.07,g*.7,540,pan)
def bees(t,d,g=.010,pan=0.): x=X(d); put(fx,fade(filt(sum(2*((f*x+.02*np.sin(2*np.pi*3*x+i))%1)-1 for i,f in enumerate((182,197,221))),150,1500)*(.6+.4*np.sin(2*np.pi*.8*x)),.2,.2),t,g,pan)
# ---- 1
radio(0,S1('Somebody minds',.55)); air(0,TOTAL-4,90,420,.012); bees(0,2.6,.010,-.3); hoof(1.9); hoof(2.3)
crunch(S1('Please wait your turn',1.2),.30,.3); cloth(S1("I'd like that one",.9),.3,.12)
a=S1('Somebody minds'); dread(a+.55,3.4,1.1); [wet(a+t,.4,.12,14,-.2) for t in(.7,1.2,1.8)]; x=X(1.6); put(fx,fade(nz(noise(1.6,60,700))*(x/1.6)**2,.2,.1),a+1.0,.10)
a=S1('We do not point'); swoosh(a+.45,.3,.22,-.2); sting(a+.80,.6,(29,41,48,53,56,60),1.6); a=S1('Three seconds'); dread(a,2.2,.8); cloth(a+.05,.25,.1)
a=S1('Down'); opens(a+.35,-.1); down(a+.88,-.1); swoosh(a+1.45,.3,.16,-.1); closes(a+1.98,-.1); sec(S1('One',.55),.9)
# ---- 2: nothing, for ever
a=S1('The shadow dimension'); D_=S1('Two, three')-a; x=X(D_); put(mu,fade(np.sin(2*np.pi*43.6*x)*(.8+.2*np.sin(2*np.pi*.13*x))+.4*np.sin(2*np.pi*65.6*x+1),.3,.02),a,.085); air(a,D_,180,520,.020,.11,.4); creak(a+1.5,.35,.12,.1,40,52)
a=S1('200 years later'); [tick(a+.35+.26*i,.13,2700+90*(i%3),.3) for i in range(10)]; [note(a+.55+.5*i,m,.040,.0,2.2) for i,m in enumerate((72,71,67))]
a=S1('Still the first second'); [note(a+.7+.55*i,m,.045,(-.2,.2)[i%2],2.) for i,m in enumerate((64,67,72,71))]; creak(a+2.1,.3,.10,.2,44,50)
a=S1('Two, three'); sec(a+.30,.9); sec(a+1.05,.9); ding(a+1.10,.22,1568); ding(a+1.104,.12,1976)
a=S1('Welcome back'); rise(a+.1,1.15,-.05); closes(a+1.62); a=S1('I named the chair'); air(a,5.,200,480,.018); bees(S1("What'd you name it?"),2.,.012); a=S1('Chair'); x=X(3.2); put(mu,fade(np.sin(2*np.pi*43.6*x)+.4*np.sin(2*np.pi*65.6*x),.6,.2),a,.06)
# ---- 3
radio(S1("He'll be fine",.1),S1('We do not lean',.55),.8); a=S1('We do not lean'); swoosh(a+.35,.35,.2,.4); dread(a+.55,2.0,.9)
a=S1('Everybody waits'); opens(a+.05); down(a+.47); closes(a+1.25); [crunch(a+t,.55,-.2) for t in(1.25,2.15,3.05)]; [sec(a+t-.0,.18) for t in(1.6,2.5,3.4)]; opens(a+3.55,0,.5); rise(a+3.75,1.1)
a=S1('He goes on leaning'); cloth(a+.40,.25,.08,.2)       # and then nothing at all: he is a mime, he does not even land
def quick(n,pan,op,fa,cl): a=S1(n); [put(mu,pluck(m,.35),a+.02+.13*i,.16) for i,m in enumerate((41,44,48))]; opens(a+op,pan,.9); down(a+fa,pan); 
quick('No crumbs',0,1.3,1.64,0); crunch(S1('No crumbs',.15),.7); quick('Too loud',.1,1.1,1.44,0); quick('No staring',.2,1.75,2.04,0); a=S1('No staring'); wet(a+1.74,.3,.35,20,.2)
a=S1('Ding, ding, ding'); [rise(a+.05+.55*i,.95,p,.75) for i,p in enumerate((-.4,.0,.4))]
a=S1('Nothing'); air(a,2.6,200,480,.015); wet(a+1.55,.18,.10,12,.4)
a=S1('Single file'); [wet(a+.2+.5*i,.4,.06,9,.3-.12*i) for i in range(6)]; [put(mu,pluck(m,.5),a+.1+.40*i,.15,-.1) for i,m in enumerate((41,48,44,48,41,48,44,46))]; hoof(a+1.2,.16,-.6); hoof(a+1.7,.16,-.6)
# ---- 4
def pouring(t,d,g=.07): x=X(d); put(fx,fade(filt(noise(d,500,3400)*(.7+.3*np.sin(2*np.pi*11*x)),500,3400)+.5*band(rng.normal(size=len(x)),900,160)*6*(.5+.5*np.sin(2*np.pi*17*x)),.04,.06),t,g,.2)
a=S1('No elbows'); pouring(a,2.5,.05); dread(a+.3,2.2,.7); a=S1('The coffee stays'); opens(a+.05,0,.9); down(a+.47); closes(a+1.3); pouring(a,4.4,.085); [sec(a+t,.65) for t in(1.3,2.2,3.1)]; rise(a+3.35,.9); tick(a+4.45,.25,1800,.2); hoof(a+2.6,.14)
a=S1('Did it work?'); [put(mu,pluck(m,.6),a+.75+.16*i,.13) for i,m in enumerate((53,52,51))]; bees(S1('I work doubles'),2.4,.012,-.1); radio(S1('I work doubles',.2),S1('It wears off',.70),.55)
# ---- 5
a=S1('It wears off'); pop(a+.72,.65,.1,300); ding(a+.76,.16,2093,.1); [tick(a+.80+.03*i,.12,2400,.1) for i in range(9)]
a=S1('Who was next'); creak(a+.45,1.2,.16,-.4,24,40); dread(a+.4,2.4,.6); hoof(a+1.9,.10,-.6)
a=S1('I cut in line'); x=X(3.3); put(mu,fade(sum(np.sin(2*np.pi*f*x*(1+.004*x)) for f in(311,329.6,466))*(x/3.3)**.7,.5,.03),a+.3,.028); [thump(a+.5+.62*i+.0,.35) or thump(a+.68+.62*i,.22) for i in range(4)]
a=S1('The rules are the rules'); creak(a+.45,1.5,.20,.0,30,58); dread(a,4.6,.6)
a=S1('Three seconds, for the goat'); opens(a+.1); down(a+.47); tick(a+1.12,.2,3000); closes(a+1.36); [sec(a+t,.7) for t in(1.3,2.3,3.3)]; [hoof(a+t,.2,-.3) for t in(1.4,1.65)]; wet(a+2.42,.55,.45,14,-.2); [wet(a+2.95+.42*i,.22,.20,16,-.2) for i in range(4)]; ding(a+3.36,.2,1568); ding(a+3.364,.1,1976)
def beach(a,b,g=1.):
    P=[(72,0),(76,.5),(79,1.),(76,1.5),(81,2.),(79,2.5),(76,3.),(74,3.5),(72,4),(74,4.5),(76,5.),(79,5.5),(77,6.),(74,6.5),(71,7.),(74,7.5)]; q=.21; t=a; i=0
    while t<b: m,_=P[i%16]; put(drum_,steel(m),t,.17*g,.2); i%4==0 and put(drum_,pluck((48,53,43,48)[(i//4)%4],.5),t,.30*g); i%2 and put(drum_,BRSH,t,.05*g,-.3); i+=1; t+=q
    i=int(b*SR); k=int(.02*SR); drum_[i-k:i]*=np.linspace(1,0,k)[:,None]; drum_[i:]=0
a=S1('The back of the line'); opens(a+.02,.2,.6); ding(a+1.25,.2,1568,.2); beach(a+.1,S1('Too short',1.55),1.); x=X(5.); put(fx,fade(nz(noise(5.,200,2600))*(.35+.65*np.sin(2*np.pi*.22*x)**2),.5,.4),a+.2,.05,.2)
a=S1('How was it?'); [wet(a+.1+.45*i,.22,.12,16,-.4) for i in range(4)]
a=S1('Too short'); x=X(1.0); put(fx,fade(nz(noise(1.0,300,2600))*(.35+.65*(np.sin(2*np.pi*17*x)>0))*np.clip(x*3,0,1),.02,.05),a+.25,.13,.1)
a=S1('Time Out'); x=X(3.0); put(mu,fade(np.sin(2*np.pi*43.6*x)+.4*np.sin(2*np.pi*65.6*x),.05,.6),a,.05); sec(a+.35,.6); [put(mu,steel(m,1.4),a+.7+.22*i,.13) for i,m in enumerate((72,76,79))]; 
voices(gain=dict(n_name=1.05,v_three=1.,v_three2=1.),pan=dict(v_short=.05))
r=radio_.mean(1); r=filt(np.tanh(filt(r,260,3800)*1.6),240,4200); radio2=np.stack([r,.9*r],1); lf=filt(lift_.mean(1),300,3600); lift2=np.stack([lf*.9,lf],1)
mu+=drum_*.9; master(sys.argv[1],radio2*.62+lift2*1.6,bus(),quiet=((S1('He goes on leaning',.95),S1('No crumbs',.0)),))
