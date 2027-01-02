# A REGULAR GUY: a cheap, sunny, local-business jingle. It stops dead for the bolts, it is sucked into his nose, and at the end it goes down the drain with him.
BT=60/152
def clang(t,g=.6,p=0.,f=310,d=1.1): x=ar(d); put(pt,fade(sum(np.sin(2*pi*f*r*x+i)*np.exp(-x*(4+2.2*i))/(1+.5*i) for i,r in enumerate((1,1.51,2.27,2.93,4.1,5.43)))*.5+bp(nz(len(x)),300,4000)*np.exp(-x*60),.0005,.1),t,g,p)
def bolt(t,g=.5,p=.3,k=0):
    x=ar(.16)
    for o,q,f in((-.05,.45,1700),(0,1.,820+60*k)): put(pt,fade(bp(nz(len(x)),500,5000)*np.exp(-x*90)+.5*np.sin(2*pi*f*x)*np.exp(-x*40)+.5*np.sin(2*pi*f*2.7*x)*np.exp(-x*60)+.6*sweep(90+120*np.exp(-x*50))*np.exp(-x*30),.0005,.03),t+o,g*q,p)
def crunch(t,g=.6,p=0.,n=9):
    """a pickle between the teeth: one big snap, then crackle and wet"""
    x=ar(.10); put(pt,fade(np.tanh(2*bp(nz(len(x)),900,6500)*np.exp(-x*45))+.7*sweep(160+240*np.exp(-x*60))*np.exp(-x*32),.0004,.02),t,g,p)
    for k in range(n): x=ar(rng.uniform(.012,.03)); put(pt,fade(bp(nz(len(x)),rng.uniform(900,1800),rng.uniform(3500,8000))*np.exp(-x*130),.0004,.004),t+rng.uniform(.01,.15),g*rng.uniform(.3,.9),p)
    wet(pt,t+.04,g*.22,3,p,1.3,.03)
def chew(t,g=.28,p=0.): crunch(t,g,p,4)
def bubble(t,g=.14,p=0.,lo=220,hi=620): x=ar(.10); put(pt,fade(sweep(rng.uniform(lo,hi)*(1+1.5*x/.10))*np.sin(pi*x/.10),.01,.02),t,g,p)
def gurgle(t,d,g=.16,p=-.1):
    k=t
    while k<t+d: bubble(k,g*rng.uniform(.5,1.1),p); k+=rng.uniform(.03,.08)
def splash(t,g=.5,p=-.1,d=.9): x=ar(d); put(pt,fade(bp(nz(len(x)),400,7500)*np.exp(-x*6)*(1-np.exp(-x*60))+.6*sweep(70+150*np.exp(-x*14))*np.exp(-x*9),.003,.2),t,g,p); [bubble(t+.25+rng.uniform(0,.6),.07,rng.uniform(-.5,.4),600,1500) for k in range(9)]
def sniff(t,d,g=.5,grow=1.):
    """breathing in: air through two nostrils, getting narrower and louder"""
    x=ar(d); u=x/d; a=nz(len(x)); y=bp(a,600,2400)*(1-.5*u)+bp(a,1800,6500)*(.35+.9*u); put(pt,fade(y*(u**grow)*(.85+.15*np.sin(2*pi*23*x)),.03,.02),t,g)
