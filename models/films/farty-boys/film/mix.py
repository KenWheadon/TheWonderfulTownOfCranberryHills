"""mix.py OUT.wav : FARTY BOYS soundtrack. The singers come from song.py (out/song.npz), the spoken lines from vo/, and the band is played here.
120 beats a minute, C major. The tuba part is not a tuba."""
import sys; from sound import *; import sound as Z
from shots import SONG0,ID
from song import START_V,U
from scipy.signal import resample_poly
import json
B=.5; bus=lambda:np.zeros((N,2)); drums,low_,keys,vox=bus(),bus(),bus(),bus(); V0=[SONG0+x for x in START_V]; BR=V0[1]+16.; END=V0[2]+15.   # END: the last BOYS
S1=lambda name,t=0:START[ID[name]]+t
# ---- instruments
def drum_(f0,f1,k,d,nzq=0.,lo=800,hi=9000): x=X(d); return fade((np.sin(2*np.pi*np.cumsum(f0*np.exp(-x*k)+f1)/SR)+nzq*nz(noise(d,lo,hi))*np.exp(-x*k*.8))*np.exp(-x*8/d*.8),.001,.02)
KICK=np.tanh(drum_(170,46,30,.34)*1.8+.25*nz(noise(.34,1500,6000))*np.exp(-X(.34)*200)); c_=X(.24); CLAP=fade(filt(sum(np.where(c_>=d,1,0)*rng.normal(size=len(c_))*np.exp(-np.maximum(0,c_-d)*q) for d,q in((0,220),(.011,220),(.022,24))),900,7500),.0005,.03); CLAP=nz(CLAP)
SNARE=nz(nz(noise(.22,900,9000))*np.exp(-X(.22)*19)+.6*np.sin(2*np.pi*195*X(.22))*np.exp(-X(.22)*22)); HAT=nz(noise(.05,6500,15000))*np.exp(-X(.05)*75); OPEN=fade(nz(noise(.20,6000,15000))*np.exp(-X(.20)*13),.001,.03); CRASH=nz(noise(1.7,3200,14000)*np.exp(-X(1.7)*2.6)); STICK=fade(nz(np.sin(2*np.pi*2450*X(.06))+.6*np.sin(2*np.pi*3700*X(.06)))*np.exp(-X(.06)*95),.0003,.01)
COW=fade((np.sign(np.sin(2*np.pi*562*X(.20)))+np.sign(np.sin(2*np.pi*845*X(.20))))*np.exp(-X(.20)*17),.001,.03); COW=nz(band(COW,900,900))
def tom(f): return drum_(f*.8,f*.6,14,.30)
def parp(m,d,r=26.,end=-1.5,seed=0,airy=.12):
    """a note from the lower brass section, in a manner of speaking: a buzz that flaps, bends down at the end and is a little out of breath"""
    q=np.random.default_rng(seed); x=X(d); n=len(x); f=hz(m)*2**((.8*np.exp(-x*30)+end*np.clip((x/d-.65)/.35,0,1)**1.5+.12*np.convolve(q.normal(size=n//400+3),np.ones(3)/3,'same')[np.minimum(np.arange(n)//400,n//400+2)])/12); p=np.cumsum(f)/SR; saw=2*(p%1)-1; sq=np.sign(np.sin(2*np.pi*p)-.35)
    fl=r*(1+.25*np.sin(2*np.pi*3.1*x+seed)-.35*x/d); flap=.5+.5*np.clip(1.6*np.sin(2*np.pi*np.cumsum(fl)/SR)+.5,-1,1); a=filt(np.tanh((saw+.6*sq)*1.6)*(.30+.70*flap),70,2300); a=nz(a)+.5*nz(band(a,420,160))+airy*nz(noise(d,500,4000))*flap+.55*np.sin(2*np.pi*p)
    return fade(nz(a)*(1-.35*x/d),.006,.05)
def stab(ms,d=.16):
    x=X(d); o=0
    for m in ms:
        for c in(-.07,.07): p=hz(m+c)*x; o=o+(2*(p%1)-1)
    return fade(nz(filt(o,220,4200))*np.exp(-x*7),.003,.04)
def lead(m,d,m0=None): x=X(d); b=m+((m0 or m)-m)*np.exp(-x*30)+.22*np.clip((x-.18)/.15,0,1)*np.sin(2*np.pi*5.8*x); p=np.cumsum(hz(b))/SR; return fade(nz(filt((2*(p%1)-1)+.8*np.sign(np.sin(2*np.pi*p*1.003)),260,5200)),.008,.06)
# ---- eight bars
CHORDS=[(36,(60,64,67)),(33,(57,60,64)),(41,(57,60,65)),(43,(59,62,67)),(33,(57,60,64)),(41,(57,60,65)),(43,(59,62,67)),(43,(59,62,65))]
RIFF=((0,.42,0),(.75,.20,0),(1.5,.40,0),(2.5,.22,7),(3.,.30,12),(3.5,.22,7))
def groove(t0,bars,first=0,k=1.,parts='kchbsw',fill=True):
    for i in range(bars):
        t=t0+i*4*B; root,ch=CHORDS[(first+i)%8]
        for b in range(4):
            if 'k' in parts: put(drums,KICK,t+b*B,.95*k)
            if 'c' in parts and b%2: put(drums,CLAP,t+b*B,.50*k,.08); put(drums,SNARE,t+b*B,.42*k,-.05)
            if 'h' in parts: put(drums,HAT,t+b*B,.13*k,.3); put(drums,HAT,t+(b+.25)*B,.07*k,.3); put(drums,OPEN,t+(b+.5)*B,.20*k,.3); put(drums,HAT,t+(b+.75)*B,.08*k,.3)
            if 's' in parts: put(keys,stab(ch),t+(b+.5)*B,.22*k,-.25 if b%2 else .25)
            if 'w' in parts and b in(0,3): put(drums,COW,t+(b+(.5 if b==3 else 0))*B,.11*k,-.4)
        if 'b' in parts:
            for j,(b,d,u) in enumerate(RIFF): r=root if root>=36 else root; put(low_,parp(r+(u if r+u<53 else 0),d,24+4*(j%3),seed=i*7+j),t+b*B,.42*k,0)
    if 'k' in parts: put(drums,CRASH,t0,.30*k,-.2)
    if fill: [put(drums,tom(f),t0+bars*4*B-B*(1-.25*q),.40*k,-.3+.2*q) for q,f in enumerate((210,170,130,100))]
# count-in
for q in range(4): put(fx,STICK,S1('Four clicks',.5*q),.55,.1)
[put(drums,tom(f),V0[0]-.375+.125*q,.4,-.2+.2*q) for q,f in enumerate((190,150,110))]
groove(V0[0],4,0,.92,'kcb'); groove(V0[0]+8,4,4,.95,'kchb')
groove(V0[1],8,0,1.)
groove(BR,2,0,.62,'kcb',False); groove(BR+4,1,2,.62,'kb',False); groove(BR+6,1,3,.8,'kchbs')      # room for him to talk
groove(V0[2],7,0,1.06); put(drums,CRASH,V0[2],.3,.3)
for q in range(3): put(drums,KICK,V0[2]+14+q*B if q<2 else END,1.); q<2 and (put(drums,SNARE,V0[2]+14+(q+.5)*B,.5),put(keys,stab(CHORDS[7][1]),V0[2]+14+(q+.5)*B,.25))
[put(low_,parp(43-q%2*0,.20,30,seed=q),V0[2]+14+q*.25,.45) for q in range(4)]
put(drums,CRASH,END,.5,-.2); put(drums,CRASH,END,.4,.3); put(low_,parp(36,.55,24,end=-3),END,.6); put(keys,stab((60,64,67,72,76),.5),END,.45); put(drums,SNARE,END,.5)
# a horn line that answers him, and one that lifts the last verse
for v,g in((1,.8),(2,1.)):
    for b,m,d in((2.6,72,.3),(3.,76,.3),(6.6,72,.3),(7.,69,.3),(11.8,69,.2),(12.,72,.2),(12.5,74,.2),(13.,79,.9),(18.2,72,.25),(18.6,76,.25),(26.,74,.25),(26.5,71,.25)): put(keys,lead(m,d*.5+.06,m-1),V0[v]+b*B,.10*g,.35)
[put(keys,strs(m,1.95),V0[2]+i*2,.10,p) for i in range(7) for m,p in zip([q+12 for q in CHORDS[i][1]],(-.5,0,.5))]
# ---- the singers
J=np.load(H+'/../out/song.npz'); up=lambda k:resample_poly(J[k].astype(float),147,80)
def presence(v): f=np.fft.rfftfreq(len(v),1/SR); return np.fft.irfft(np.fft.rfft(v)*10**(np.interp(f,(0,90,140,300,1800,2600,5200,9000,16000),(-40,-14,0,0,1,5,5,3,0))/20),len(v))
def squash(v,th=.10,r=.45): e=np.sqrt(np.convolve(v**2,np.ones(900)/900,'same'))+1e-6; return v*np.minimum(1,(th/e)**r)
for k,g,p in(('n',1.9,0),('n2',.34,-.6),('n3',.34,.6),('k',.85,-.32),('j',.55,.34),('g',.28,-.8),('h',.38,.15),('i',.20,.8),('m',.28,.55)): put(vox,squash(presence(up(k))),SONG0,g,p)
ec=np.roll(vox,int(.375*SR),0)*.13+np.roll(vox,int(.75*SR),0)*.05; ec[:int(V0[0]*SR)]=0; vox+=ec[:,::-1]
hit=int((END+.62)*SR); 
for b_ in(drums,low_,keys,vox): k_=int(.35*SR); b_[hit:hit+k_]*=np.linspace(1,0,k_)[:,None]; b_[hit+k_:]=0
# ---- before and after
voices(gain=dict(n_song=0,k_song=0,j_song=0,k1=1.3,n1=1.1,k2=1.15,s1=1.35,k3=1.3,s2=1.05),pan=dict(k1=.15,k2=.15,k3=-.1),through=dict(n0=mega))
crowd(0,E(ID['Exactly as loud']),.26,None,.02); crowd(S1('A noise complaint'),E(ID['A noise complaint']),.10,mid,.03); siren(.2,5.2,.020,-.5)
x=X(2.2); put(fx,fade((np.sin(2*np.pi*410*x)+.6*np.sin(2*np.pi*623*x)+.3*np.sin(2*np.pi*1190*x))*np.exp(-x*1.6)*(1+.4*np.sin(2*np.pi*6*x)),.002,.3),S1('But I wrote a song',.0),.10)
air(S1('But I wrote a song'),6.,40,400,.03); [cloth(S1('One verse',t),.25,.06,p) for t,p in((.25,.2),(.4,-.2))]
cloth(S1('Woo',1.5),.2,.18); [thump(S1('Patrol car',.5*q),.55) for q in range(4)]; [creak(S1('Patrol car',.25+.5*q),.22,.16,0,30,50) for q in range(4)]; siren(S1('Patrol car'),2.,.03,.3); siren(V0[2],12.,.012,-.6)
[step(S1('He arrives',.1+.42*q),.22,-.3) for q in range(4)]
a=S1('Quiet'); air(a-.3,E(ID['Withdrawn'])-a+.2,40,500,.03,.12); crickets(a+.2,2.9,.012); t_=a+1.42
p_=parp(45,.62,19,end=-7,seed=11,airy=.35)*np.linspace(1,.55,int(.62*SR)); put(fx,p_,t_,1.05); put(fx,fade(parp(50,.10,17,end=4,seed=4),.01,.04),t_+.72,.55)
[cloth(S1('Everybody looks',t),.35,.12,p) for t,p in((.3,-.3),(.45,.2),(.7,.05))]; creak(S1('Everybody looks',.35),.9,.12,0,14,24); crickets(S1('Everybody looks'),2.,.014,5); crickets(S1('Withdrawn'),4.9,.012,8); siren(S1('Withdrawn',.3),4.4,.006,-.6,.4)
t_=S1('Farty Boys'); noir(t_,3.6,1.2,0,1.2); hush(t_+3.6); put(mu,parp(36,.5,22,end=-4,seed=21),t_+3.62,.75)
# ---- one mix, loud enough for a phone: the words on top, everything else makes room
def env(b,w): e=np.abs(b).sum(1); return np.convolve(e,np.ones(w)/w,'same')
sung=np.clip(env(vox,5000)/.10,0,1)[:,None]; talk=np.convolve(np.clip(env(vo,3000)/.03,0,1),np.ones(3500)/3500,'same')[:,None]
band_=drums*.62*(1-.22*sung)+low_*.72*(1-.34*sung)+room(keys,.4,.15)*1.25*(1-.42*sung); talkcut=1-.72*talk
out=band_*talkcut+room(vox,.45,.11)*.92*(1-.65*talk)+room(np.stack([loud,np.roll(loud,int(.011*SR))],1),.5,.2)*(1-.72*talk)+room(fx,.4,.16)*.8*(1-.5*talk)+room(mu,.3,.1)*.6+room(vo,.35,.09)*1.35
rest=(band_*talkcut+(loud[:,None])*(1-.72*talk)+fx*.8)
e=np.sqrt(np.convolve((out**2).sum(1),np.ones(2200)/2200,'same'))+1e-6; out*=np.minimum(1,(.32/e))[:,None]**.5; out=np.tanh(out*1.05)
out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]; raw=out.astype(np.float32).tobytes()
import re
def loudness(p): r=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; r=r[r.rindex('Summary'):]; return float(re.search(r'I:\s+(-?[\d.]+)',r)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',r)[1])
g=0.
for _ in range(5):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',f'volume={g}dB,alimiter=limit=0.84:attack=4:release=60:level=false','-ar','48000',sys.argv[1]],input=raw,check=True); L,P=loudness(sys.argv[1]); print('loudness',L,'peak',P,'gain',round(g,2)); 
    if abs(L+14)<.15: break
    g+=-14-L
def pres(a): return np.stack([filt(a[:,k],400,5000) for k in(0,1)],1)
dB=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-6); vv=pres(room(vox,.45,.11)*.92+vo*1.35); rr=pres(rest)
for s in SHOTS:
    i,j=int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR); on=np.abs(vv[i:j]).sum(1)>.03
    print(s['id'],s['name'],'words over the band %.0f dB'%(dB(vv[i:j][on])-dB(rr[i:j][on])) if on.sum()>3000 else '')
