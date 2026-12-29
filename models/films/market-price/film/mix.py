"""mix.py OUT.wav : MARKET PRICE soundtrack. Voices from vo/, everything else is played in sound.py."""
import sys; from sound import *; import sound as Z
L=lambda s:next(x['s'] for x in SHOTS if x['id']==s)
voices(gain=dict(n1=1.0,k1=1.35,k2=1.3,k3=1.2,j1=1.25,s9=1.25,v3=1.3,v4=1.25,e1=1.1,n4=.85,n3=.95,s12=.85,t2=.9),pan=dict(g1=-.3,w1=.3,g2=-.3,w2=.3,d1=.1,d2=.25,s2=-.15,k1=.1,k2=.15,j1=-.15,k3=.15,n2=.1,s11=-.05),through=dict(n1=mega,s11=lambda v:cavern(v,.35)))
def horde(a,d,g=.04): fire(a,d,g*2.2); siren(a+.2,d*.95,g*.45,-.5); d>2.2 and siren(a+1.1,d-1.1,g*.35,.5,.8)
def spagh(t,g=.5,pan=0.): wet(t+.05,.75,g,26,pan); thump(t+.62,.45); wet(t+.60,.3,g*.7,18,pan)
# ---- a different city
a,d=S('S01','S07'); air(a,d,40,420,.06); fire(a,d,.085); siren(a+.3,5.,.030,-.5); siren(a+6.5,5.,.022,.6,.8); siren(a+15.,6.,.018,-.6); alarm(a+2.4,2.2,.016,.5); alarm(a+12.2,1.8,.012,-.6,2700); crowd(a,a+d,.020,far,.3); [explode(a+t,g) for t,g in((.25,.22),(7.6,.12),(17.3,.10))]
[step(T('S01',.05+.50*k),.17,-.1) for k in range(9)]; [step(T('S01',.25*k),.10,.4-.045*k) for k in range(18)]; [step(T('S01',.12+.25*k),.08,-.4+.045*k) for k in range(18)]; [tick(T('S01',.4+.31*k),.05,2300+300*(k%4),.3) for k in range(12)]
[cloth(T(s,t),.3,.2,p) for s,t,p in(('S02',.1,-.3),('S02',1.1,.3),('S02',2.5,-.3),('S02',2.55,.3),('S02',3.45,0),('S02',3.6,.2),('S05',.1,.1))]; thump(T('S02',3.44),.30); tick(T('S03',2.3),.25,1200); swoosh(T('S03',2.2),.4,.2); ding(T('S03',2.62),.16,2093)
swoosh(T('S05',1.35),.5,.5); cloth(T('S05',1.4),.7,.3); [tick(T('S05',1.75+.05*k),.05,2600+130*k,-.3+.1*k) for k in range(7)]; tick(T('S07',.35),.14,1900,.1); pop(T('S07',.3),.10,0,300)
# ---- the chief
a,d=S('S08','S23'); air(a,d,60,500,.035,.1); thump(T('S08',1.4),.45); tick(T('S08',1.4),.25,700); swoosh(T('S09',1.65),.35,.14); [tick(T('S09',t),.16,1500,-.2) for t in(.35,2.35)]; [tick(a+.5+k,.018,3300,-.2) for k in range(int(d)-1)]; siren(a,d,.007,.6); creak(T('S23',1.85),.7,.20,.1,20,34)
# ---- the square
crowd(T('S24',0),E('S24'),.24); crowd(T('S25',0),E('S28'),.125,None,.03); crowd(T('S29',0),E('S29'),.115,mid,.05); crowd(T('S30',0),E('S30'),.085,mid,.3); a,d=S('S24','S30'); fire(a,d,.05); siren(a+3,6.,.018,-.4)
[cloth(T('S25',t),.2,.14,p) for t,p in((.4,.3),(1.2,-.3),(2.2,.3))]; [step(T('S29',.23*k),.09,-.4+.06*k) for k in range(14)]; swoosh(T('S25',.1),.25,.2)
a,d=S('S31','S36'); fire(a,d-1.2,.035); siren(a+.4,8.,.009,-.6); air(a,d-1.2,40,300,.045); x=X(d-1.6); put(fx,fade(np.sin(2*np.pi*100*x)*.6+.4*np.sin(2*np.pi*200*x)+.15*nz(noise(d-1.6,3000,9000)),.3,.05),a+.1,.018)      # the amplifiers hum
[step(T('S31',.05+.35*k),.14,-.3) for k in range(2)]; [tick(T('S34',t),g,f) for t,g,f in((.62,.5,1500),(1.47,.5,1300),(2.02,.7,900))]; creak(T('S34',1.35),.5,.14,0,16,30); x=X(1.0); put(fx,fade(np.sin(2*np.pi*np.cumsum(80+90*x)/SR)*x,.05,.05),T('S34',2.05),.20)
cloth(T('S35',.15),.6,.16); x=X(.9); put(fx,fade(np.sin(2*np.pi*(2350*x+30*np.sin(2*np.pi*3*x)))*x**1.5,.05,.02),T('S35',3.3),.05); click(T('S36',.06),.7)
# ---- the loudest bang there is
t=T('S36',.35)
bang(t,1.7); explode(t+.02,1.1); boomth(t,1.2); boomth(t+.25,1.); rumble(t,3.6,.75,.02,2.4)
for i,(dt,g) in enumerate(((.55,.55),(1.05,.36),(1.7,.24),(2.6,.15),(3.7,.09))): explode(t+dt,g); boomth(t+dt,g*.8)
a=T('S36',.42); x=X(2.4); put(fx,fade(np.sin(2*np.pi*3150*x)*np.exp(-x*1.6),.05,.4),a,.045)
for s,q,p in(('S37',.55,-.35),('S37',.60,.35),('S37',.80,.05),('S38',.42,-.2),('S38',.52,.2)): spagh(T(s,q),.55,p)
tick(T('S37',1.35),.25,1000,-.3); explode(T('S39',.45),.75); rumble(T('S39',.4),2.6,.45,.05,1.6); [put(fx,fade(nz(noise(.5,200,2400))*np.exp(-X(.5)*6),.03,.2),T('S39',.8+.13*k),.16*.93**k,-.6+.12*(k%10)) for k in range(14)]
siren(T('S39',0),1.0,.02,.4); x=X(.9); f=760*2**(-2.2*x/.9); put(fx,fade(np.sin(2*np.pi*np.cumsum(f)/SR),.02,.2),T('S39',1.0),.045,.4)          # the siren gives up
def rain(a,d,g=1.,r=9):
    air(a,d,1200,7000,.012*g,.13,.6)
    for k in range(int(d*r)): q=a+rng.uniform(0,d-.2); x=X(.10); put(fx,fade(nz(noise(.10,250,2600))*np.exp(-x*60),.001,.03),q,rng.uniform(.02,.075)*g,rng.uniform(-.8,.8))
