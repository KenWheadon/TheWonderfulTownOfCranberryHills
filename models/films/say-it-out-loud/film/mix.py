"""mix.py OUT.wav : the soundtrack of SAY IT OUT LOUD. Everything that is not a voice is played here, in code; the singers come from song.py (out/*_song.npy), the spoken lines from vo/.
F major, about 103 beats a minute: the karaoke version of a very big 1980s ballad. It comes out of the amplifier on the stage until the goat sings; then it is everywhere. The mime, the Cyclops and the goat's quiet verse are never heard."""
from master import *; from beats import *; from shots import SONG0,ID
drums,low_,keys,gtr,vox=bus(),bus(),bus(),bus(),bus(); Q=lambda b:SONG0+at(b); S1=lambda n,t=0:START[ID[n]]+t
# ---- the players
def dr(f0,f1,k,d,q=0.,lo=800,hi=9000): x=X(d); return fade((np.sin(2*np.pi*np.cumsum(f0*np.exp(-x*k)+f1)/SR)+q*nz(noise(d,lo,hi))*np.exp(-x*k*.8))*np.exp(-x*8/d*.8),.001,.02)
KICK=np.tanh(dr(150,44,26,.36)*1.9+.22*nz(noise(.36,1500,6000))*np.exp(-X(.36)*200)); _x=X(.34); GATE=np.where(_x<.25,1,np.exp(-(_x-.25)*90)); SNARE=nz(nz(noise(.34,500,9000))*(np.exp(-_x*14)+.42)*GATE+.9*np.sin(2*np.pi*np.cumsum(185+60*np.exp(-_x*40))/SR)*np.exp(-_x*16))      # that snare
HAT=nz(noise(.05,6500,15000))*np.exp(-X(.05)*75); CRASH=nz(noise(2.4,3200,14000)*np.exp(-X(2.4)*2.0)); TOM=lambda f:dr(f*.8,f*.62,10,.42,.12); CLK=lambda f:fade(np.sin(2*np.pi*f*X(.06))*np.exp(-X(.06)*70),.0005,.02)
def pad_(ms,d,bright=1.): x=X(d); return fade(sum(filt(sum(2*((np.cumsum(hz(m+c)*np.ones(len(x)))/SR+.3*c)%1)-1 for c in(-.08,0,.07)),120,1500*bright) for m in ms)/len(ms)/2,min(.25,d*.2),min(.35,d*.25))
def ep(m,d): x=X(d); f=hz(m); return fade(np.sin(2*np.pi*f*x+1.6*np.exp(-x*7)*np.sin(2*np.pi*f*14*x)*.35+.9*np.exp(-x*3)*np.sin(2*np.pi*f*x))*np.exp(-x*2.4),.002,.08)      # the electric piano on every ballad
def bas(m,d): x=X(d); p=np.cumsum(hz(m)*(1+.02*np.exp(-x*40)))/SR; return fade(nz(filt((2*(p%1)-1)+1.3*np.sin(2*np.pi*p),30,850))*np.exp(-x*1.3),.004,.04)
def pw(m,d): x=X(d); return fade(filt(np.tanh(6*sum(2*((np.cumsum(hz(m+c)*np.ones(len(x)))/SR)%1)-1 for c in(-.05,.04,7,12.03))),110,3300)*np.exp(-x*.5),.004,.06)      # power chord
def lead(ns,g=.16,pan=.2):
    """a guitar that has feelings: (beat, note, beats)"""
    for b,m,d in ns: x=X(at(d)); p=np.cumsum(hz(m-.9*np.exp(-x*22)+.30*np.sin(2*np.pi*5.4*x)*np.clip(x*3-.5,0,1)))/SR; put(gtr,fade(filt(np.tanh(3*(2*(p%1)-1)+2*np.sin(2*np.pi*p)),300,3800),.01,.06),Q(b),g,pan)
def roll(b0,b1,g0=.1,g1=.6):
    n=int((b1-b0)*8)
    for i in range(n): put(drums,SNARE[:int(.09*SR)]*np.linspace(1,0,int(.09*SR)),Q(b0+i/8),g0+(g1-g0)*(i/n)**1.6)
