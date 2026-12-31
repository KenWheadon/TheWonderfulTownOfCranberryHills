"""mix.py OUT.wav : the soundtrack of Time Out. Everything that is not a voice is played here, in code.
The diner has a radio. The radio stops when Vice Principal Void comes, and nothing plays in the shadow dimension but the dark. Everybody who comes back comes up like a lift, with a bar of lift music and a ding. When Vice Principal Void is alone with the pie, a very small music box plays the tune from the radio, until somebody might notice. After its holiday there is a steel drum."""
from master import *; from shots import ID, IN
radio_,lift_,drum_,box_=bus(),bus(),bus(),bus(); S1=lambda n,t=None:START[ID[n]]-IN[ID[n]]+(0 if t is None else t); L1=lambda n:next(s['s'] for s in SHOTS if s['name']==n)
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
def crush(t,g=1.,pan=0.): crunch(t,g,pan); crunch(t+.06,g*.8,pan); thump(t+.01,.22*g); x=X(.10); put(fx,fade(nz(noise(.10,900,6000))*np.exp(-x*32),.0005,.02),t,.5*g,pan)
def pietune(a,b,g=1.):
    """it loves that pie. Stops dead"""
    t=a; i=0
    while t<b-.05:
        m,l=TUNE[i%len(TUNE)]; x=X(1.2); f=hz(m+12); put(box_,fade((np.sin(2*np.pi*f*x)+.35*np.sin(2*np.pi*f*3.01*x)*np.exp(-x*9))*np.exp(-x*4.5),.001,.05),t,.075*g,.1); put(box_,pluck(CH3[(i//2)%4][1]+12,.4),t,.05*g,-.1); t+=l*.27; i+=1
    k=int(b*SR); j=int(.006*SR); box_[k-j:k]*=np.linspace(1,0,j)[:,None]; box_[k:]=0
def sniff(t,d,g=.2,pan=-.1): x=X(d); y=noise(d,700,3800)*(x/d)**1.6; put(fx,fade(filt(y,700,3800),.08,.03),t,g,pan); x=X(.12)
def steps(t0,t1,p0,p1,g=.12,every=.60,f=340):
    n=0; t=t0
    while t<t1: u=(t-t0)/(t1-t0); tick(t,g*(1-.5*u),f+30*(n%2),p0+(p1-p0)*u); thump(t,g*.8*(1-.5*u)); t+=every; n+=1
def drip(t,g=.25,pan=0.): x=X(.09); put(fx,fade(np.sin(2*np.pi*np.cumsum(700+1500*(x/.09)**2)/SR)*np.exp(-x*32),.001,.02),t,g,pan)
def lump(t,g=.3,pan=0.,f=300): tick(t,g,f,pan); thump(t,g*.5); [tick(t+q,g*k,f*1.1,pan) for q,k in((.13,.4),(.21,.2))]
def cough(t,g=.3,pan=.05):
    for q,k,f in((0,1.,210),(.24,1.25,180)): x=X(.20); put(fx,fade((nz(noise(.20,260,2400))*1.1+.6*np.tanh(3*np.sin(2*np.pi*np.cumsum(f*np.exp(-x*2.2))/SR)))*np.exp(-x*15),.004,.05),t+q,g*k,pan)
# ---- 1
radio(0,S1('Somebody minds',.55)); air(0,TOTAL-4,90,420,.012); bees(0,2.2,.010,-.3)
crush(S1('Please wait your turn',1.2),.35,.3); hoof(S1('Please wait your turn',1.9),.12,.6); cloth(S1("I'd like that one",.9),.3,.12)
a=S1('Somebody minds'); dread(a+.55,3.4,1.1); [wet(a+t,.4,.12,14,-.2) for t in(.7,1.2,1.8)]; x=X(1.6); put(fx,fade(nz(noise(1.6,60,700))*(x/1.6)**2,.2,.1),a+1.0,.10)
a=S1('We do not point'); swoosh(a+.45,.3,.22,-.2); sting(a+.80,.6,(29,41,48,53,56,60),1.6); a=S1('Three seconds'); dread(a,2.2,.8); cloth(a+.05,.25,.1)
a=S1('Down'); opens(a+.35,-.1); down(a+.88,-.1); swoosh(a+1.45,.3,.16,-.1); closes(a+1.98,-.1); sec(S1('One',.55),.9)
# ---- 2: nothing, for ever
a=S1('The shadow dimension'); D_=S1('Two, three')-a; x=X(D_); put(mu,fade(np.sin(2*np.pi*43.6*x)*(.8+.2*np.sin(2*np.pi*.13*x))+.4*np.sin(2*np.pi*65.6*x+1),.3,.02),a,.085); air(a,D_,180,520,.020,.11,.4); creak(a+1.5,.35,.12,.1,40,52)
a=S1('200 years later'); [tick(a+.35+.26*i,.13,2700+90*(i%3),.3) for i in range(10)]; [note(a+.55+.5*i,m,.040,.0,2.2) for i,m in enumerate((72,71,67))]
a=S1('Still the first second'); [note(a+.7+.55*i,m,.045,(-.2,.2)[i%2],2.) for i,m in enumerate((64,67,72,71))]; creak(a+2.1,.3,.10,.2,44,50)
a=S1('Two, three'); sec(a+.30,.9); sec(a+1.05,.9); ding(a+1.10,.22,1568); ding(a+1.104,.12,1976)
a=S1('Welcome back'); rise(a+.1,1.15,-.05); closes(a+1.62); a=S1('Any pie?'); bees(a+.2,1.8,.012); a=S1('No time left'); x=X(3.4); put(mu,fade(np.sin(2*np.pi*43.6*x)+.4*np.sin(2*np.pi*65.6*x),.4,.4),a+.2,.05); [tick(a+.45+.5*i,.10*(1-.13*i),1500) for i in range(7)]
a=S1('One less'); steps(a+.35,a+1.9,.0,.9); pietune(a+1.45,a+2.5); tick(a+2.53,.12,1900,-.2); cloth(a+2.52,.15,.08)
# ---- 3
a=S1('Next'); crush(a+.80,1.25); x=X(.9); put(fx,fade(nz(noise(.9,600,5000))*np.exp(-x*6),.001,.2),a+.82,.05)
def quick(a,op,fa,cl,pan=0.): [put(mu,pluck(m,.35),a+op-.5+.13*i,.16) for i,m in enumerate((41,44,48))]; opens(a+op,pan,.9); down(a+fa,pan); closes(a+cl,pan)
a=S1('We do not crunch'); swoosh(a+.4,.3,.2,-.1); dread(a+.55,1.9,.8); crunch(a+2.05,.35,.1)
a=S1('Alone with it'); opens(a+.21,.1,.9); down(a+.37,.1); closes(a+1.0,.1); pietune(a+1.05,a+3.6,1.); sniff(a+1.8,.75,.16); sniff(a+2.75,.75,.24); [sec(a+t,.34) for t in(1.2,2.2,3.2)]; swoosh(a+3.62,.14,.12,-.2); ding(a+3.60,.2,1568,.1); ding(a+3.604,.1,1976,.1)
a=S1('Soggy'); [put(lift_,vibe(m,.5),a+.72+q,.085) for m,q in((77,0),(74,.12),(76,.24))]; cloth(a+1.2,.3,.08); wet(a+1.55,.25,.14,12,-.2); drip(a+2.35,.22,-.2); drip(a+3.08,.22,-.2)
a=S1('No crunch'); wet(a+.75,.75,.30,30); x=X(.7); put(fx,fade(filt(noise(.7,500,2600)*(.5+.5*np.sin(2*np.pi*(9+14*x)*x)),500,2600)*(x/.7),.05,.03),a+.85,.16); wet(a+1.72,.10,.10,8)
a=S1('Two less'); steps(a+.3,a+1.6,.1,.9,.09,.5,420); [drip(a+.5+.55*i,.10,.4+.2*i) for i in range(2)]; pietune(a+1.45,a+2.32,.8)
a=S1('We do not stare'); swoosh(a+.2,.3,.18,-.1); dread(a+.3,1.7,.8); wet(a+2.06,.3,.35,20,.2); quick(a,2.45,2.77,3.35,.1)
a=S1('Nobody is looking'); pietune(a+.45,a+3.08,1.1); [sec(a+t,.34) for t in(.9,1.95,3.0)]; creak(a+1.0,.9,.16,-.1,46,60); creak(a+2.1,.4,.14,-.1,50,62); swoosh(a+3.06,.16,.16,0); tick(a+3.2,.22,1300,-.1); ding(a+3.05,.2,1568,.1); ding(a+3.054,.1,1976,.1)
a=S1('I will be leaving now'); [put(lift_,vibe(m,.5),a+.92+q,.085) for m,q in((77,0),(74,.12),(76,.24))]; cough(a+1.62,.26); wet(a+2.02,.75,.55,34); [lump(a+2.42+.09*i,.16,(-.3,.2,.4,0,-.1)[i],(300,340,280)[i%3]) for i in range(5)]; tick(a+3.2,.16,700); lump(a+3.58,.34,.1,260)
a=S1('Not on the pie'); [wet(a+t,.25,.42,18,p) for t,p in((.45,.1),(.62,.3))]; [lump(a+t,.26,p,f) for t,p,f in((.60,.2,300),(.70,.4,330),(.75,0,280),(.95,-.2,310))]; swoosh(a+.50,.25,.26,-.3); put(mu,pluck(41,.6),a+.72,.2)
# ---- 4
a=S1('And then there is nobody'); steps(a+.2,a+1.2,.6,1.,.14,.62,260); [wet(a+1.3+.4*i,.4,.05,9,-.4+.05*i) for i in range(4)]; hoof(a+1.75,.12,.1); radio(a+1.3,S1("There's a line, hon",.70),.75)
a=S1('One pie, please'); tick(a+.42,.10,3400,-.2); ding(a+.44,.05,3100,-.2)
a=S1('Behind it'); creak(a+.40,.8,.16,.1,24,40); dread(a+.4,3.6,.5); creak(a+1.55,.5,.12,.1,30,44); hoof(a+2.5,.10,.1)
a=S1('A goat'); [wet(a+.35+.44*i,.20,.14,14) for i in range(3)]; hoof(a+1.75,.12)
a=S1('I cut in front of a goat'); x=X(3.3); put(mu,fade(sum(np.sin(2*np.pi*f*x*(1+.004*x)) for f in(311,329.6,466))*(x/3.3)**.7,.5,.03),a+.3,.028); [thump(a+.5+.62*i,.35) or thump(a+.68+.62*i,.22) for i in range(4)]
a=S1('The rules are the rules'); creak(a+.45,1.5,.20,.0,30,58); dread(a,4.4,.6)
a=S1('Down it goes'); opens(a+.21); down(a+.37); tick(a+1.02,.2,3000); closes(a+1.36); a=S1('Three seconds, for the goat'); [sec(a+t,.7) for t in(2.3,3.3)]; sec(a+1.6,.7); [hoof(a+t,.2,-.3) for t in(1.62,1.80)]; wet(a+2.42,.55,.45,14,-.2); [wet(a+2.95+.42*i,.22,.20,16,-.2) for i in range(3)]
# ---- 5
def beach(a,b,g=1.):
    P=[(72,0),(76,.5),(79,1.),(76,1.5),(81,2.),(79,2.5),(76,3.),(74,3.5),(72,4),(74,4.5),(76,5.),(79,5.5),(77,6.),(74,6.5),(71,7.),(74,7.5)]; q=.21; t=a; i=0
    while t<b: m,_=P[i%16]; put(drum_,steel(m),t,.17*g,.2); i%4==0 and put(drum_,pluck((48,53,43,48)[(i//4)%4],.5),t,.30*g); i%2 and put(drum_,BRSH,t,.05*g,-.3); i+=1; t+=q
    i=int(b*SR); k=int(.02*SR); drum_[i-k:i]*=np.linspace(1,0,k)[:,None]; drum_[i:]=0
a=S1('It waits its turn'); opens(a+.22,.2,.6); ding(a+1.25,.2,1568,.2); beach(a+.25,S1('Not long enough',1.55),1.); x=X(5.); put(fx,fade(nz(noise(5.,200,2600))*(.35+.65*np.sin(2*np.pi*.22*x)**2),.5,.4),a+.3,.05,.2)
a=S1('How was it?'); [wet(a+.2+.45*i,.22,.12,16,-.4) for i in range(3)]
a=S1('Not long enough'); x=X(1.0); put(fx,fade(nz(noise(1.0,300,2600))*(.35+.65*(np.sin(2*np.pi*17*x)>0))*np.clip(x*3,0,1),.02,.05),a+.35,.13,.1)
a=S1('Time Out'); x=X(3.0); put(mu,fade(np.sin(2*np.pi*43.6*x)+.4*np.sin(2*np.pi*65.6*x),.05,.6),a,.05); sec(a+.35,.6); [put(mu,steel(m,1.4),a+.7+.22*i,.13) for i,m in enumerate((72,76,79))]
voices(gain=dict(v_three=1.,v_three2=1.),pan=dict(v_long=.05))
r=radio_.mean(1); r=filt(np.tanh(filt(r,260,3800)*1.6),240,4200); radio2=np.stack([r,.9*r],1); lf=filt(lift_.mean(1),300,3600); lift2=np.stack([lf*.9,lf],1)
mu+=drum_*.9+box_; master(sys.argv[1],radio2*.62+lift2*1.6,bus(),quiet=((S1('No crunch',2.0),S1('Two less',.2)),))