def squeak(t,d=.10,f=900,to=1500,g=.14,p=0.): x=ar(d); put(pt,fade(np.tanh(1.5*sweep(f+(to-f)*(x/d))),.006,.02),t,g,p)
def rattle(t,g=.2,p=0.): x=ar(.06); put(pt,fade(bp(nz(len(x)),1800,8000)*np.exp(-x*50)+.4*np.sin(2*pi*2400*x)*np.exp(-x*60),.001,.01),t,g,p)
# ---- 1 the lid, the man
clang(T(1,.10),.75,-.1); whoosh(pt,T(1,.12),.45,.34,-.2,True); [whoosh(fx,T(1,.25+.17*k),.15,.12,-.3-.1*k) for k in range(4)]; clang(T(1,1.16),.42,-.6,240,1.0); [clang(T(1,1.30+o),.12*(1-.25*k),-.6,260,.25) for k,o in enumerate((0,.10,.17,.22))]; whoosh(pt,T(1,1.42),.25,.16,0,True)
whoosh(pt,T(2,0),.22,.26,0,True)
# 3 the door
squeak(T(3,2.12),.10,700,1000,.05,.1); [step_(pt,T(3,2.08+.10*k),.20,.1) for k in range(4)]; whoosh(pt,T(3,2.62),.3,.30,0,True); SLAM=T(3,2.98); thud(pt,SLAM,1.35,62); slap(pt,SLAM,.75); rattle(SLAM+.06,.25)
# 4 five bolts, the sink
for k,t in enumerate((.18,.40,.62,.84,1.06)): bolt(T(4,t),.62,.35,k)
gurgle(T(4,1.14),.46,.26); splash(T(4,1.56),.85); [slap(pt,T(4,2.10+o),.20,-.1) for o in(0,.05)]
# 5
thud(pt,T(5,.02),.35,90,-.4); rattle(T(5,.05),.14,-.5)
# 6, 7 one breath
sniff(T(6,1.36),.42,.55,.8); SN0=T(7,0.); sniff(SN0,1.76,1.0,.35); x=ar(1.8); put(fx,fade(bp(nz(len(x)),60,520)*np.sin(pi*np.minimum(1,x/1.75))**.5,.05,.05),SN0,.9)
[flop(T(7,.22+.065*k),.20*(.6+.4*(k%2)),(-.15,.1)[k%2]) for k in range(22)]; squeak(T(7,.20),.16,500,900,.09,-.5); thud(pt,T(7,.46),.30,100,-.5); [squeak(T(7,.40+.21*k),.07,1100+150*(k%2),1300,.030,.35) for k in range(6)]; [rattle(T(7,.35+.13*k),.07,-.55) for k in range(10)]
whoosh(pt,T(7,.95),.55,.34,-.1,True); slap(pt,T(7,1.50),.55,.2); ding(T(7,1.50),1760,.10,.2,.35); thud(pt,T(7,1.94),.75,70,-.5); flop(T(7,1.86),.35,-.1); rattle(T(7,1.96),.25,-.5); rattle(T(7,2.06),.12,-.5)
# 8 your pickles
EAT=[.10+.29*i+.44 for i in range(6)]
[ (crunch(T(8,t),1.0,.1*(-1)**i,10), bubble(T(8,t-.14),.10)) for i,t in enumerate(EAT)]; [chew(T(8,2.18+.17*k),.30) for k in range(2)]
# 9 gone
thud(pt,T(9,.15),.40,120); ding(T(9,.16),1976,.34,0,1.6)
# 10
[thud(pt,T(10,1.30+.35*k),.16,105) for k in range(2)]
# 11 a dollar
x=ar(.3); put(pt,fade(bp(nz(len(x)),2200,7500)*np.sin(2*pi*11*x)**2*np.exp(-x*6),.01,.05),T(11,1.97),.18,-.1); ding(T(11,2.16),2350,.10,0,.5)
# 12 the lid, the shake, the pickle
squeak(T(12,.02),.06,1300,1700,.05); [rattle(T(12,.98+.0925*k),.34 if k%2 else .24,(-.12,.12)[k%2]) for k in range(9)]; [wet(pt,T(12,1.45+.0925*k),.22,2,0,1.1,.02) for k in range(4)]; ding(T(12,1.90),2637,.16,0,.7); ding(T(12,1.96),3136,.12,0,.7)
squeak(T(12,2.15),.07,1000,1900,.06,.2); x=ar(.10); put(pt,fade(sweep(420+700*np.exp(-x*60))*np.exp(-x*42),.0006,.03),T(12,2.20),.34,.2); whoosh(pt,T(12,2.50),.28,.16,-.1,True); crunch(T(12,3.12),1.25,0,13); chew(T(12,3.36),.30)
# 13 round and round and down
SP=ar(2.55); u=SP/2.55; put(fx,fade(bp(nz(len(SP)),300,2600)*(.55+.45*np.sin(2*pi*np.cumsum(.8+4.5*u**2)/SR))*(.25+.75*u),.1,.1),T(13,.0),.42,-.1); gurgle(T(13,1.9),.55,.20); x=ar(.5); put(pt,fade(np.tanh(1.6*sweep(260*np.exp(-x*3.0)+40)*(.6+.4*np.sin(2*pi*(14+26*x)*x)))*np.sin(pi*x/.5)**.6,.01,.08),T(13,2.50),.42)
x=ar(.26); put(pt,fade(sweep(190+500*(x/.26)**3)*np.sin(pi*x/.26),.01,.02),T(13,2.96),.26)
squeak(T(13,3.14),.12,500,1100,.07); PLUG=T(13,3.90); thud(pt,PLUG,.5,120); x=ar(.12); put(pt,fade(sweep(900*np.exp(-x*22)+180)*np.exp(-x*22),.0006,.03),PLUG,.75); ding(PLUG+.01,2900,.05,0,.3)
# ---- the jingle
CH=[(36,(60,64,67)),(33,(60,64,69)),(41,(60,65,69)),(43,(59,62,67))]
MEL=[(0,76),(.5,76),(1,79),(2,76),(3,72),(4,74),(4.5,76),(5,74),(6,69),(8,72),(8.5,72),(9,77),(10,76),(11,74),(12,74),(13,71),(13.5,72),(14,74)]
def jingle(a,b,g=1.,mel=True,bar0=0):
    k=0
    while a+k*BT<b-.05:
        t=a+k*BT; r,c=CH[((k//4)+bar0)%4]; L=min(BT*.9,b-t); bass(t,L,r if k%2==0 else r+7,.26*g)
        if k%2==0: kick_(t,.28*g)
        else: clap(t,.10*g)
        for o in(0,.5,.75):
            if t+o*BT<b-.04: [pluck(t+o*BT+.006*i,min(.20,b-t-o*BT),m+12,(.050 if o==0 else .035)*g,.25,.7) for i,m in enumerate(c)]
        if t+BT/2<b: hat(t+BT/2,.05*g)
        k+=1
    if mel:
        for bar in range(4):
            for o,m in MEL:
                t=a+(bar*16+o-4*bar0)*BT
                if a-.01<=t<b-.05: box(t,m+12,.050*g,-.15); 
def endsting(t): 
    for o,d,c,b_ in((0,.2,(60,65,69),41),(.5*BT,.2,(59,62,67),43),(1.5*BT,.9,(60,64,67,72),36)): [box(t+o,m+12,.06,(m-66)*.05) for m in c]; bass(t+o,.7 if d>.5 else .2,b_,.30); kick_(t+o,.30)
J1=T(1,.30); STOP1=SLAM; jingle(J1,STOP1)
jingle(T(5,.06),T(6,1.34),.8,True,1)
x=ar(.42); put(mu,fade(np.tanh(1.5*sum(sweep(hz(79)*2**(2.2*(x/.42)**1.6)*h)/h for h in(1,2,3)))*(1-.6*x/.42),.004,.05),T(6,1.36),.045)      # the jingle goes up his nose
[pluck(T(9,.45+.42*k),.9,m,.085,-.1,.2) for k,m in enumerate((60,56,55))]; bass(T(9,1.70),1.3,36,.16)      # a small sad guitar for the empty jar
endsting(T(10,1.18)-.0)
jingle(T(11,.0),T(12,2.10),.8,True,0)
# the last time round it goes with him: slower, lower, under
x=ar(2.3); q=np.clip((x-.7)/1.6,0,1); f=2**(-1.9*q**1.8); w=1-.9*q**2; seq=[72,76,79,84,79,76]; ph=np.cumsum(1/(BT*.5)*2**(-.6*q))/SR; n_=ph.astype(int); note=hz(np.array(seq)[n_%6]); en=np.exp(-5*(ph-n_)*BT); put(mu,fade((sweep(note*f)+.3*sweep(note*2*f))*en*w,.01,.1),T(13,.02),.085)
STINGS=[('lid',T(1,.1),T(1,.3)),('slam',SLAM,SLAM+.2),('bolt 3',T(4,.62),T(4,.75)),('splash',T(4,1.56),T(4,1.9)),('sniff',T(7,.3),T(7,1.6)),('crunch 3',T(8,EAT[2]),T(8,EAT[2]+.15)),('ding',T(9,.16),T(9,.25)),('shake',T(12,1.2),T(12,1.7)),('last crunch',T(12,3.12),T(12,3.3)),('glug',T(13,2.5),T(13,2.9)),('plug',PLUG,PLUG+.12),('end',T(13,4.1),T(13,4.4))]
