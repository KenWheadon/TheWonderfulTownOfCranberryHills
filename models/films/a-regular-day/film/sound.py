"""sound.py OUT.wav : the whole soundtrack, synthesised, plus the two recorded voices (audio/*.mp3)"""
import sys,os,subprocess,wave,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import SHOTS
import imageio_ffmpeg; FF=imageio_ffmpeg.get_ffmpeg_exe()
R=44100; A=os.environ.get('AUDIO',os.path.expanduser('~/w/audio/')); rng=np.random.default_rng(5)
T={};t=0
for S in SHOTS: T[S['id']]=t; t+=S['s']
N=int((t+.5)*R); mix=np.zeros((N,2)); wet=np.zeros(N)
def put(at,x,g=1.,pan=0.,rev=.15):
    i=int(at*R); x=x[:max(0,N-i)]; j=max(0,-i); x=x[j:]; i=max(0,i); a=(pan+1)*np.pi/4; mix[i:i+len(x),0]+=x*g*np.cos(a)*1.41; mix[i:i+len(x),1]+=x*g*np.sin(a)*1.41; wet[i:i+len(x)]+=x*g*rev
def tt(s): return np.arange(int(s*R))/R
def band(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); X*=1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4); return np.fft.irfft(X,len(x))
def noise(s,lo,hi): x=band(rng.normal(size=int(s*R)),lo,hi); return x/np.abs(x).max()
def env(s,a,d): u=tt(s); return np.minimum(1,u/a)*np.exp(-u/d)
def fade(x,a,b): n=len(x); u=np.arange(n)/R; return x*np.minimum(1,u/a)*np.minimum(1,(n/R-u)/b)
def koto(f,s=2.6,bend=0,br=.5):
    """a plucked silk string"""
    n=int(s*R); p=int(R/f); b=rng.uniform(-1,1,p); k=np.exp(-2*np.pi*np.arange(p)*0); b=b-np.roll(b,int(p*.17)); o=np.zeros(n); o[:p]=b; g=.9965
    for i in range(p,n,p): m=min(p,n-i); q=o[i-p:i]; o[i:i+m]=(g*(br*q+(1-br)*np.roll(q,1)))[:m]
    if bend: u=tt(s); o=np.interp(np.arange(n)+bend*p*3*np.sin(2*np.pi*5*u)*np.exp(-((u-.6)/.4)**2),np.arange(n),o)
    return o*np.exp(-tt(s)/1.3)*.5
def flute(f,s,vib=5.2):
    u=tt(s); v=1+.008*np.sin(2*np.pi*vib*u)*np.minimum(1,u/.6); ph=2*np.pi*np.cumsum(f*v*(1-.03*np.exp(-u/.05)))/R; x=np.sin(ph)+.28*np.sin(2*ph)+.10*np.sin(3*ph)+.16*noise(s,f*.8,f*3); return fade(x,.10,.25)*.35
def taiko(s=1.4,f=62): u=tt(s); return np.sin(2*np.pi*(f*u+18*(1-np.exp(-u/.05))*.35))*np.exp(-u/.35)+.3*noise(s,80,900)*np.exp(-u/.03)
def splash(s=.9): return noise(s,500,6500)*env(s,.01,.16)+.5*noise(s,180,900)*env(s,.02,.22)
def drip(f=900): u=tt(.18); return np.sin(2*np.pi*(f*u+1800*u*u))*np.exp(-u/.03)
def whoosh(s=.45,lo=400,hi=3000): u=np.linspace(0,1,int(s*R)); return noise(s,lo,hi)*np.sin(np.pi*u)**2
def poof(): u=tt(1.6); x=noise(1.6,90,2600)*env(1.6,.012,.32)+.7*np.sin(2*np.pi*(95*u-22*u*u))*np.exp(-u/.16); sp=sum(np.where(u>d,np.sin(2*np.pi*f*(u-d))*np.exp(-np.maximum(0,u-d)/.22),0)*.09 for d,f in zip(np.linspace(.08,.7,9),(1568,2093,1760,2637,2349,3136,2794,3520,4186))); return x+sp
def step(g=1): return noise(.16,120,1400)*env(.16,.004,.035)*g
def clop(): u=tt(.14); return np.sin(2*np.pi*170*u)*np.exp(-u/.02)*.7+noise(.14,200,1700)*np.exp(-u/.025)*.5
def ting(f=3100,s=.8): u=tt(s); return sum(np.sin(2*np.pi*f*k*u)*np.exp(-u/(.25/k))/k for k in(1,1.51,2.27,2.9))*.4
def plop(f=420): u=tt(.14); return np.sin(2*np.pi*(f*u-900*u*u))*np.exp(-u/.03)+noise(.14,200,1500)*np.exp(-u/.012)*.5
def moo(s=1.5):
    u=tt(s); f=118+26*np.sin(np.pi*np.minimum(1,u/s))-20*u/s; ph=np.cumsum(f)/R; x=2*(ph%1)-1; o=.45+.55*np.sin(np.pi*np.minimum(1,u/s))**.7; return fade((band(x,90,420)+o*.7*band(x,420,900)),.15,.4)*.9
