"""mix.py OUT.wav : the soundtrack of THE SHRIMP DANCE. Everything that is not a voice is played here, in code; the singers come from song.py (out/song.npz), the spoken lines from vo/.
F major, about 131 beats a minute. It starts as the demo button of a very cheap keyboard inside a boombox, and gets a player for everyone who joins. Then it loses them again."""
import sys,json,re; from sound import *; from shots import SONG0,ID; from beats import *
from scipy.signal import resample_poly
bus=lambda:np.zeros((N,2)); box_,drums,low_,keys,vox=bus(),bus(),bus(),bus(),bus(); Q=lambda b:SONG0+at(b); S1=lambda n,t=0:START[ID[n]]+t
# ---- instruments
def drum_(f0,f1,k,d,nzq=0.,lo=800,hi=9000): x=X(d); return fade((np.sin(2*np.pi*np.cumsum(f0*np.exp(-x*k)+f1)/SR)+nzq*nz(noise(d,lo,hi))*np.exp(-x*k*.8))*np.exp(-x*8/d*.8),.001,.02)
KICK=np.tanh(drum_(170,46,30,.32)*1.8+.25*nz(noise(.32,1500,6000))*np.exp(-X(.32)*200)); c_=X(.24); CLAP=nz(fade(filt(sum(np.where(c_>=d,1,0)*rng.normal(size=len(c_))*np.exp(-np.maximum(0,c_-d)*q) for d,q in((0,220),(.011,220),(.022,24))),900,7500),.0005,.03))
SNARE=nz(nz(noise(.2,900,9000))*np.exp(-X(.2)*20)+.6*np.sin(2*np.pi*195*X(.2))*np.exp(-X(.2)*22)); HAT=nz(noise(.05,6500,15000))*np.exp(-X(.05)*75); SHK=fade(nz(noise(.09,4500,12000))*np.sin(np.pi*X(.09)/.09)**2,.01,.02); CRASH=nz(noise(1.7,3200,14000)*np.exp(-X(1.7)*2.6))
WOOD=lambda f:fade((np.sin(2*np.pi*f*X(.09))+.4*np.sin(2*np.pi*f*2.7*X(.09)))*np.exp(-X(.09)*55),.0005,.02)
def toy(m,d): x=X(d+.05); f=hz(m)*(1+.006*np.sin(2*np.pi*6.5*x)); p=np.cumsum(f)/SR; return fade((np.sign(np.sin(2*np.pi*p)-.3)+.5*np.sign(np.sin(4*np.pi*p)))*np.exp(-x*2.2)*.5,.002,.04)
def bassn(m,d): x=X(d); p=np.cumsum(hz(m)*(1+.03*np.exp(-x*40)))/SR; return fade(nz(filt((2*(p%1)-1)+1.2*np.sin(2*np.pi*p),30,900))*np.exp(-x*2.2),.004,.04)
def piano(ms,d): x=X(d); return fade(sum(sum(np.sin(2*np.pi*hz(m+c)*k*x)*np.exp(-x*(3+1.6*k))/k**1.1 for k in range(1,7)) for m in ms for c in(-.05,.05))/len(ms),.002,.05)
def brass(m,d): x=X(d); p=np.cumsum(hz(m-.7*np.exp(-x*35)+.12*np.sin(2*np.pi*5.6*x)*np.clip(x*4-.8,0,1)))/SR; return fade(nz(filt((2*(p%1)-1)+(2*((p*1.004)%1)-1),200,3600))*np.clip(x/.03,0,1)*(1-.35*np.clip(x/d,0,1)),.004,.05)
# ---- the tune
F_,Bb,C7,Gm=(41,(57,60,65)),(46,(58,62,65)),(36,(58,60,64)),(43,(58,62,67)); VERSE=[F_,F_,Bb,C7]; CHOR=[F_,Bb,C7,C7,F_,Gm,C7,F_]
HOOK=[(0,72,.35),(.75,69,.18),(1.5,72,.35),(2.5,74,.18),(3,72,.3),(3.5,69,.25),(4,70,.35),(4.75,67,.18),(5.5,70,.35),(6.5,72,.18),(7,64,.3),(7.5,67,.25)]
def cheap(b0,b1,g=1.,hook=True):
    """the boombox by itself"""
    b=b0
    while b<b1:
        i=int(round(b))%4; put(box_,drum_(230,90,40,.10),Q(b),.8*g); i%2 and put(box_,nz(noise(.07,1500,9000))*np.exp(-X(.07)*50),Q(b),.5*g); put(box_,HAT,Q(b+.5),.35*g); put(box_,toy((41,48)[i%2]+12,.12),Q(b),.24*g); b+=1
    if hook:
        for k in range(int(np.floor(b0/8)),int(np.ceil(b1/8))):
            for o,m,d in HOOK:
                if b0<=k*8+o<b1: put(box_,toy(m,d),Q(k*8+o),.40*g)
