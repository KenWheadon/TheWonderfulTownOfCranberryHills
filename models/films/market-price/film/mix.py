"""mix.py OUT.wav : MARKET PRICE soundtrack. Voices from vo/, everything else is played in sound.py."""
import sys; from sound import *; import sound as Z
L=lambda s:next(x['s'] for x in SHOTS if x['id']==s)
voices(gain=dict(n1=1.0,k1=1.35,k2=1.3,k3=1.2,j1=1.25,s9=1.25,v3=1.3,v4=1.25,e1=1.1,n4=.85,n3=.95,s12=.85,t2=.9),pan=dict(g1=-.3,w1=.3,g2=-.3,w2=.3,d1=.1,d2=.25,s2=-.15,k1=.1,k2=.15,j1=-.15,k3=.15,j2=-.15,n2=.1,s13=0,s11=-.05),through=dict(n1=mega,s11=lambda v:cavern(v,.35)))
def horde(a,d,g=.04): fire(a,d,g*2.2); siren(a+.2,d*.95,g*.45,-.5); d>2.2 and siren(a+1.1,d-1.1,g*.35,.5,.8)
def spagh(t,g=.5,pan=0.): wet(t+.05,.75,g,26,pan); thump(t+.62,.45); wet(t+.60,.3,g*.7,18,pan)
# ---- a different city
a,d=S('S01','S08'); air(a,d,40,420,.06); fire(a,d,.085); siren(a+.3,5.,.030,-.5); siren(a+6.5,5.,.022,.6,.8); siren(a+15.,6.,.018,-.6); alarm(a+2.4,2.2,.016,.5); alarm(a+12.2,1.8,.012,-.6,2700); crowd(a,a+d,.020,far,.3); [explode(a+t,g) for t,g in((.25,.22),(7.6,.12),(17.3,.10))]
[step(T('S01',.05+.50*k),.17,-.1) for k in range(9)]; [step(T('S01',.25*k),.10,.4-.045*k) for k in range(18)]; [step(T('S01',.12+.25*k),.08,-.4+.045*k) for k in range(18)]; [tick(T('S01',.4+.31*k),.05,2300+300*(k%4),.3) for k in range(12)]
[cloth(T(s,t),.3,.2,p) for s,t,p in(('S02',.1,-.3),('S02',1.0,.3),('S03',.4,-.3),('S03',1.4,.3),('S06',.1,.1))]; [step(T('S03',2.3+.2*k),.09,0) for k in range(3)]; tick(T('S04',2.3),.25,1200); swoosh(T('S04',2.2),.4,.2); ding(T('S04',2.62),.16,2093)
swoosh(T('S06',1.35),.5,.5); cloth(T('S06',1.4),.7,.3); [tick(T('S06',1.75+.05*k),.05,2600+130*k,-.3+.1*k) for k in range(7)]; tick(T('S08',.35),.14,1900,.1); pop(T('S08',.3),.10,0,300)
# ---- the chief
a,d=S('S09','S22'); air(a,d,60,500,.035,.1); thump(T('S09',1.4),.45); tick(T('S09',1.4),.25,700); swoosh(T('S10',1.65),.35,.14); [tick(T('S10',t),.16,1500,-.2) for t in(.35,2.35)]; [tick(a+.5+k,.018,3300,-.2) for k in range(int(d)-1)]; siren(a,d,.007,.6); creak(T('S22',3.1),.7,.20,.1,20,34)
# ---- the square
crowd(T('S23',0),E('S23'),.24); crowd(T('S24',0),E('S27'),.125,None,.03); crowd(T('S28',0),E('S28'),.115,mid,.05); crowd(T('S29',0),E('S29'),.085,mid,.3); a,d=S('S23','S29'); fire(a,d,.05); siren(a+3,6.,.018,-.4)
[cloth(T('S24',t),.2,.14,p) for t,p in((.4,.3),(1.2,-.3),(2.2,.3))]; [step(T('S28',.23*k),.09,-.4+.06*k) for k in range(14)]; swoosh(T('S24',.1),.25,.2)
a,d=S('S30','S35'); fire(a,d-1.2,.035); siren(a+.4,8.,.009,-.6); air(a,d-1.2,40,300,.045); x=X(d-1.6); put(fx,fade(np.sin(2*np.pi*100*x)*.6+.4*np.sin(2*np.pi*200*x)+.15*nz(noise(d-1.6,3000,9000)),.3,.05),a+.1,.018)      # the amplifiers hum
[step(T('S30',.05+.35*k),.14,-.3) for k in range(2)]; [tick(T('S33',t),g,f) for t,g,f in((.62,.5,1500),(1.47,.5,1300),(2.02,.7,900))]; creak(T('S33',1.35),.5,.14,0,16,30); x=X(1.0); put(fx,fade(np.sin(2*np.pi*np.cumsum(80+90*x)/SR)*x,.05,.05),T('S33',2.05),.20)
cloth(T('S34',.15),.6,.16); x=X(.9); put(fx,fade(np.sin(2*np.pi*(2350*x+30*np.sin(2*np.pi*3*x)))*x**1.5,.05,.02),T('S34',3.3),.05); click(T('S35',.06),.7)
# ---- the loudest bang there is
t=T('S35',.35)
bang(t,1.7); explode(t+.02,1.1); boomth(t,1.2); boomth(t+.25,1.); rumble(t,3.6,.75,.02,2.4)
for i,(dt,g) in enumerate(((.55,.55),(1.05,.36),(1.7,.24),(2.6,.15),(3.7,.09))): explode(t+dt,g); boomth(t+dt,g*.8)
a=T('S35',.42); x=X(2.4); put(fx,fade(np.sin(2*np.pi*3150*x)*np.exp(-x*1.6),.05,.4),a,.045)
for s,q,p in(('S36',.55,-.35),('S36',.60,.35),('S36',.80,.05),('S37',.42,-.2),('S37',.52,.2)): spagh(T(s,q),.55,p)
tick(T('S36',1.35),.25,1000,-.3); explode(T('S38',.45),.75); rumble(T('S38',.4),2.6,.45,.05,1.6); [put(fx,fade(nz(noise(.5,200,2400))*np.exp(-X(.5)*6),.03,.2),T('S38',.8+.13*k),.16*.93**k,-.6+.12*(k%10)) for k in range(14)]
siren(T('S38',0),1.0,.02,.4); x=X(.9); f=760*2**(-2.2*x/.9); put(fx,fade(np.sin(2*np.pi*np.cumsum(f)/SR),.02,.2),T('S38',1.0),.045,.4)          # the siren gives up
def rain(a,d,g=1.,r=9):
    air(a,d,1200,7000,.012*g,.13,.6)
    for k in range(int(d*r)): q=a+rng.uniform(0,d-.2); x=X(.10); put(fx,fade(nz(noise(.10,250,2600))*np.exp(-x*60),.001,.03),q,rng.uniform(.02,.075)*g,rng.uniform(-.8,.8))