def bird(k):
    f=2600+500*(k%4); o=np.zeros(int(.9*R))
    for i in range(2+k%4): u=tt(.11); x=np.sin(2*np.pi*(f*u+(2400-900*(i%2))*u*u*(1 if k%2 else -1)))*np.sin(np.pi*u/.11)**2; j=int(i*.16*R); o[j:j+len(x)]+=x
    return o*.5
def voice(fn):
    p=subprocess.run([FF,'-v','error','-i',A+fn,'-ac','1','-ar',str(R),'-f','s16le','-'],capture_output=True).stdout; x=np.frombuffer(p,np.int16)/32768.; return x/np.abs(x).max()
E=lambda s:T[f'S{s:02d}']
# ---- places
def bed(a,b,x,g): 
    s=b-a; put(a-.3,fade(x(s+.6),.5,.5),g,0,.05)
garden=[(0,E(14)),(E(23),t)]
for a,b in garden:
    bed(a,b,lambda s:noise(s,250,1500)*(1+.4*np.sin(tt(s)*1.1)),.035); bed(a,b,lambda s:noise(s,900,4200)*(.7+.3*np.sin(tt(s)*2.3)),.012)
    k=a+.8
    while k<b-1: put(k,bird(int(rng.integers(12))),.05,rng.uniform(-.9,.9),.8); k+=rng.uniform(.9,2.6)
    k=a+3.
    while k<b: put(k,plop(300),.30,.5,.6); k+=9.5   # bamboo knocker
bed(E(14),E(15),lambda s:noise(s,200,1200),.05)
bed(E(15),E(22),lambda s:noise(s,180,900)*(1+.3*np.sin(tt(s)*3)),.05); bed(E(22),E(23),lambda s:noise(s,200,1000),.045)
for k in np.arange(E(22),E(23)+5,.055): put(k,np.sin(2*np.pi*4300*tt(.03))*np.sin(np.pi*tt(.03)/.03)**2*(.5+.5*np.sin(k*4)),.010,.6,.2)   # crickets
# ---- actions
put(E(2)+2.1,noise(1.3,300,2600)*np.sin(np.pi*np.linspace(0,1,int(1.3*R)))**2,.12)
for i in range(8): put(E(3)+.1+i*.66,step(),.30,-.4+.1*i)
for d in(1.0,2.4): put(E(5)+d,drip(700+200*d),.12,.3,.6)
for i in range(4): put(E(6)+.5+.8*i,drip(500+130*i),.08,-.5+.3*i,.6)
put(E(7)+.95,splash(),.55,0,.3); put(E(7)+1.26,splash(1.1),.8,0,.3)
for i in range(9): put(E(7)+1.7+i*.18,noise(.09,300,2500)*env(.09,.005,.02),.22); put(E(7)+1.8+i*.17,drip(800+90*(i%4)),.09,.2,.5)
put(E(8)+.55,whoosh(.5,200,1500),.3)
for i in range(7): put(E(8)+1.08+i*.135,whoosh(.14,1500,9000),.38,(-1)**i*.5); put(E(8)+1.12+i*.135,ting(2700+240*(i%3),.5),.13,(-1)**i*.5,.5)
put(E(8)+2.0,poof(),.35)
for i in range(8): put(E(9)+.15+i*.17+.22,plop(330+40*i),.42,-.5+.13*i,.25)
for i in range(4): put(E(10)+.1+i*.55,step(),.3,-.3)
put(E(10)+1.02,voice('mail.mp3'),.62,-.05,.18)
for s,d in((11,.75),(17,.50),(17,1.0),(17,1.5)): put(E(s)+d-.18,whoosh(.5,500,4000),.6,.2,.2)
put(E(12),whoosh(1.3,300,1800),.35)
for s,d in((12,1.25),(18,.5),(19,.5),(20,.5)): put(E(s)+d,plop(260),.6,0,.1); put(E(s)+d+.22,noise(.10,500,3000)*env(.10,.01,.03),.12); put(E(s)+d+.45,noise(.10,500,3000)*env(.10,.01,.03),.10 if s==12 else 0)
for s,d in((13,.72),(18,.66),(19,.66),(20,.66)): put(E(s)+d,poof(),.8,0,.35)
put(E(13)+1.95,moo(),.55,.1,.35); put(E(23)+6.1,moo(1.0),.22,.5,.3)
for a,b,g in((E(14),E(16),.32),(E(22),E(23),.22)):
    for i,k in enumerate(np.arange(a,b,.35)): put(k,clop(),g*(1 if i%2 else .75),.15*(-1)**i,.1)
for i in range(9): put(E(22)+i*.60,step(),.2,-.2)
def crowd(s):
    x=np.zeros(int(s*R))
    for v in range(7):
        u=tt(s); f=rng.uniform(105,190)*(1+.12*np.sin(u*rng.uniform(4,8)+v)); y=band(2*((np.cumsum(f)/R)%1)-1,300,1500)*np.maximum(0,np.sin(u*rng.uniform(9,16)+v)*np.sin(u*rng.uniform(1.5,3)+v*2))**.6; x+=y
    return fade(x/np.abs(x).max(),.6,.3)
