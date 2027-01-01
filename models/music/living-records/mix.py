"""mix.py OUT.wav : the band of Living Records, every instrument made here in code, and the finished song. Needs the singers from sing.py (out/*.npy).
A small shop band: double bass, brushes, piano, vibraphone, muted trumpet, and the record it is all pressed on. The record has opinions: see NEEDLE."""
import sys,os,re,subprocess,numpy as np
from scipy.signal import butter,sosfiltfilt,resample_poly,fftconvolve
from score import *
H=os.path.dirname(os.path.abspath(__file__)); SR=44100; LEN=PRE+at(END)+(0 if FILM else 1.); N=int(LEN*SR); rng=np.random.default_rng(33)
X=lambda d:np.arange(int(d*SR))/SR; hz=lambda m:440*2**((np.asarray(m)-69)/12); nz=lambda v:v/(abs(v).max()+1e-9); Q=lambda b:PRE+at(b); bus=lambda:np.zeros((N,2))
def filt(v,a,b): return sosfiltfilt(butter(2,[a,min(b,SR*.49)],'band',fs=SR,output='sos'),v,axis=0)
def fade(v,a=.003,b=.03): v=v.copy(); i,j=max(1,int(a*SR)),max(1,int(b*SR)); v[:i]*=np.linspace(0,1,i); v[-j:]*=np.linspace(1,0,j); return v
def put(B,v,t,g=1.,pan=0.):
    i=int(t*SR); v=v[max(0,-i):]; i=max(0,i); v=v[:max(0,N-i)]; a=(pan+1)*np.pi/4; B[i:i+len(v),0]+=v*g*np.cos(a)*1.414; B[i:i+len(v),1]+=v*g*np.sin(a)*1.414
noise=lambda d,a,b:filt(rng.normal(size=int(d*SR)),a,b)
# ---- instruments
def bass(m,d): x=X(d+.15); p=np.cumsum(hz(m)*(1+.015*np.exp(-x*30)))/SR; return fade(nz(np.sin(2*np.pi*p)+.6*np.sin(4*np.pi*p)*np.exp(-x*5)+.28*np.sin(6*np.pi*p)*np.exp(-x*8)+.12*noise(d+.15,300,2500)*np.exp(-x*60))*np.exp(-x*2.3),.003,.07)
def piano(ms,d,soft=0): x=X(d+.25); k0=2.2 if not soft else 3.2; return fade(sum(sum(np.sin(2*np.pi*hz(m+c)*k*np.sqrt(1+.0004*k*k)*x)*np.exp(-x*(1.6+1.1*k))/k**(1.15+.3*soft) for k in range(1,8)) for m in ms for c in(-.03,.035))/len(ms)/k0,.002,.12)
def vibe(m,d): x=X(d+.5); return fade((np.sin(2*np.pi*hz(m)*x)*np.exp(-x*1.7)+.28*np.sin(2*np.pi*hz(m)*4*x)*np.exp(-x*7)+.06*np.sin(2*np.pi*hz(m)*10*x)*np.exp(-x*22))*(1+.28*np.sin(2*np.pi*5.1*x)),.002,.2)
def horn(m,d,wah=0):
    """a trumpet with a mute in it"""
    x=X(d); p=np.cumsum(hz(m-.9*np.exp(-x*26)+.20*np.sin(2*np.pi*5.3*x)*np.clip(x*3-.9,0,1)))/SR; v=2*(p%1)-1; a=filt(v,500,2600); b=filt(v,300,1100); w=np.clip(np.sin(np.pi*np.clip(x/d,0,1)),0,1)[:] if wah else .6; return fade(nz(a*w+b*(1-w)+.03*noise(d,1500,6000))*np.clip(x/.035,0,1)*(1-.3*x/d),.006,.05)