def band_(b0,b1,ch,parts,k=1.):
    """k kick c clap h hats s shaker b bass p piano w wood"""
    n=int(round((b1-b0)))
    for q in range(n):
        b=b0+q; i=q%4; root,cd=ch[(q//4)%len(ch)]
        if 'k' in parts: put(drums,KICK,Q(b),.9*k); i==3 and put(drums,KICK,Q(b+.5),.5*k)
        if 'c' in parts and i%2: put(drums,CLAP,Q(b),.52*k,.08); put(drums,SNARE,Q(b),.36*k,-.05)
        if 'h' in parts: put(drums,HAT,Q(b+.5),.22*k,.3); put(drums,HAT,Q(b+.75),.08*k,.3)
        if 's' in parts: [put(drums,SHK,Q(b+j*.25),(.10,.05,.13,.05)[j]*k,-.4) for j in range(4)]
        if 'b' in parts: put(low_,bassn(root if root>=40 else root+12,.26),Q(b),.50*k); put(low_,bassn((root if root>=40 else root+12)+(7 if i%2 else 0),.14),Q(b+(.75 if i%2 else .5)),.34*k)
        if 'p' in parts: put(keys,piano(cd,.3),Q(b+.5),.34*k,-.2)
        if 'w' in parts: put(drums,WOOD((980,740)[i%2]),Q(b+(0 if i%2==0 else .5)),.18*k,.45)
def fill(b,k=1.): [put(drums,drum_(f*.8,f*.6,14,.26),Q(b-1+.25*j),.42*k,-.3+.2*j) for j,f in enumerate((230,190,150,110))]
t0=S1('This is the Shrimp Dance',.92); click(t0-.05,.8,-.2)
nb=int((SONG0-t0)/BT); cheap(-nb,28,1.); cheap(28,64,.8); cheap(64,112,.45); cheap(112,142,.6); cheap(142,161,1.); 
band_(28,36,VERSE,'c',.8); put(drums,CRASH,Q(28),.12); band_(36,44,VERSE,'kcb',.75); band_(44,52,VERSE,'kcbsw',.85); band_(52,60,VERSE,'kcbswp',.9); band_(60,64,[C7],'kcbswph',.95); fill(64)
band_(64,96,CHOR,'kchsbpw',1.); put(drums,CRASH,Q(64),.4,-.2); fill(80); put(drums,CRASH,Q(80),.3,.2); fill(96)
for b0 in(64,80):         # brass that answers the chorus
    for o,m,d in((5.75,77,.18),(6.25,77,.18),(6.75,74,.3),(7.25,72,.3),(11.5,70,.2),(12,72,.2),(12.5,74,.2),(15,76,.35),(15.5,79,.35)): put(keys,brass(m-(5 if b0==80 else 0),d),Q(b0+o),.17,.35); put(keys,brass(m-12,d),Q(b0+o),.12,.35)
for b in(96,100,104,106):     # the verse with everybody: the band stops for the answer
    put(drums,CRASH,Q(b),.2); band_(b,b+2,[F_],'kchsbp',1.); 
    if b in(96,100): band_(b+2,b+4,[(46,(58,62,65)) if b==96 else (36,(58,60,64))],'kcb',.7); [put(keys,brass(m,.14),Q(b+3.5),.16,p) for m,p in((65,-.2),(69,.3),(72,0))]
band_(108,110,[C7],'kchsbp',1.); put(drums,KICK,Q(110),1.2); put(drums,CRASH,Q(110),.6); boomth(Q(110),1.); [put(keys,brass(m,.5),Q(110),.2,p) for m,p in((53,0),(65,-.3),(69,.3),(72,0))]
band_(112,124,CHOR[:3],'kchsbpw',.85)      # still going, but not for him
band_(124,134,[F_,F_,C7],'kchsbpw',1.); put(drums,CRASH,Q(124),.4)
band_(134,136,[F_],'kchsbp',1.); band_(136,138,[Bb],'kcbs',.9); band_(138,140,[C7],'kcb',.8); band_(140,142,[C7],'kb',.7)
# ---- the singers; whoever is shot stops
J=np.load(H+'/../out/song.npz'); OUT=dict(c=135.5,m=136.5,w=137.5,p=139.5,d=999)
def presence(v): f=np.fft.rfftfreq(len(v),1/SR); return np.fft.irfft(np.fft.rfft(v)*10**(np.interp(f,(0,90,140,300,1800,2600,5200,9000,16000),(-40,-14,0,0,1,6,9,6,2))/20),len(v))
def squash(v,th=.10,r=.45): e=np.sqrt(np.convolve(v**2,np.ones(900)/900,'same'))+1e-6; return v*np.minimum(1,(th/e)**r)
for k,g,p in(('c',1.75,-.08),('d',1.15,.18),('p',.45,-.6),('m',.44,.65),('w',.30,.85)):
    v=squash(presence(resample_poly(J[k].astype(float),147,80))); i=int(at(OUT[k])*SR); v[i:i+400]*=np.linspace(1,0,len(v[i:i+400])); v[i+400:]=0; put(vox,v,SONG0,g,p)
gap_=np.ones(N)      # the sh of every "shrimp": a little help, and room for it
for t,e,w in json.load(open(H+'/words.json'))['c_song']:
    if w=='shrimp': q=X(.13); put(vox,nz(filt(nz(noise(.13,2100,6800)),1900,7500))*np.sin(np.pi*np.clip(q/.13,0,1))**.7,SONG0+t+.005,.24); i=int((SONG0+t-.02)*SR); n=int(.17*SR); gap_[i:i+n]=np.minimum(gap_[i:i+n],1-.85*np.sin(np.pi*np.linspace(0,1,n))**.5)
ec=np.roll(vox,int(BT*.75*SR),0)*.09; vox+=ec[:,::-1]
# ---- where the music is: in a small red box, then everywhere, then in his ears
def tinny(b): return np.stack([filt(np.tanh(b[:,k]*1.2),420,4200) for k in(0,1)],1)
def dull(b,f): return np.stack([filt(b[:,k],20,f) for k in(0,1)],1)
box2=tinny(box_)*.62; tt=np.arange(N)/SR; far=np.interp(tt,(0,Q(149),Q(150),START['S28']+5.6,TOTAL),(1,1,.40,.16,.10)); mid_=box2.mean(1,keepdims=True); box2=(mid_+.15*(box2-mid_))*far[:,None]
# ---- spoken lines and noises
voices(gain=dict(c_song=0,d_song=0,p_song=0,m_song=0,w_song=0,q_song=0,y_song=0,n1=1.0,n2=1.0,s_ohno=1.1,s_move=1.15,s_song=1.15,s_sorry=1.45,s_loiter=1.45),pan=dict(n1=-.2,n2=-.2,d_thanks=.15))
birds(.1,START['S04'],.05); air(0,START['S04'],60,500,.03); [step(.2+.3*q,.10) for q in range(2)]
for t in(.0,.9,1.7,2.5): cloth(t+.02,.18,.22,-.1); thump(t+.10,.16); q=X(.22); put(fx,fade(nz(noise(.22,1800,7000))*np.sin(np.pi*q/.22)*(.6+.4*np.sign(np.sin(2*np.pi*70*q))),.01,.04),t+.42,.13)      # tape
a=S1('Everybody welcome'); cloth(a+.1,.2,.2); thump(a+.65,.2); ding(a+1.3,.05)
a=S1('The music leaves'); wet(a+.1,1.6,.22,14); swoosh(a+.2,.7,.06)
a=S1('Hands up',at(1.05)); [cloth(a+.02*j,.12,.16,rng.uniform(-.4,.4)) for j in range(8)]; swoosh(a,.4,.12); [tick(a+.55+rng.uniform(0,.8),.09,rng.uniform(700,1500),rng.uniform(-.5,.5)) for _ in range(20)]
a=S1('Get down',at(1.55)); [swoosh(a+.21*j,.2,.20,.6-.24*j) for j in range(6)]
a=S1('Little legs',at(3)); [pop(a+.05*j,.9,.2*j-.2,300+90*j) for j in range(3)]; [step(a+.2+.075*j,.10,rng.uniform(-.2,.3)) for j in range(28)]
a=S1('Step back'); [put(fx,WOOD(1500),a+x,.25,-.2) for x in(.05,.5,1.0)]; wet(a+at(4.8),.5,.5,40,.1); cloth(a+at(4.8),.3,.2); splat=a+at(4.8)+.45; wet(splat,.3,.4,50)
a=S1('He lives here'); x=X(.5); put(fx,fade(nz(sum(band(noise(.5,200,6000),f,40) for f in(610,930,1720,2650)))*np.exp(-x*7),.002,.1),a+.02,.5); thump(a+.02,.5)
a=S1('Nowhere to go'); [step(a+.115*j,.14,rng.uniform(-.6,.6)) for j in range(15)]
[step(Q(110)+.01*j,.4,-.7+.2*j) for j in range(8)]; creak(Q(110)+.05,.7,.16,-.4,30,60)
a=S1('Thank you'); x=X(.45); put(fx,fade(nz(noise(.45,1500,8000))*(.5+.5*np.sign(np.sin(2*np.pi*55*x)))*x/.45,.01,.02),a+.10,.30); cloth(a+.6,.8,.25); dun(a+1.05,1.6,(41,53,56,60),.8) ; ding(a+1.05,.10,1046)
a=S1('Oh no'); [thump(a+.25+BT*q,.55) for q in range(6)]; [thump(a+.40+BT*q,.35) for q in range(6)]
for s in SHOTS:
    for b in s.get('hero',{}).get('gun',{}).get('shots',[]): bang(START[s['id']]+b,.72)
    for k in s.get('hit',[]): t=START[s['id']]+k['t']; wet(t+.12,.55,.75,46,rng.uniform(-.4,.4)); thump(t+.30,.35); [pop(t+.35+.09*j,.12,0,200) for j in range(3)]
a=S1('Me too'); cloth(a+.02,.25,.2); click(a+.25,.7); swoosh(a+2.0,.4,.08); cloth(a+2.8,.5,.25); creak(a+3.15,.55,.40,-.1,22,46); birds(a,5.6,.05,9); air(a,6.,60,500,.03); wet(a+.5,4.,.10,5,.5)
a=S1('The Shrimp Dance'); wet(a,.3,.3,30); thump(a+.02,.4)
for j,(o,m) in enumerate(((0,65),(.5,65),(1,69),(1.5,72),(2.5,69),(3,77))): put(mu,toy(m,.3 if j<5 else .9),a+.45+at(o),.34); put(mu,piano((m-12,m-5),.5),a+.45+at(o),.35); j in(0,2,5) and put(mu,bassn(41,.4),a+.45+at(o),.6)
put(mu,CRASH,a+.45+at(3),.2)
i=int(START['S29']*SR); box2[i:]=0
# ---- one mix, loud enough for a phone: the words on top, everything else makes room
def env(b,w): e=np.abs(b).sum(1); return np.convolve(e,np.ones(w)/w,'same')
sung=np.clip(env(vox,5000)/.10,0,1)[:,None]; talk=np.convolve(np.clip(env(vo,3000)/.03,0,1),np.ones(3500)/3500,'same')[:,None]
big=(drums*.58*(1-.38*sung)+low_*.62*(1-.30*sung)+room(keys,.4,.15)*1.10*(1-.58*sung)); lo_=dull(big,1700); big=lo_+(big-lo_)*(1-.55*sung); big=lo_+(big-lo_)*gap_[:,None]; box2=box2*gap_[:,None]; vx=room(vox,.45,.09)*1.10; al=big+box2*1.0+vx
i,j=int(START['S21']*SR)+int(.9*SR),int(Q(124)*SR); w=int(.12*SR); m=np.zeros(N); m[i:j]=1; m[i-w:i]=np.linspace(0,1,w); m[j:j+300]=np.linspace(1,0,300); al=al*(1-m[:,None])+dull(al,520)*.75*m[:,None]
rest=al-vx*(1-m[:,None]); out=al*(1-.62*talk)+room(np.stack([loud,np.roll(loud,int(.011*SR))],1),.5,.2)*(1-.72*talk)+room(fx,.4,.16)*.85*(1-.45*talk)+room(mu,.3,.1)*.8*(1-.5*talk)+room(vo,.35,.09)*1.45
e=np.sqrt(np.convolve((out**2).sum(1),np.ones(2200)/2200,'same'))+1e-6; out*=np.minimum(1,(.32/e))[:,None]**.5; out=np.tanh(out*1.05)
out[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))[:,None]; raw=out.astype(np.float32).tobytes()
def loudness(p): r=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; r=r[r.rindex('Summary'):]; return float(re.search(r'I:\s+(-?[\d.]+)',r)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',r)[1])
g=0.
for _ in range(5):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',f'volume={g}dB,alimiter=limit=0.84:attack=4:release=60:level=false','-ar','48000',sys.argv[1]],input=raw,check=True); L,P=loudness(sys.argv[1]); print('loudness',L,'peak',P,'gain',round(g,2))
    if abs(L+14)<.15: break
    g+=-14-L
def pres(a): return np.stack([filt(a[:,k],400,5000) for k in(0,1)],1)
dB=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-6); vv=pres(vx*(1-m[:,None])+vo*1.45); rr=pres(rest*(1-.62*talk)+fx*.85*(1-.45*talk)+mu*.8*(1-.5*talk))
for s in SHOTS:
    i,j=int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR); on=np.abs(vv[i:j]).sum(1)>.03
    print(s['id'],s['name'],'words over the rest %.0f dB'%(dB(vv[i:j][on])-dB(rr[i:j][on])) if on.sum()>3000 else '',flush=True)
