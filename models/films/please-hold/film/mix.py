"""mix.py OUT.wav : the soundtrack of PLEASE HOLD. Everything that is not a voice is played here, in code; the singers come from song.py (out/*_song.npy), the spoken lines from vo/.
B flat major, 120 beats a minute with a shuffle: a doo-wop group with a double bass, brushes and finger snaps. In the police station it is in the room. In the shop it comes out of a telephone, until Madame Hem gives in; then it is in the shop as well."""
from master import *; from beats import *; from shots import SONG0,ID
drums,low_,keys,vox=bus(),bus(),bus(),bus(); Q=lambda b:SONG0+at(b); S1=lambda n,t=0:START[ID[n]]+t
x_=X(.16); SNAP=nz(fade(band(rng.normal(size=len(x_)),2300,700)*np.exp(-x_*75)+.5*band(rng.normal(size=len(x_)),1300,300)*np.exp(-x_*55),.0004,.03)); CLAPS=nz(sum(np.roll(np.pad(SNAP,(0,900)),int(d*SR)) for d in(0,.006,.013,.019)))
BRSH=brush(.20); HAT=nz(noise(.05,6500,15000))*np.exp(-X(.05)*75); CRASH=nz(noise(1.9,3200,14000)*np.exp(-X(1.9)*2.6)); KICK=np.tanh(fade(np.sin(2*np.pi*np.cumsum(110*np.exp(-X(.26)*30)+46)/SR)*np.exp(-X(.26)*12),.001,.03)*1.6); RIDE=ride()
def upright(m,d): x=X(d+.12); p=np.cumsum(hz(m)*(1+.015*np.exp(-x*30)))/SR; return fade(nz(np.sin(2*np.pi*p)+.55*np.sin(4*np.pi*p)*np.exp(-x*5)+.25*np.sin(6*np.pi*p)*np.exp(-x*9)+.12*filt(rng.normal(size=len(x)),300,2500)*np.exp(-x*60))*np.exp(-x*2.6),.003,.06)
def pno(ms,d): x=X(d); return fade(sum(sum(np.sin(2*np.pi*hz(m+c)*k*x)*np.exp(-x*(3+1.6*k))/k**1.1 for k in range(1,7)) for m in ms for c in(-.04,.04))/len(ms),.002,.05)
def sax(m,d): x=X(d); p=np.cumsum(hz(m-1.2*np.exp(-x*28)+.16*np.sin(2*np.pi*5.4*x)*np.clip(x*4-.8,0,1)))/SR; return fade(nz(filt((2*(p%1)-1)+.5*np.sign(np.sin(2*np.pi*p)),180,2600)+.05*filt(rng.normal(size=len(x)),1500,6000))*np.clip(x/.04,0,1)*(1-.35*np.clip(x/d,0,1)),.005,.05)
Bb,Gm,Eb,F7=(34,(58,62,65)),(31,(58,62,67)),(39,(55,58,63)),(41,(57,60,63)); LOOP=[Bb,Gm,Eb,F7]
def play(b0,b1,parts,k=1.,loop=LOOP):
    """s snaps on two and four, c claps, b bass, p piano triplets, d brushes and kick, r ride"""
    for b in range(b0,b1):
        i=b%4; r,cd=loop[(b//4)%4]
        if 's' in parts and i%2: put(drums,SNAP,Q(b),.85*k,-.25); put(drums,SNAP,Q(b)+.012,.55*k,.35)
        if 'c' in parts and i%2: put(drums,CLAPS,Q(b),.55*k)
        if 'b' in parts: m=(r,r,r+7 if r<36 else r-5,r)[i]; put(low_,upright(m,.42),Q(b),.80*k); i==3 and put(low_,upright(m+2 if r!=41 else 39,.16),Q(b+T3),.45*k)
        if 'p' in parts: [put(keys,pno([m+(12 if m<60 else 0) for m in cd],.24),Q(b+j/3),(.34,.20,.25)[j]*k,-.25) for j in range(3)]
        if 'd' in parts: put(drums,BRSH,Q(b),(.10,.22)[i%2]*k,.2); put(drums,BRSH[:int(.09*SR)],Q(b+T3),.10*k,.2); i%2==0 and put(drums,KICK,Q(b),.55*k)
        if 'r' in parts: put(drums,RIDE,Q(b),.16*k,.4); i%2 and put(drums,RIDE,Q(b+T3),.10*k,.4)
def riff(L,g=.20,pan=.35): [put(keys,sax(m,at(d)),Q(b),g,pan) for b,m,d in L]
# ---- the band: it grows
play(0,8,'sb',.95); play(8,16,'sbd',.95); play(16,24,'sbdp',1.); play(24,32,'sbdpc',1.); play(32,44,'sbd',.7); play(44,48,'sbdp',.8); play(48,60,'sbdpcr',1.12); put(drums,CRASH,Q(48),.35)
riff([(19+T3,62,.3),(20+T3-.05,65,.3),(23,65,.3),(23+T3,67,.5),(31+T3,58,.3)]); riff([(49+T3,62,.3),(50+T3,65,.9),(53+T3,60,.3),(54+T3,63,.9),(57+T3,62,.3),(58,65,.4),(59,67,.8)],.22)
[put(keys,sax(m,at(3.6)),Q(32+4*i),.07,p) for i,c in enumerate(((58,65),(58,62),(55,63))) for m,p in zip(c,(-.4,.4))]
for b,ms in((60,(57,60,63,65)),(61,(57,60,65,69)),(62,(60,63,65,69))): put(keys,pno(ms,.9),Q(b),.8); put(drums,KICK,Q(b),.8); put(drums,CLAPS,Q(b),.4); put(low_,upright(41 if b<62 else 29+12,.6),Q(b),.8)
[put(drums,BRSH[:int(.06*SR)],Q(62.5+i/6),.10+.04*i,.1) for i in range(8)]      # up to the edge, and nobody there
play(68,72,'bpdcr',1.15,[Bb]*4); play(72,75,'bpdcr',1.05,[Eb]*4); put(drums,CRASH,Q(68),.55); put(keys,pno((46,58,62,65,70),1.6),Q(68),1.); [put(keys,sax(m,at(6.6)),Q(68),.12,p) for m,p in((58,-.4),(62,.4),(65,0))]
for b,ms in((75,(58,62,65,70)),(75+T3,(58,62,65,70)),(76,(57,60,63,69)),(77,(58,62,65,70,74))): put(keys,pno(ms,.5 if b<77 else 2.2),Q(b),.85); put(low_,upright(34,.5),Q(b),.8); put(drums,KICK,Q(b),.7)
put(drums,CRASH,Q(77),.4); put(keys,vibe(82,2.),Q(77.0),.12)
# ---- the singers
for k,g,p in(('o',1.95,0),('s',.80,.50),('t',.76,-.50),('b',1.05,-.15),('r',1.7,.25)): put(vox,squash(presence(singer(k))),SONG0,g,p)
ec=np.roll(vox,int(BT*T3*SR),0)*.07; vox+=ec[:,::-1]
# ---- down the telephone, or in the room. How much of it is in the room, shot by shot; between, a short slide
ROOM={'Please stay on the line':.0,'Somehow':.06,'A finger':.18,'A shoulder':.40,'To us':.60,'Try it on':1.,'Everything':1.,'And hold':1.}
wet_=np.ones(N)
for n,v in ROOM.items(): i=int(S1(n)*SR); j=i+int(next(s['s'] for s in SHOTS if s['name']==n)*SR); wet_[i:j]=v
w=int(.03*SR); wet_=np.convolve(wet_,np.ones(w)/w,'same')[:,None]
def phone_(b): m=b.mean(1); y=filt(np.tanh(filt(m,380,3300)*2.2),420,3500); return np.stack([y*.94,y],1)
band_=drums*.62+low_*.70+room(keys,.4,.14)*.95; band=band_*wet_+phone_(band_)*.62*(1-wet_)
tv=phone_(vox); tv*=np.sqrt((vox**2).mean()/((tv**2).mean()+1e-9)); vox=vox*wet_+tv*.85*(1-wet_)
# ---- spoken lines, and what happens
tel=lambda v:(lambda y:y+.004*rng.normal(size=len(y)))(filt(np.tanh(filt(v,380,3300)*4),420,3500))
voices(gain={**{k+'_song':0 for k in 'ostbr'},'b_call':1.12,'h_snail':1.,'o_help':.95},pan=dict(b_call=0),through=dict(o_help=tel))
def bell(t,d=.42,g=.10,pan=0.,f=1.): x=X(d); put(fx,fade(sum(np.sin(2*np.pi*q*f*x)*k for q,k in((1480,1.),(1870,.8),(3320,.35)))*(.5+.5*np.sign(np.sin(2*np.pi*22*x))),.004,.10),t,g,pan)
def slide(t,d=.5,g=.12,pan=0.): x=X(d); put(fx,fade(nz(filt(noise(d,90,1400)*(.6+.4*np.sin(2*np.pi*31*x)),90,1400))*np.sin(np.pi*np.clip(x/d,0,1))**.6,.03,.08),t,g,pan)
def slime_(t,d=.5,g=.16,pan=0.): wet(t,d,g,18,pan); slide(t,d,g*.5,pan)
air(0,SONG0,90,420,.026); slime_(.2,3.6,.14,-.4); [tick(.5+1.*i,.04,2600,.4) for i in range(3)]
a=S1('Is he buying anything?'); click(a+.05,.4); [cloth(a+t,.2,.05,.4) for t in(.3,1.2)]; a=S1('No. He is not.'); slime_(a+.1,1.4,.16,-.5); ding(a+.18,.12,1318,-.5); x=X(.3); put(fx,fade(np.sin(2*np.pi*np.cumsum(np.linspace(330,300,len(x)))/SR)*np.exp(-x*8),.01,.05),a+1.75,.06,-.4)
a=S1('Please hold'); cloth(a+1.05,.3,.14); x=X(.55); put(fx,fade(filt(sum(np.sin(2*np.pi*hz(58)*k*x)/k for k in range(1,8))+.12*rng.normal(size=len(x)),300,4200)*(1+.05*np.sin(2*np.pi*6*x)),.03,.10),a+1.66,.16)      # B flat
a=S1('Every telephone in the building'); [bell(a+t,.42,.11,p,f) for t in(.1,.75,1.4,2.05) for p,f in((-.5,1.),(.1,1.09),(.5,.94))]; [step(a+.12+.19*i,.16,rng.uniform(-.5,.5)) for i in range(7)]; [thump(a+t,.25) for t in(.95,1.12,1.3)]; [cloth(a+t,.3,.12) for t in(1.3,1.6)]; creak(a+1.0,.4,.12,.6,40,70)
[bell(Q(b),.30,.045,p,f) for b in range(0,8,2) for p,f in((-.5,1.),(.5,.94))]
a=S1('Somehow'); [slime_(a+at(b),.26,.30,-.3+.15*b) for b in range(4)]; [tick(a+at(b)+.05,.10,3300,-.4) for b in range(4)]
a=S1('A finger'); [tick(a+at(b/2),.30,900,.25) for b in range(8)]; [swoosh(a+at(b),.26,.16,-.1) for b in(1,2,3)]; [pop(a+at(b)+.30,.30,-.4,300) for b in(1,2,3)]
for n in('A shoulder','To us','Try it on','Everything'): a=S1(n); [slime_(a+at(b),.24,.20,-.5) for b in range(4)]
a=S1('Your call'); [step(a+.15+.25*i,.12) for i in range(2)]; a=S1('Meanwhile'); [click(a+at(b),.95,.3) for b in(0,1,2)]; click(a+at(3),1.2,.3); creak(a+at(3)+.08,.55,.40,.3,30,58)
a=S1('Five, six'); [tick(a+at(b/2),.09,1500,.6-.3*b) for b in range(8)]; a=S1('Everything'); creak(a+at(.9),.5,.10,.2,50,90); [tick(a+at(b)+.03,.20,2900,-.4) for b in range(4)]
a=S1('He has it'); air(a,2.05,90,420,.03); tick(a+at(.5),.16,2300,.2); tick(a+at(1.5),.16,2300,.2); tick(a+at(2.5),.16,2300,.2); step(a+at(1.1),.16,-.2); cloth(a+at(2.9),.25,.2); thump(a+at(2.95)+.34,.55); x=X(.38); put(fx,fade(nz(noise(.38,500,3200))*(x/.38)**1.5,.05,.02),a+at(3.15),.20)
c=Q(74); x=X(1.6); put(fx,fade(sum(np.sin(2*np.pi*f*x)*np.exp(-x*k)*g for f,k,g in((212,5,1.),(398,6,.8),(731,8,.7),(1180,11,.5),(2260,16,.3)))+.7*nz(noise(1.6,200,5000))*np.exp(-x*45),.001,.1),c,.34,.45); thump(c,.8); creak(Q(71.2),1.2,.20,.45,34,60)
a=S1('How can we help?'); air(a,TOTAL-3.4-a,90,420,.030); step(a+2.4,.13,.2); step(a+3.5,.13,.1); x=X(1.8); [put(fx,fade(nz(noise(.5,120,900))*np.exp(-X(.5)*9),.01,.1),a+t,.06) for t in(2.45,3.55)]
a=S1('Put me back'); slime_(a+.1,3.6,.13,-.4); [tick(a+.3+.9*i,.05,3300,-.4) for i in range(4)]; [put(drums if False else fx,SNAP,a+3.45+.5*i,.45,.1) for i in range(2)]
a=S1('Please Hold'); [bell(a+t,.60,.10,.0,1.) for t in(.5,1.4,2.3)]; [put(mu,upright(m,.5),a+.05+at(b),.7) for b,m in((0,34),(1,31),(2,39),(3,41),(4,34))]; [put(mu,SNAP,a+.05+at(b),.5) for b in(1,3)]; put(mu,pno((58,62,65,70),1.3),a+.05+at(4),.5)
i=int((S1('How can we help?')-.02)*SR); band[i:]=0; vox[i:]=0; i=int(S1('He has it')*SR); j=int((Q(68)-.03)*SR); e=np.ones(N); k=int(.10*SR); e[i:i+k]=np.linspace(1,0,k); e[i+k:j]=0; band*=e[:,None]; vox[i+k:int(Q(67.7)*SR)]=0
master(sys.argv[1],band*1.5,vox)