KICK=fade(np.sin(2*np.pi*np.cumsum(70*np.exp(-X(.24)*30)+47)/SR)*np.exp(-X(.24)*14),.001,.03); SW=nz(noise(.26,1800,9000))*np.sin(np.pi*X(.26)/.26)**1.3; TAP=nz(noise(.11,1200,8000))*np.exp(-X(.11)*38); HAT=nz(noise(.05,6500,15000))*np.exp(-X(.05)*80); x=X(1.2); RIDE=fade(nz(nz(sum(np.sin(2*np.pi*f*x) for f in(3170,4230,5480,6790,8120)))*.5+nz(noise(1.2,5000,14000))*np.exp(-x*9))*np.exp(-x*4.5),.001,.2); x=X(2.2); CRASH=nz(noise(2.2,2800,14000)*np.exp(-x*2.3))
SNAP=nz(nz(noise(.14,1300,3200))*np.exp(-X(.14)*65))
dr,lo,ky,hn,vx,fx,tk=(bus() for _ in range(7))
def chord(b): return CH[CHORDS[int(b//2)]]
def play(b0,b1,parts,k=1.):
    """b bass, w walking bass, d brushes, p piano on the off beats, P piano held, v vibraphone, r ride, s snaps, c chorus drums"""
    for b in range(b0,b1):
        r,cd=chord(b); i=b%4; nr=chord(min(b+1,len(CHORDS)*2-1))[0]; h=b%2
        if 'b' in parts and h==0: put(lo,bass(r,.95),Q(b),.85*k); put(lo,bass(r-5 if r>40 else r+7,.2),Q(b+1+T),.45*k)
        if 'w' in parts: m=r if h==0 else (cd[1] if cd[1]-12<r+8 and 0 else (r+7 if r<41 else r-5)); m=m if h==0 or b%8!=7 else nr+1; put(lo,bass(m,.46),Q(b),.85*k); i==3 and put(lo,bass(m,.14),Q(b+T),.35*k)
        if 'd' in parts: put(dr,SW,Q(b)-.04,(.15,.22)[h]*k,.25); put(dr,TAP,Q(b),.05+.17*h*k,-.1); h and put(dr,TAP,Q(b+T),.07*k,.1); i==0 and put(dr,KICK,Q(b),.5*k)
        if 'c' in parts: put(dr,KICK,Q(b),(.55,.25)[h]*k); h and put(dr,TAP,Q(b),.4*k,.05); h and put(dr,HAT,Q(b),.16*k,-.3)
        if 'r' in parts: put(dr,RIDE,Q(b),.10*k,.45); h and put(dr,RIDE,Q(b+T),.065*k,.45)
        if 's' in parts and h: put(dr,SNAP,Q(b),.42*k,-.35); put(dr,SNAP,Q(b)+.011,.30*k,.35)
        if 'p' in parts: h and put(ky,piano(cd,.16),Q(b),.50*k,-.35); i==1 and put(ky,piano(cd,.12),Q(b+T),.34*k,-.35)
        if 'P' in parts and h==0: put(ky,piano([r+12,*cd],1.1,1),Q(b),.62*k,-.25)
        if 'v' in parts and h==0: [put(ky,vibe(m+(0 if m>60 else 12),1.),Q(b)+.02*j,.11*k,.4) for j,m in enumerate(cd[1:])]
def tune(L,g=.16,pan=.3,f=horn): [put(hn if f is horn else ky,f(m,at(d)),Q(b),g,pan) for b,m,d in L]
# ---- the arrangement
play(0,16,'wsd'); play(16,48,'wsd'); play(32,48,'p',.8); play(48,96,'wpdcr'); play(96,100,'wsd'); play(104,120,'wpds'); play(120,136,'wds',.9); play(136,137,'wpdcr')
play(140,156,'b',.9); play(140,156,'s',.8); play(156,180,'bPv',.95); play(156,180,'s',.45)
play(190,192,'P',1.); play(192,216,'wpdcr',1.1); play(216,CUT,'wpdcr',1.18)
for b in(48,64,80,192,208,216,224): put(dr,CRASH,Q(b),.20 if b<190 else .27,.3); put(dr,KICK,Q(b),.5)
for b0 in(47,191): [put(dr,TAP,Q(b0+i/3),.18+.13*i,.2-.2*i) for i in range(3)]
fill=lambda o,L:[(o+b,m,d) for b,m,d in L]
tune(fill(0,[(1,74,.5),(1+T,77,.3),(2,76,.6),(3,74,.9),(5,70,.5),(5+T,74,.3),(6,69,1.6)]),.13)
for o,e in((16,99),(104,20)): tune(fill(o,[q for q in [(6+T,69,.3),(7,70,.5),(14+T,74,.3),(15,70,.5),(15+T,67,.3),(22+T,73,.3),(23,76,.6),(30+T,69,.3),(31,70,.6)] if q[0]<e]),.12)
tune(fill(48,[(3,72,.5),(3+T,74,.3),(7,77,.5),(7+T,74,.3),(14+T,69,.3),(15,72,.7),(19,72,.5),(19+T,74,.3),(23,79,.7),(30+T,67,.3),(31,70,.7),(37,74,1.2),(38+T,72,.3),(39,70,.7),(45,69,.5),(45+T,72,.3),(46,77,1.2)]),.13)
tune(fill(192,[(6+T,71,.3),(7,74,.7),(14+T,69,.3),(15,72,.7),(22+T,74,.3),(23,76,.7),(30+T,74,.3),(31,79,.7),(38+T,76,.3),(39,79,.7)]),.14)
tune([(164+6,77,2),(156+6,74,2),(172+6,76,1.6)],.07,.45,vibe)
put(ky,piano((36,48,58,60,64,67),2.6,1),Q(180),.7,-.25)                # and here she sings all she knows
# the records hum what they just heard. They should not
def hum(m,d): x=X(d); p=np.cumsum(hz(m+.25*np.sin(2*np.pi*5.2*x)*np.clip(x*3-.5,0,1)-.5*np.exp(-x*20)))/SR; return fade(filt(2*(p%1)-1,110,520)+.25*filt(2*(p%1)-1,900,1300),.05,.07)
for b,m,d in((0,69,.6),(T,69,.3),(1,72,.9),(2,69,1.1)): [put(vx,nz(hum(m+c,at(d)+.03)),Q(96+b),.10,p) for c,p in((0,.45),(-4 if m==72 else -4,-.45),(-12,.1))]
# ---- the singers
def presence(v): f=np.fft.rfftfreq(len(v),1/SR); return np.fft.irfft(np.fft.rfft(v)*10**(np.interp(f,(0,70,110,300,1800,2600,5200,9000,16000),(-40,-10,0,0,1,5,7,5,1))/20),len(v))
def squash(v,th=.09,r=.5): e=np.sqrt(np.convolve(v**2,np.ones(1200)/1200,'same'))+1e-6; return v*np.minimum(1,(th/e)**r)
def load(n): return resample_poly(np.load(f'{H}/out/{n}.npy').astype(float),147,80)
def cut(v,b): i=int(at(b)*SR); w=int(.015*SR); v=v.copy(); v[i-w:i]*=np.linspace(1,0,w); return i,v
vd=load('song_v'); i,vd=cut(vd,CUT); vd[i:]=0; void=bus(); put(void,squash(presence(vd)),PRE,1.9)
for w,g,p in(('s',.95,.55),('a',.80,-.55),('t',.85,.28),('b',.95,-.25)):
    v=load('song_'+w); i,v=cut(v,CUT2); v[i:int(at(190)*SR)]=0; v[int(at(118)*SR):int(at(135.5)*SR)]*=.22; v[int(at(207)*SR):int(at(215.8)*SR)]*=.50; put(vx,squash(presence(v)),PRE,g,p)
talk=bus()
for n,b,_ in SAY: v=squash(presence(nz(load(n))*.5),.10,.5); put(talk,v,Q(b),2.0)
# ---- the record: crackle, and the needle
def crackle(t0,t1,g=1.):
    d=t1-t0; put(tk,noise(d,300,7000),t0,.0035*g)
    for t in np.cumsum(rng.exponential(1/13,int(d*14))): t<d-.05 and put(tk,nz(noise(.004,1500,9000)),t0+t,g*.05*min(3,rng.pareto(2.6)**.8),rng.uniform(-.6,.6))
def thump(t,g): x=X(.16); put(fx,np.sin(2*np.pi*np.cumsum(60*np.exp(-x*20)+48)/SR)*np.exp(-x*26),t,g); put(fx,nz(noise(.03,900,6000))*np.exp(-X(.03)*120),t,g*.5)
def scratch(t,g=.5): d=.34; x=X(d); sp=np.interp(x,(0,.05,.10,.16,.24,d),(.3,2.4,.5,2.8,1.2,.1)); s=nz(noise(3*d,350,4200)); v=np.interp(np.cumsum(sp),np.arange(len(s)),s); put(fx,fade(nz(filt(v,300,7000))*np.minimum(1,sp/2),.004,.06),t,g)
ENDN=Q(CUT)+.36
NDL=2.15 if FILM else .55; thump(NDL,.5); crackle(NDL+.05,Q(CUT)+.02); scratch(Q(CUT2)-.02,.42); scratch(Q(CUT)-.02,.5); thump(ENDN+.2,.35)
for k in range(9): t=ENDN+.9+1.8*k; t<(Q(244.6) if FILM else LEN-1.2) and (crackle(t-.1,min(t+1.7,LEN-.3),.55),put(fx,nz(noise(.012,500,3500)),t,.10),put(fx,nz(noise(.012,400,2500)),t+.07,.06))
if not FILM: thump(Q(END)-.9,.45)                     # the arm goes back, and the lamp goes out
if not FILM: put(fx,nz(noise(.02,1200,7000))*np.exp(-X(.02)*200),Q(END)-.15,.35)
else: sys.path.insert(0,FILM); import effects; effects.add(globals())        # what is seen in the film is heard: doors, jars, a goat
# ---- NEEDLE: where the band stops
g=np.ones(N)
def stop(a,b): i,j=int(Q(a)*SR),int(Q(b)*SR); w=int(.03*SR); g[i:i+w]*=np.linspace(1,0,w); g[i+w:j]=0
stop(100,103.9); stop(CUT2,139.9); stop(CUT,END+2)
for b in(183.5,): i=int(Q(b)*SR); j=int(Q(189.9)*SR); w=int(.8*SR); g[i:i+w]*=np.linspace(1,0,w); g[i+w:j]=0
# ---- the room
def room(B,d,g_): n=int(d*SR); e=np.exp(-np.arange(n)/SR*6.9/d); o=np.stack([fftconvolve(B[:,k],filt(rng.normal(size=n),250,5500)*e)[:N] for k in(0,1)],1); return B+o/(np.sqrt((o**2).mean())+1e-9)*np.sqrt((B**2).mean())*g_
band=(dr*.62+lo*.72+room(ky,1.1,.35)*.95+room(hn,1.2,.35)*.95)*g[:,None]
e=lambda B,w:np.convolve(abs(B).sum(1),np.ones(w)/w,'same'); sung=np.clip(e(void,6000)/.10,0,1)[:,None]; said=np.clip(e(talk,6000)/.06,0,1)[:,None]
lows=filt(band,20,900); band=lows+(band-lows)*(1-.50*sung); band*=(1-.28*sung)*(1-.45*said); back=room(vx,1.3,.45)*(1-.55*sung)
band=.5*(band+band[:,::-1]*.35+band*.3)+0; void=room(void,1.5,.30); talk=room(talk,.9,.20)
mixd=band*1.25+back*.92+void+talk*1.05+fx*.9+tk*1.
L=filt(mixd,35,13500); en=np.sqrt(np.convolve((L**2).sum(1),np.ones(3000)/3000,'same'))+1e-6; L*=np.minimum(1,(.34/en))[:,None]**.45; L=np.tanh(L*1.05); w=int(.4*SR); L[-w:]*=np.linspace(1,0,w)[:,None]
def loud(p): r=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; r=r[r.rindex('Summary'):]; return float(re.search(r'I:\s+(-?[\d.]+)',r)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',r)[1])
raw=L.astype('<f4').tobytes(); G=0.
for _ in range(5):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',f'volume={G}dB,alimiter=limit=0.84:attack=4:release=60:level=false','-ar','44100',sys.argv[1]],input=raw,check=True); l,p=loud(sys.argv[1]); print('loudness',l,'peak',p)
    if abs(l+14)<.2: break
    G+=-14-l
pr=lambda a:filt(a,400,5000); db=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-7); A_,B_=pr(void+talk),pr(mixd-void-talk*1.05)
for a,b,t in sorted([(n[0][0],n[-1][0]+n[-1][1],t) for t,n,_ in VOID]+[(b,b+3,t) for _,b,t in SAY]): i,j=int(Q(a)*SR),int(Q(min(b,CUT) if a<CUT else b)*SR); print('%-42s words over the band %3.0f dB'%(t,db(A_[i:j])-db(B_[i:j])))