rain(T('S39',2.),2.6,.7); rain(T('S40',0),L('S40')+L('S41')+L('S42'),1.)
# ---- the quartet
trem(T('S01',.0),1.2,(43,50,54,60),.06); noir(T('S01',.9),E('S01')-T('S01',.9),1.05,0,1.1); noir(T('S02',0),E('S02')-T('S02',0),.75,8,.8); hush(T('S03',0)); pad(T('S03',.2),2.3,(36,51,55,60),.06); hush(T('S03',2.6)); sting(T('S03',2.62),.9,(36,43,50,54,59),1.2); hush(T('S04',0)); [low(T('S04',q),m,.32) for q,m in((.1,36),(1.9,39))]
hush(T('S05',0)); [low(T('S05',q),m,.32) for q,m in((.05,41),(.7,42))]; hush(T('S05',1.33)); [note(T('S05',1.45+.06*k),m,.08,-.3+.08*k) for k,m in enumerate((60,63,67,70,74,79,82))]; pad(T('S05',1.6),2.4,(41,56,60,63,67),.055); hush(T('S06',0)); [low(T('S06',q),m,.30) for q,m in((.05,36),(1.45,39),(3.7,41))]; hush(T('S07',0)); low(T('S07',.3),43,.3); [note(T('S07',2.85+.12*k),m,.07) for k,m in enumerate((72,75,79))]
hush(T('S08',0)); sting(T('S08',.02),.9,(36,43,51,55,58,62),.6); hush(T('S09',0)); [low(T('S09',q),m,.30) for q,m in((.1,36),(1.9,39))]; [note(T('S09',2.0+.09*k),m,.05,-.2) for k,m in enumerate((60,60,60,60,63,67,72,79))]; hush(T('S10',0)); low(T('S10',2.2),36,.3); hush(T('S11',0)); pad(T('S11',.1),4.7,(36,51,55,58),.045)
hush(T('S12',0)); [low(T(s,.02),m,.32) for s,m in(('S12',36),('S13',37),('S14',38),('S15',39),('S16',40))]; [sting(T(s,.72),.42,n,.3) for s,n in(('S13',(37,49,52,55,59)),('S15',(39,51,54,57,61)))]; hush(T('S17',0)); pad(T('S17',1.5),1.8,(41,53,56,60),.05); hush(T('S18',0)); pad(T('S18',.0),3.1,(36,52,55,60,67),.075); put(mu,horn(76,1.4,74),T('S18',1.2),.13,.1); hush(T('S19',0)); hush(T('S20',0)); low(T('S20',.05),36,.3); low(T('S21',.05),39,.3); hush(T('S22',0)); hush(T('S23',0)); [low(T('S23',q),m,.3) for q,m in((.5,37),(1.9,36))]; hush(T('S24',0))
trem(T('S29',.2),4.6,(36,43,51,54,60),.075); put(mu,horn(67,1.4,63),T('S29',3.2),.15,.1); hush(T('S30',0)); [low(T('S30',q),m,.36) for q,m in((.8,36),(1.6,39),(2.7,41))]; sting(T('S30',3.55),.5,(36,48,52,55,59),.4); hush(T('S31',0))
[low(T('S32',q),m,.28) for q,m in((.1,36),(1.95,39))]; pad(T('S33',.2),3.6,(41,57,60,64,69),.055); [note(T('S33',q),m,.06) for q,m in((.3,76),(1.2,74),(2.9,72))]; hush(T('S34',0)); trem(T('S34',0),3.,(43,50,54,60),.06); trem(T('S35',0),4.15,(43,50,54,60,66,72),.085); hush(T('S36',0))
hush(T('S39',2.)); pad(T('S39',2.3),2.4,(48,55,60,64,71),.05); [note(T('S39',2.4+.3*k),m,.06,-.3+.1*k,2.4) for k,m in enumerate((84,83,79,76,72))]; [note(T('S40',.3+.55*k),m,.055,-.3+.09*k,2.6) for k,m in enumerate((79,76,74,72,71,67,64))]; pad(T('S40',.2),7.2,(41,57,60,64,67),.045); hush(T('S42',.5)); sting(T('S42',2.0),.9,(36,48,55,60,64),.35)
hush(T('S43',0))
noir(T('S43',.0),4.05,1.25,0,1.2); sting(T('S43',4.10),1.4,(36,43,51,55,58,62,65),.9)
finish(sys.argv[1])