def toms(b,g=.7): [put(drums,TOM(f),Q(b+.25*i),g,p) for i,(f,p) in enumerate(((210,-.5),(210,-.4),(160,0),(120,.4)))]
F_,C_,Dm,Bb=(41,(57,60,65)),(36,(55,60,64)),(38,(57,62,65)),(34,(58,62,65)); C7=(36,(58,60,64)); UP=lambda c,k=2:(c[0]+k,tuple(m+k for m in c[1]))
CH=[(0,4,F_),(4,4,C_),(8,4,Dm),(12,1,Bb),(13,1,C_),(14,2,F_)]
def play(b0,seq,parts,k=1.):
    """parts: p pad, e electric piano, b bass, g guitar, k kick, s snare, h hats"""
    for o,d,(r,cd) in seq:
        b=b0+o; r=r if r>=36 else r+12
        if 'p' in parts: put(keys,pad_([m for m in cd]+[cd[0]+12],at(d)+.15),Q(b),.62*k)
        if 'e' in parts: [put(keys,ep(m+12,1.1),Q(b+.5*i),.22*k,.35*(-1)**i) for i,m in enumerate(((cd*3)[:int(d*2)]) if d>1 else cd[:2])]
        if 'b' in parts: [put(low_,bas(r if r<44 else r-12,at(.46)),Q(b+.5*i),(.62 if i%2==0 else .42)*k) for i in range(int(d*2))]
        if 'g' in parts: put(gtr,pw(r+(12 if r<40 else 0),at(d)-.03),Q(b),.17*k,-.5); put(gtr,pw(r+(12 if r<40 else 0)+.06,at(d)-.03),Q(b)+.011,.17*k,.5)
        for q in range(int(d)):
            i=int(b+q)%4
            if 'k' in parts and i%2==0: put(drums,KICK,Q(b+q),.95*k); i==2 and put(drums,KICK,Q(b+q-.5),.5*k)
            if 's' in parts and i%2==1: put(drums,SNARE,Q(b+q),.74*k)
            if 'h' in parts: [put(drums,HAT,Q(b+q+.5*j),(.14,.24)[j]*k,.3) for j in(0,1)]
