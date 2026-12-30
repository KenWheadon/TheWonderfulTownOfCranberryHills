"""mix.py OUT.wav : the soundtrack of MESS HIM UP. Everything that is not a voice is played here, in code.
The orchestra only plays in the Gym Guy's head: whenever the picture belongs to the two gentlemen it is a quiet street with birds. The piano in hit five is Chopin's Nocturne op. 9 no. 2."""
import re; from sound import *
W=lambda n,t=0.:START['S%02d'%n]+t; D=lambda n:next(s['s'] for s in SHOTS if s['id']=='S%02d'%n)
orch=np.zeros((N,2)); pno=np.zeros((N,2)); low_=np.zeros((N,2))
def brass(m,d): x=X(d); p=np.cumsum(hz(m-.5*np.exp(-x*30)+.10*np.sin(2*np.pi*5.4*x)*np.clip(x*3-.8,0,1)))/SR; b=sum((2*((p*q)%1)-1) for q in(1,1.004,.997)); return fade(nz(filt(b,120,3000))*np.clip(x/.03,0,1)*(1-.3*np.clip(x/d,0,1)),.004,.06)
def timp(m,d=1.1): x=X(d); f=hz(m); return fade(np.sin(2*np.pi*np.cumsum(f*(1+.10*np.exp(-x*22)))/SR)*np.exp(-x*4.5)+.5*np.sin(2*np.pi*1.5*f*x)*np.exp(-x*7)+.4*nz(noise(d,60,900))*np.exp(-x*45),.001,.1)
def spic(m,d=.16): x=X(d); p=2*np.pi*hz(m)*x; return fade(sum(np.sin(p*k*(1+c))/k for k in range(1,9) for c in(-.0015,.0015))*np.exp(-x*13)+.3*noise(d,1500,5000)*np.exp(-x*60),.003,.03)
def choir(m,d): x=X(d); a=sum(np.sin(2*np.pi*np.cumsum(hz(m+c)*(1+.006*np.sin(2*np.pi*(4.8+c)*x+c*9)))/SR*k)/k**.8 for c in(-.09,.04,.11) for k in range(1,9)); return fade(nz(band(a,620,190)+.7*band(a,1080,170)+.35*band(a,2700,300)+.35*filt(a,60,500)),.12,.2)
def snare(d=.2): return nz(nz(noise(d,900,9000))*np.exp(-X(d)*22)+.5*np.sin(2*np.pi*190*X(d))*np.exp(-X(d)*24))
def cymb(d=2.4): return nz(noise(d,2800,14000)*np.exp(-X(d)*1.9))
def swell(t,d=1.2,g=.25): x=X(d); put(orch,fade(nz(noise(d,2500,13000))*(x/d)**3,.01,.02),t-d,g)
def piano(m,d=1.6): x=X(d); return fade(sum(np.sin(2*np.pi*hz(m+c)*k*(1+.0004*k*k)*x)*np.exp(-x*(1.8+1.1*k))/k**1.15 for k in range(1,9) for c in(-.03,.03))+.10*nz(noise(d,200,2500))*np.exp(-x*90),.0015,.1)
B=60/138.; RIFF=(0,0,3,0,5,0,3,2); BAR=((0,(0,3,7)),(-4,(-4,0,3)),(3,(-2,3,7)),(-2,(-2,2,5)))
def fight(t,L,key,lv):
    """lv 1..5: strings; + drum; + brass; + choir; + everything. Starts on the beat at t, for L seconds"""
    n=int(np.ceil(L/(B/2)))
    for i in range(n):
        u=t+i*B/2
        if u>t+L-.05: break
        root,ch=BAR[(i//8)%4]; q=i%8; [put(orch,spic(key+12+root+RIFF[q]+o),u,.26*g_,p) for o,g_,p in((0,1,-.4),(12,.55,.4))]
        if lv>=2:
            if q in(0,3,6): put(low_,timp(key-12+root+(0 if q!=3 else 7)),u,.75)
            if q in(2,6) : put(orch,snare(),u,.30,.1)
            if lv>=3 and q in(5,7): put(orch,snare(.12),u,.15,.1)
        if q==0:
            d=min(8*B/2,t+L-u)
            if lv>=2: put(low_,brass(key-12+root,max(.2,d*.5)),u,.30)
            if lv>=3: [put(orch,brass(key+c,max(.2,d*.42)),u,.20,p) for c,p in zip(ch,(-.4,0,.4))]
            if lv>=4: [put(orch,choir(key+12+c,max(.3,d)),u,.17,p) for c,p in zip(ch,(.5,-.5,0))]
            if lv>=5: put(orch,cymb(1.6),u,.28); put(low_,brass(key-24+root,max(.2,d)),u,.35)
def hitstab(t,key,k=1.): [put(orch,brass(key+c,.7),t,.26*k,p) for c,p in((0,-.3),(7,.3),(12,0),(15,.1))]; put(low_,timp(key-12),t,1.0*k); put(orch,cymb(1.8),t,.25*k)
def stop(t,d=.25): i=int(t*SR); k=int(d*SR); [b.__setitem__(slice(i,i+k),b[i:i+k]*np.linspace(1,0,len(b[i:i+k]))[:,None]) for b in(orch,low_)]; [b.__setitem__(slice(i+k,None),0) for b in(orch,low_)]
# ---- the score, in the order it is heard. stop() cuts what still rings
C=48
hitstab(W(5,.40),C,.7); fight(W(5,.42),D(5)-.42+1.2-.35,C,1); hitstab(W(6,1.24),C,1.); fight(W(7),D(7),C,2); swell(W(7),1.0,.15); stop(W(8))
fight(W(9,.15),.90,C+1,1); hitstab(W(9,1.10),C+1,1.); fight(W(9,1.35),D(9)-1.35,C+1,2); fight(W(10),.80,C+1,3); hitstab(W(10,.80),C+3,1.1); fight(W(10,.95),D(10)-.95,C+3,3); stop(W(11),.12)
hitstab(W(12,.22),C+3,1.); fight(W(12,.3),D(12)-.3,C+3,3); stop(W(13),.12)
fight(W(14),.95,C+4,3); hitstab(W(14,1.02),C+4,1.1); fight(W(14,1.2),D(14)-1.2,C+4,3); fight(W(15),D(15),C+4,4); swell(W(16),1.5,.3); stop(W(16),.06)
fight(W(18),D(18),C+6,4); swell(W(19,.4),1.6,.35); fight(W(19),.45,C+6,4); hitstab(W(19,.46),C+7,1.2); fight(W(19,.5),D(19)-.5,C+7,5); hitstab(W(19,1.86),C+7,1.1); hitstab(W(19,2.95),C+7,1.3)
fight(W(20),D(20),C+7,4); swell(W(21),1.9,.55); stop(W(21),.012)
put(orch,strs(C+24,1.9)*.8,W(22,1.5),.22); stop(W(23,.05),.1)
swell(W(23,.75),.7,.6); hitstab(W(23,.75),C+8,1.4); fight(W(23,.8),D(23)-.8+D(24),C+8,5); stop(W(25),.02)
stop(W(27),.01)
[put(orch,brass(C+m,d),W(29,2.95)+t,.24,p) for t,m,d in((0,12,.16),(.18,12,.16),(.36,12,.16),(.54,19,1.5)) for p in(0,)]; [put(orch,brass(C+m,1.4),W(29,3.49),.18,p) for m,p in((0,-.3),(7,.3),(16,0))]; [put(low_,timp(C-12),W(29,2.95)+t,.7) for t in(0,.18,.36,.54)]; put(orch,cymb(2),W(29,3.49),.2); stop(W(30),.1)
a=W(31,.45); [put(pno,piano(m,1.6),a+t,.42) for t,m in((0,63),(.22,63),(.44,63),(.66,70),(.66,67),(.66,51),(1.5,75),(1.5,39),(1.5,67))]
# ---- hit five: Chopin, on a frog
MEL=[(0,70,.30),(.30,79,.75),(1.05,77,.16),(1.21,79,.16),(1.37,77,.42),(1.79,75,.40),(2.19,70,.20),(2.39,79,.34)]
for t,m,d in MEL: put(pno,piano(m,1.3),W(17,.62)+t,.34,-.1); wet(W(17,.62)+t,.10,.34,40,-.1)
for i,(t,ns) in enumerate(((.30,(51,)),(.55,(58,63,67)),(.80,(58,63,67)),(1.05,(50,)),(1.30,(58,62,68)),(1.55,(58,62,68)),(1.79,(51,)),(2.04,(58,63,67)),(2.29,(58,63,67)))): [put(pno,piano(m,.7),W(17,.62)+t,.13,.2) for m in ns]
# ---- the street
def quiet(a,d,s=4,g=.05): birds(a,d,g,s); air(a,d,60,500,.030)
quiet(0,W(5,.35)); quiet(W(8),D(8),7); quiet(W(11),D(11),8); quiet(W(13),D(13),9); quiet(W(16),D(16),11); quiet(W(17),D(17),12,.03); quiet(W(26),D(26)+1.0,13); quiet(W(27,2.0),1.5,14); quiet(W(30),D(30),15)
voices(gain=dict(g_whisper=.70,h_no=1.05,b_know=1.05,g_yeah=1.0,g_one=1.05),pan=dict(h_wallet=-.2,b_shall=.2,h_please=-.2,h_yes=-.15,b_chopin=.15),through=dict(g_yeah=lambda v:v*np.interp(np.arange(len(v))/SR,(0,.9,2.1),(1,.75,.10)),b_know=lambda v:v,b_seven=lambda v:filt(v,60,4200)))
sl=lambda t,g=.5,p=0.:(put(fx,fade(nz(noise(.10,350,5200))*np.exp(-X(.10)*60),.0005,.02),t,g,p),wet(t,.22,g*.8,50,p))
cloth(W(2,3.05),.3,.15,.2); cloth(W(2,3.2),.3,.15,.2); wet(W(3,.15),.5,.5,40); wet(W(3,.55),.6,.45,30); 
[step(W(4)+.10+.49*k,.20,.6-.25*k) for k in range(3)]; creak(W(4,1.16),.12,.3,.1,200,320)
tl=W(5,.28)+.52; click(tl,.8,.1); thump(tl,.4); wet(tl,.25,.4,40); click(tl+.35,.4,.2)
swoosh(W(6,1.02),.25,.35,-.3); sl(W(6,1.2),.75,.1); swoosh(W(9,.86),.25,.35,-.3); sl(W(9,1.06),.85,.1); wet(W(9,1.5),.7,.35,26,.1)
x=X(.34); put(fx,fade(nz(noise(.34,900,8000))*(.55+.45*np.sign(np.sin(2*np.pi*62*x))),.004,.05),W(10,.78),.9); [cloth(W(10,.95)+.12*k,.25,.25,(-.6,.6)[k%2]) for k in range(4)]
put(fx,fade(np.sin(2*np.pi*np.cumsum(500+900*X(.09)/.09)/SR)*np.exp(-X(.09)*30),.002,.02),W(11,1.05),.35); wet(W(11,1.05),.08,.4,40); [pop(W(11)+t,.14,p,260) for t,p in((1.80,.1),(2.25,-.1))]
for k in range(9): creak(W(12,.05)+.143*2*k*.95,.13,.30,-.2,60,120); tick(W(12,.1)+.27*k,.16,900,-.2)
swoosh(W(14,.86),.22,.35,0); sl(W(14,1.02),.8,.1); wet(W(14,1.35),.5,.7,46,-.2); wet(W(14,2.0),.6,.3,24,-.2)
def steam(t,d,g): x=X(d); put(fx,fade(nz(noise(d,2200,12000))*(.8+.2*np.sin(2*np.pi*7*x)),.15,.15),t,g); put(fx,fade(np.sin(2*np.pi*np.cumsum(1500+700*np.clip(x/d,0,1)+30*np.sin(2*np.pi*6*x))/SR),.4,.1),t,g*.35)
steam(W(15),D(15),.16); steam(W(18),D(18),.10); steam(W(19),D(19),.06)
rumble(W(18,1.0),D(18)-1.0+.05,.35,1.5,.05); rumble(W(19),D(19)+.02,.65,.05,.05); rumble(W(20),D(20),.40,.05,.01)
def crack(t,g=1.): x=X(1.6); put(fx,fade(np.tanh(nz(noise(1.6,200,9000)*np.exp(-x*26)+.5*noise(1.6,40,700)*np.exp(-x*2.6))*3),.0005,.4),t,g)
for t in(W(19,.5),W(19,1.9),W(19,2.95)): crack(t,.8)
crack(W(20,.27),.35); crack(W(20,2.32),.3); snap(W(19,.45),.5); [click(W(19,1.0)+.23*k,.3,rng.uniform(-.7,.7)) for k in range(10)]
i=int(W(21)*SR); fx[i:]=fx[i:]*0
put(fx,fade(np.sin(2*np.pi*(1100+500*X(.06)/.06)*X(.06))*np.exp(-X(.06)*45),.001,.02),W(21,1.60),.55)          # pip
drip(W(22,2.65),.10)
air(W(23),.76,60,300,.12); explode(W(23,.75),1.25); x=X(3.2); put(fx,fade(nz(noise(3.2,60,2400))*np.exp(-x*.9),.01,.3),W(23,.78),.8); swoosh(W(24,.25),.9,.9); thump(W(24,.44),1.)
i=int(W(25)*SR); fx[i:]=0; vo[int(W(25)*SR):int(W(26)*SR)]=0
quiet(W(26),D(26)+1.0,13); quiet(W(27,2.0),1.5,14); quiet(W(30),D(30),15); wet(W(26),D(26),.09,9,.0)
x=X(1.0); put(fx,fade(np.sin(2*np.pi*np.cumsum(2600-1500*x**2)/SR)*x**2,.05,.004),W(27,.35),.30,-.3); put(fx,fade(nz(noise(1.0,100,1800))*x**3,.02,.004),W(27,.35),.9,-.3)
sl(W(27,1.34),.4); explode(W(27,1.35),1.3); snap(W(27,1.36),.5); wet(W(27,1.9),1.0,.25,20,-.2); put(fx,fade(nz(noise(1.2,3000,9000))*np.exp(-X(1.2)*1.5),.1,.3),W(27,2.1),.05,.2)
explode(W(28,.2),1.35); [click(W(28,.3)+rng.uniform(0,1.5),rng.uniform(.2,.6),rng.uniform(-.8,.8)) for _ in range(34)]; [tick(W(28,.25)+rng.uniform(0,.7),.18,rng.uniform(2800,5600),rng.uniform(-.8,.8)) for _ in range(26)]
[click(W(29,.1)+.55*k,.18,rng.uniform(-.6,.6)) for k in range(5)]; put(fx,fade(nz(noise(5.,2500,9000)),.2,.4),W(29),.02)
[creak(W(30,.1)+1.5*k,.7,.22,.0,18,34) for k in range(3)]; [cloth(W(30,.3)+1.1*k,.4,.06) for k in range(4)]; wet(W(30,.2),D(30)-.3,.10,8,.3); ding(W(30,3.3),.16,1760)
# ---- one mix, loud enough for a phone: the words on top
def env(b,w): e=np.abs(b).sum(1); return np.convolve(e,np.ones(w)/w,'same')
talk=np.convolve(np.clip(env(vo,3000)/.03,0,1),np.ones(3500)/3500,'same')[:,None]; dull=lambda b,f:np.stack([filt(b[:,k],20,f) for k in(0,1)],1)
sh=np.zeros((N,1)); i,j=int(W(20)*SR),int(W(21)*SR); k=int(.15*SR); sh[i:j]=1; sh[i-k:i,0]=np.linspace(0,1,k)            # the wide shot of the two gentlemen: his music, from far away
R0=room(orch,.7,.20)*.62+low_*.55; R0=R0*(1-sh)+dull(R0,650)*.55*sh; f_=fx*(1-.45*sh)
i=int(W(21)*SR); R0[i:int(W(22,1.4)*SR)]=0; i=int(W(25)*SR); R0[i:int(W(29)*SR)]=0
dry=room(vo,.30,.07); i,j=int(W(21)*SR),int(W(23)*SR); dry[i:j]=vo[i:j]
rest=R0*(1-.60*talk)+room(pno,.5,.16)*.62*(1-.68*talk); F_=room(f_,.35,.10); F_[int(W(21)*SR):int(W(23)*SR)]=fx[int(W(21)*SR):int(W(23)*SR)]; F_[int(W(25)*SR):int(W(26)*SR)]=0; rest=rest+F_*.95*(1-.62*talk); out=rest+dry*1.55
e=np.sqrt(np.convolve((out**2).sum(1),np.ones(2200)/2200,'same'))+1e-6; out*=np.minimum(1,(.34/e))[:,None]**.5; out=np.tanh(out*1.05); out[int(W(25,.05)*SR):int(W(26)*SR)]=0
out[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))[:,None]; raw=out.astype(np.float32).tobytes()
def loudness(p): r=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; r=r[r.rindex('Summary'):]; return float(re.search(r'I:\s+(-?[\d.]+)',r)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',r)[1])
g=0.
for _ in range(5):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',f'volume={g}dB,alimiter=limit=0.84:attack=4:release=60:level=false','-ar','48000',sys.argv[1]],input=raw,check=True); L,P=loudness(sys.argv[1]); print('loudness',L,'peak',P,'gain',round(g,2))
    if abs(L+14)<.15: break
    g+=-14-L
pres=lambda a:np.stack([filt(a[:,k],400,5000) for k in(0,1)],1); dB=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-6); vv=pres(dry*1.55); rr=pres(rest)
for s in SHOTS:
    i,j=int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR); on=np.abs(vv[i:j]).sum(1)>.03
    print(s['id'],s['name'],'words over the rest %.0f dB'%(dB(vv[i:j][on])-dB(rr[i:j][on])) if on.sum()>3000 else '','| level %.0f'%dB(out[i:j]),flush=True)