put(E(15)+.4,crowd(E(18)-E(15)-.4),.13,0,.5)
u=.85+.41
for d in(0,.29,.52): put(E(20)+u+d,plop(190),.55*(1-d),0,.2)
put(E(18)+1.2,noise(.8,200,1500)*np.sin(np.linspace(0,14,int(.8*R)))**2,.13)
put(E(21)+1.4,plop(380),.3); put(E(21)+1.45,ting(1900,.4),.10); put(E(21)+.45,step(),.25)
put(E(23)+.66,voice('chef.mp3'),.95,0,.10)
# ---- music: koto and bamboo flute, in the "in" scale on D
D=146.83; IN=[0,1,5,7,8]; note=lambda k:D*2**((IN[k%5]+12*(k//5))/12)
def phrase(at,L,g=.32):
    for d,k in L: put(at+d,koto(note(k),3.,bend=.012 if d%1 else 0),g,-.25+.05*k,.55)
phrase(.5,[(0,0),(.9,3),(1.5,4),(2.1,5),(3.4,3)]); put(1.4,flute(note(8),1.9),.16,.3,.9); put(3.5,flute(note(7),1.4),.13,.3,.9)
phrase(E(2)+1.3,[(0,5),(.5,6),(1.,8),(2.2,7)]); phrase(E(3)+.2,[(0,0),(.66,3),(1.32,5),(1.98,6),(2.64,8),(3.3,7),(3.96,5)]); put(E(3)+2.6,flute(note(10),2.2),.14,.3,.9)
phrase(E(4)+.2,[(0,2),(1.,5),(2.,4)],.28); put(E(4)+.6,flute(note(8),2.6),.15,.3,1.); phrase(E(5)+.3,[(0,5),(.8,7),(1.6,8),(2.6,10)],.26); phrase(E(6)+.2,[(i*.35,k) for i,k in enumerate((5,7,8,10,8,7,5,6))],.20)
put(E(7)+.95,taiko(),.6,0,.4)
for i in range(4): put(E(8)+.0+i*.25,taiko(.6,80),.25+.06*i,0,.3)
put(E(8)+2.05,taiko(),.7,0,.4); phrase(E(9)+.35,[(i*.17,k) for i,k in enumerate((5,6,7,8,9,10,11,12))],.24); phrase(E(10)+.2,[(0,3),(.7,5)],.22)
put(E(11)+.75,taiko(),.6,0,.4); put(E(13)+.72,taiko(1.6,52),.8,0,.4)
for k in range(8): put(E(14)+k*.7,taiko(.5,70),.28,0,.2); phrase(E(14)+k*.7,[(0,[0,3,5,3,0,4,5,7][k]),(.35,[5,7,8,7,5,8,10,8][k])],.24)
put(E(14)+.7,flute(note(10),1.3),.15,.3,.6); put(E(14)+2.1,flute(note(12),.9),.15,.3,.6); put(E(14)+3.1,flute(note(10),2.3),.15,.3,.6); phrase(E(15)+5.,[(0,5),(.5,8),(1.,7),(1.5,5)],.20)
for i in range(3): put(E(17)+[.5,1.,1.5][i],taiko(.9,[80,70,60][i]),.6,0,.4)
for s,k in((18,5),(19,6),(20,3)): put(E(s)+.66,taiko(1.2,56),.6,0,.4); phrase(E(s)+1.3,[(0,k),(.14,k+2),(.28,k+4)],.26)
phrase(E(21)+.2,[(i*.4,k) for i,k in enumerate((0,3,5,7,8,7,5,3))],.24); phrase(E(22)+.1,[(0,5),(.6,7),(1.2,8),(2.4,10),(3.0,8),(3.6,7),(4.2,5)],.28); put(E(22)+.8,flute(note(10),2.),.15,.3,.9); put(E(22)+3.0,flute(note(8),2.),.14,.3,.9)
phrase(E(23)+6.0,[(0,0),(.04,3),(.08,5),(.12,8),(.16,10)],.34); put(E(23)+6.0,taiko(1.4,58),.55,0,.4)
# ---- room and level
n=int(2.2*R); ir=[rng.normal(size=n)*np.exp(-np.arange(n)/R/.55) for _ in(0,1)]; L=len(wet)+n
for c in(0,1): w=np.fft.irfft(np.fft.rfft(wet,L)*np.fft.rfft(band(ir[c],250,5000),L),L)[:N]; mix[:,c]+=w*.05
mix/=np.percentile(np.abs(mix),99.9); mix=np.tanh(mix*.8)*.92; mix[-int(.6*R):]*=np.linspace(1,0,int(.6*R))[:,None]
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((mix*32000).astype(np.int16).tobytes()); print('seconds',N/R,{k:round(v,1) for k,v in T.items()})