one=lambda c,d=4:[(0,d,c)]
# ---- the karaoke track, out of an amplifier
put(drums,CLK(1500),Q(-2),.3); put(drums,CLK(1500),Q(-1),.3); play(0,one(F_),'peb',.9); put(drums,CRASH,Q(0),.25); play(4,one(F_),'peb',.8); play(8,one(Dm),'pebk',.8); play(12,one(Bb),'e',.55); play(16,one(C7),'pbkh',.8); toms(19,.5)
play(20,one(C_),'pebkshg',1.); put(drums,CRASH,Q(20),.3); play(24,one(F_),'peb',.8); play(28,[(0,2,Bb),(2,2,C_)],'pebkh',.85); toms(30,.55); put(drums,KICK,Q(31),1.); put(drums,CRASH,Q(31),.35)
[put(drums,KICK,Q(b),.7) for b in(32,33,34)]; play(36,one(C7),'pbkh',.8); play(40,one(Bb),'e',.45); toms(43,.6)
play(44,one(F_),'pebkshg',1.05); put(drums,CRASH,Q(44),.4); [put(keys,ep(60+i,.5),Q(48+i*.25),.10+.012*i,-.5+.08*i) for i in range(12)]; put(keys,pad_((58,60,64,70),at(4)),Q(48),.5); roll(49,51,.03,.25); put(drums,KICK,Q(51),.8)
put(keys,pad_((60,72),at(3.2),.5),Q(52),.16)
AMP=[drums.copy(),low_.copy(),keys.copy(),gtr.copy()]
for b in(drums,low_,keys,gtr): b[:]=0
# ---- and then somebody sings
play(56,CH[:2],'pe',1.05); play(60,one(C_),'bh',.7); roll(62,64,.05,.5); play(64,CH[2:3],'pebkshg',.95); play(64,[(4,1,Bb),(5,1,C_),(6,2,F_)],'pebkshg',1.); put(drums,CRASH,Q(64),.4); toms(71,.8)
play(72,CH,'pebkshg',1.); put(drums,CRASH,Q(72),.45); toms(79,.8); play(80,[(0,4,F_),(4,1,Bb),(5,1,C_),(6,2,F_)],'pebkshg',1.08); put(drums,CRASH,Q(80),.45); put(drums,CRASH,Q(88),.3)
lead([(87,72,.5),(87.5,74,.5),(88,77,1.8),(90,76,.5),(90.5,74,.5),(91,72,.9)],.12)
play(88,one(Dm),'pbh',.6); play(92,[(0,4,Bb),(4,3,C7)],'eh',.55)
for b,m in((92.6,72),(93,74),(93.5,72),(94,74),(94.6,77),(95.4,79),(95.8,76),(96.3,77),(97,84)): put(keys,ep(m,.5),Q(b),.26,.3); put(drums,CLK(1900),Q(b),.16,.3)      # what the sandwich sounds like
# 100 to 108: nothing
roll(108,112,.04,.85); put(keys,pad_((60,64,67,70),at(3.9)),Q(108),.5); put(low_,bas(36,at(3.6)),Q(108),.5); toms(111,1.)
G2=[(o,d,UP(c)) for o,d,c in CH]; play(112,G2,'pebkshg',1.12); [put(drums,CRASH,Q(b),.5) for b in(112,120,126)]; toms(119,.9); toms(125,.9)
lead([(116.5,79,.5),(117,81,.5),(117.5,79,.4),(118,83,1.7),(123.5,81,.5)],.10); play(126,[(2,4,UP(F_))],'pbg',1.); play(128,one(UP(F_)),'e',1.); [put(drums,TOM(f),Q(b),.8,p) for b,f,p in((128,120,.3),(128.5,160,0),(129,120,.3),(129.5,210,-.3),(130,120,.3),(130.25,120,.2),(130.5,160,0),(130.75,160,0),(131,210,-.3),(131.25,210,-.4),(131.5,230,-.5),(131.75,230,-.5))]
put(drums,KICK,Q(132),1.2); put(drums,SNARE,Q(132),.8); put(drums,CRASH,Q(132),.6); [put(b_,f(m,1.5),Q(132),g) for b_,f,m,g in((gtr,pw,43,.24),(low_,bas,43,.8))]; put(keys,pad_((59,62,67,74),1.6),Q(132),.6); boomth(Q(132),.6)
amp=each(sum(g*b for g,b in zip((.60,.66,1.0,.9),AMP)),lambda a:filt(a,110,6800)); band=drums*.60+low_*.66+room(keys,.5,.18)*1.0+gtr*.9+amp*.95
# ---- the singers
for k,g,p in(('g',2.25,0),('c',.50,.55),('p',.50,.20),('n',.44,-.55)): 
    v=singer(k)
    if k!='g':                   # while they still have their mouths full, and while he takes the deep breath's worth, the goat is alone
        for a,b in((72,75.85),(112,115.85)): v[int((at(a)-.12)*SR):int(at(b)*SR)]=0
    put(vox,squash(presence(v)),SONG0,g,p)