rain(T('S38',2.),2.6,.7); rain(T('S39',0),L('S39')+L('S40')+L('S41'),1.)
# ---- morning
a,d=S('S42','S43'); birds(a+.2,d-.4,.06); rain(a,L('S42'),.5,4); wet(T('S43',1.0),.95,.5,30,.15); pop(T('S43',1.93),.35,.15,300)
a,d=S('S44','S46'); air(a,d,60,500,.030,.1); birds(a,d,.018); [tick(a+.5+k,.018,3300,-.2) for k in range(int(d)-1)]; cloth(T('S44',.1),.5,.10,-.2); 
# ---- the quartet
trem(T('S01',.0),1.2,(43,50,54,60),.06); noir(T('S01',.9),E('S01')-T('S01',.9),1.05,0,1.1); noir(T('S02',0),E('S03')-T('S02',0),.75,8,.8); hush(T('S04',0)); pad(T('S04',.2),2.3,(36,51,55,60),.06); hush(T('S04',2.6)); sting(T('S04',2.62),.9,(36,43,50,54,59),1.2); hush(T('S05',0)); [low(T('S05',q),m,.32) for q,m in((.1,36),(1.9,39))]
hush(T('S06',0)); [low(T('S06',q),m,.32) for q,m in((.05,41),(.7,42))]; hush(T('S06',1.33)); [note(T('S06',1.45+.06*k),m,.08,-.3+.08*k) for k,m in enumerate((60,63,67,70,74,79,82))]; pad(T('S06',1.6),2.4,(41,56,60,63,67),.055); hush(T('S07',0)); [low(T('S07',q),m,.30) for q,m in((.05,36),(1.45,39),(3.7,41))]; hush(T('S08',0)); low(T('S08',.3),43,.3); [note(T('S08',2.85+.12*k),m,.07) for k,m in enumerate((72,75,79))]
hush(T('S09',0)); sting(T('S09',.02),.9,(36,43,51,55,58,62),.6); hush(T('S10',0)); [low(T('S10',q),m,.30) for q,m in((.1,36),(1.9,39))]; [note(T('S10',2.0+.09*k),m,.05,-.2) for k,m in enumerate((60,60,60,60,63,67,72,79))]; hush(T('S11',0)); low(T('S11',2.2),36,.3); hush(T('S12',0)); pad(T('S12',.1),4.7,(36,51,55,58),.045)
hush(T('S13',0)); [low(T(s,.02),m,.32) for s,m in(('S13',36),('S14',37),('S15',38),('S16',39),('S17',40))]; [sting(T(s,.72),.42,n,.3) for s,n in(('S14',(37,49,52,55,59)),('S16',(39,51,54,57,61)))]; hush(T('S18',0)); pad(T('S18',1.5),1.8,(41,53,56,60),.05); hush(T('S19',0)); pad(T('S19',.0),3.1,(36,52,55,60,67),.075); put(mu,horn(76,1.4,74),T('S19',1.2),.13,.1); hush(T('S20',0)); hush(T('S21',0)); low(T('S21',.05),36,.3); [low(T('S22',q),m,.3) for q,m in((.05,39),(3.05,37),(3.95,36))]; hush(T('S23',0))
trem(T('S28',.2),4.6,(36,43,51,54,60),.075); put(mu,horn(67,1.4,63),T('S28',3.2),.15,.1); hush(T('S29',0)); [low(T('S29',q),m,.36) for q,m in((.8,36),(1.6,39),(2.7,41))]; sting(T('S29',3.55),.5,(36,48,52,55,59),.4); hush(T('S30',0))
[low(T('S31',q),m,.28) for q,m in((.1,36),(1.95,39))]; pad(T('S32',.2),3.6,(41,57,60,64,69),.055); [note(T('S32',q),m,.06) for q,m in((.3,76),(1.2,74),(2.9,72))]; hush(T('S33',0)); trem(T('S33',0),3.,(43,50,54,60),.06); trem(T('S34',0),4.15,(43,50,54,60,66,72),.085); hush(T('S35',0))
hush(T('S38',2.)); pad(T('S38',2.3),2.4,(48,55,60,64,71),.05); [note(T('S38',2.4+.3*k),m,.06,-.3+.1*k,2.4) for k,m in enumerate((84,83,79,76,72))]; [note(T('S39',.3+.55*k),m,.055,-.3+.09*k,2.6) for k,m in enumerate((79,76,74,72,71,67,64))]; pad(T('S39',.2),7.2,(41,57,60,64,67),.045); hush(T('S41',.55))
noir(T('S42',0),L('S42')-.05,1.1,0,1.2); hush(T('S43',0)); [low(T('S43',q),m,.3) for q,m in((.1,36),(2.1,39),(3.3,36))]; hush(T('S44',0)); pad(T('S44',.1),3.1,(36,51,55,60),.05); hush(T('S45',0)); hush(T('S46',0)); sting(T('S46',1.35),.6,(36,48,51,55,58),.4); hush(T('S47',0))
noir(T('S47',.0),4.05,1.25,0,1.2); sting(T('S47',4.10),1.4,(36,43,51,55,58,62,65),.9)
finish(sys.argv[1])