ec=np.roll(vox,int(BT*.75*SR),0)*.10; vox+=ec[:,::-1]
# ---- spoken lines, and what happens
mute={k:0 for k in('g_song','c_song','p_song','n_song','q_song','y_song','g_quiet')}; voices(gain=dict(mute,n_beau=1.0,g_soup=1.25,d_sure=1.05),pan=dict(d_what=0))
def splat(t,g=.6,pan=0.): wet(t,.28,g,46,pan); thump(t+.02,.35*g)
def gust(t,g=.7,n=7,sp=1.): x=X(.55); put(fx,fade(nz(noise(.55,140,1500))*np.exp(-x*5)+.5*nz(noise(.55,2000,7000))*np.exp(-x*9),.004,.1),t,.55*g); [splat(t+.12+.06*i*sp+rng.uniform(0,.03),.30*g,rng.uniform(-.6,.6)) for i in range(n)]
def chew(t,d,g=.35): [wet(t+.22*i,.14,g,60,rng.uniform(-.1,.1)) for i in range(int(d/.22))]
def nut(t,g=.3): [tick(t+q,g*.8**i,1300-60*i,.2) for i,q in enumerate((0,.21,.36,.47,.55,.61,.65))]
air(0,SONG0,90,420,.028); [tick(.9+1.1*i,.05,3000,-.6) for i in range(3)]; bubbles(.0,3.,.05,9)
a=S1('A duet'); [cloth(a+t,.2,.12,.3) for t in(1.45,1.95,2.6,3.1)]; a=S1('He tells her too'); x=X(.5); put(fx,fade(nz(noise(.5,300,2200))*np.linspace(0,1,len(x))**2,.05,.02),a+.62,.16); gust(a+1.15,.8,8); nut(a+1.75,.25)
a=S1('She has a taste'); wet(a+.55,.12,.3,40); chew(a+1.2,.9,.28); ding(a+2.95,.10,1568); click(a+3.1,.5)
a=S1('Tough crowd'); chew(a,2.2,.30); [tick(a+.58*i,.10,2300,-.6) for i in range(4)]; blip_=lambda t,f,g:put(fx,blip(f,.12),t,g)
for n in('Sing louder','That is meat'): a=S1(n); [blip_(a+at(b),f,.32) for b,f in((0,440),(1.0,330),(2,440),(2.5,440))]
gust(Q(31),1.0,9); a=S1('In the front row'); splat(a+.40,1.,-.1); splat(a+at(1),1.,.1); splat(a+at(2),.9,-.1); x=X(.5); put(fx,fade(np.sin(2*np.pi*np.cumsum(np.linspace(520,380,len(x)))/SR)*np.exp(-x*3),.02,.1),a+at(2.9),.05)
a=S1('No song, no soup'); q=X(.42); put(fx,fade(nz(noise(.42,300,2600))*np.sin(np.pi*q/.42)**.7,.02,.08),a+at(.9),.22,.2)
gust(Q(44)+.06,.9,7); gust(Q(46),.9,7); a=S1('One slice'); [swoosh(a+.22*i,.24,.16,.5-.2*i) for i in range(6)]; splat(Q(51),.9); a=S1('He tries it'); wet(a+.70,.16,.4,40); chew(a+.95,.95,.42); ding(a+2.02,.06,2637)
gust(Q(65.75),.55,4); thump(Q(67)-.05,.4); [step(Q(65.5)+.09*i,.12) for i in range(3)]; [wet(Q(b),.14,.40,40,p) for b,p in((64.35,0),(65.98,0),(72.75,-.5),(73.75,.5),(74.6,.1))]; chew(Q(73),1.5,.12)
[gust(Q(b),.26,5) for b in(80,82,85)]; a=S1('Invisible sandwich'); swoosh(a+at(3.4),.15,.10); chew(a+at(5.6),1.0,.34)
a=S1('A deep breath'); x=X(1.9); put(fx,fade(nz(noise(1.9,350,2600))*(x/1.9)**1.5,.2,.03),a+.12,.40); [creak(a+1.2+.3*i,.25,.12,0,40,70) for i in range(2)]
gust(Q(112),1.,14,2.2); x=X(1.9); put(fx,fade(nz(noise(1.9,160,1400)),.02,.2),Q(112),.18); [wet(Q(112)+.12+.115*i,.10,.35,40) for i in range(16)]; [splat(Q(b),.3,p) for b,p in((116.7,.5),(118,-.4),(119,.2))]
a=S1('A hundred'); nut(a+.10,.55); [blip_(a+.85+.09*i,f,.40) for i,f in enumerate((523,659,784,1047))]; [cloth(a+1.15,.25,.12,p) for p in(-.4,.4)]
a=S1('One soup'); thump(a+.62,.25); tick(a+.64,.35,1650); bubbles(a,3.6,.05,8); step(a+.1,.12); a=S1('A small point'); [cloth(a+t,.2,.10,.3) for t in(1.4,2.0,2.5)]; gust(a+2.8,.6,4)
a=S1('That is our soup'); wet(a+.18,.14,.5,40); wet(a+.34,.14,.5,40); chew(a+.42,.6,.42); x=X(.7); wet(a+6.35,.55,.35,24); air(S1('A hundred'),S1('Say It Out Loud')-S1('A hundred'),90,420,.026)
a=S1('Say It Out Loud'); [put(mu,ep(m,1.4),a+.10+at(o)*.8,.34,p) for o,m,p in((0,77,-.3),(0,69,.2),(1.5,69,-.2),(2,77,.3),(2,72,0),(3.5,69,.2))]; put(mu,pad_((57,60,65),2.8),a+.10,.45); put(mu,bas(41,.9),a+.1,.5); wet(a+2.7,.2,.3,30)
i=int(S1('A hundred')*SR); band[i+int(.55*SR):]*=0; vox[i+int(.8*SR):]=0; band[i:i+int(.55*SR)]*=np.linspace(1,0,int(.55*SR))[:,None]**2
master(sys.argv[1],band,vox,quiet=[(Q(100)-.02,Q(105)+.05)])
