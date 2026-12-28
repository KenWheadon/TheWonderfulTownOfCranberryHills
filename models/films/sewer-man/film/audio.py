import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=48000;rng=np.random.default_rng(3);ED={n:(a/24,k/24) for n,a,k in json.load(open('edit.json'))};LN=json.load(open('tts/lines.json'))
TOT=max(a+k for a,k in ED.values());N=int(TOT*SR)
B={k:np.zeros((N+SR*4,2)) for k in('vox','fx','mus','amb')}
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def put(b,t,x,g=1,pan=0):
    i=int(t*SR);x=x[:max(0,len(B[b])-i)];B[b][i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.2;B[b][i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.2
def wav(p,rate=1.):
    a,sr=sf.read(p);n=int(len(a)*SR/sr/rate);return np.interp(np.linspace(0,len(a)-1,n),np.arange(len(a)),a)
env=lambda n,a,d:np.minimum(np.arange(n)/SR/a,1)*np.exp(-np.arange(n)/SR/d)
noise=lambda s:rng.standard_normal(int(s*SR))
def ring(fs,ds,gs,s=1.5):
    t=np.arange(int(s*SR))/SR;return sum(g*np.sin(2*np.pi*f*t)*np.exp(-t/d) for f,d,g in zip(fs,ds,gs))
def thud(f=80,d=.09,s=.4):
    t=np.arange(int(s*SR))/SR;return np.sin(2*np.pi*(f*t+f*.04*(1-np.exp(-t/.02))))*np.exp(-t/d)
# --- dialogue (offsets match film.py)
OFF=dict(s1=.2,c1=.25,s2=.3,c2=.35,s3=.2,s4=.35,c4=.3,s5=.4,c5=.3,s7=.35,s8=.2,c8=.3)
for k,o in OFF.items():
    x=wav(f'tts/{k}.wav');put('vox',ED[k][0]+o,x,.95 if k[0]=='s' else .85,-.08 if k[0]=='s' else .08)
put('vox',ED['final'][0]+.75,wav('tts/c6.wav'),.85,-.1);put('vox',ED['s9'][0]+1.5,wav('tts/s9.wav'),1.0);put('vox',ED['last'][0]+.55,wav('tts/c9.wav'),.8,-.35)
y=wav('tts/s6.wav');y=np.tanh(y*3.2)*.75+bp(np.tanh(y*8),900,3800)*.28;y=y+.35*np.interp(np.arange(len(y)),np.arange(len(y)),lp(y,260));put('vox',ED['yell'][0]+1.0,y,1.35)
# --- effects
bell=ring([2093,2637,4186,5274],[.7,.55,.3,.2],[.5,.35,.2,.1],2.2);put('fx',.05,bell,.22,.4);put('fx',.24,bell,.13,.4)
n=int(5.4*SR);t=np.arange(n)/SR;put('fx',0,bp(noise(5.4)[:n],350,2600)*(.35+.65*np.sin(t*4.3)**2)*np.clip((5.4-t)/1.5,0,1)*np.minimum(t/.3,1),.055,.1)
def boxin(t0,op,weight):
    s=noise(.38);put('fx',t0,bp(s,500,3000)*np.hanning(len(s)),.10)
    if weight:put('fx',t0+.02,ring([190,417,733,1190],[.3,.25,.15,.1],[.4,.3,.2,.1],.8),.10)
    put('fx',t0+.36,thud(110,.05),.35);s=noise(.42);put('fx',t0+op,bp(s,900,5000)*np.hanning(len(s))**2,.10);put('fx',t0+op+.42,bp(noise(.08),300,2200)*env(int(.08*SR),.001,.02),.22)
boxin(ED['i1'][0],.45,0);boxin(ED['i2'][0],.45,0);boxin(ED['i3'][0],.45,1);boxin(ED['final'][0]+.1,1.75,0)
put('fx',ED['i3'][0]+.93,ring([196,523,811,1307,2210],[1.0,.8,.6,.4,.2],[.4,.35,.3,.2,.1],2.2),.17)
for i in range(4):
    tt=ED['tap'][0]+(i+.5)/2.2
    if tt<sum(ED['tap']):put('fx',tt,thud(210,.025,.12)+bp(noise(.12),1200,5000)*env(int(.12*SR),.0005,.008)*.5,.42,-.2)
t0=ED['yell'][0]+.7;n=int(.7*SR);t=np.arange(n)/SR;put('fx',t0,bp(noise(.7),200,1400)*np.hanning(n),.22);put('fx',t0,np.sin(2*np.pi*(70*t+90*t*t))*np.hanning(n),.20)
for i in range(5):put('fx',t0+1.25+i*.07,ring([1200+i*310,2900+i*140],[.12,.08],[.5,.3],.4),.035,.5-.2*i)
# gnome feet: rumble grows from the final-box shot to the counter
g0=ED['final'][0]+1.6;g1=sum(ED['run']);t=g0
while t<g1:
    u=(t-g0)/(g1-g0);put('fx',t,thud(rng.uniform(90,150),.03,.12)+.25*bp(noise(.12),700,3500)*env(int(.12*SR),.0005,.01),.05+.30*u**1.3,rng.uniform(-.7,.7));t+=rng.uniform(.012,.05)*(1.8-u)
for i,(o,g,p) in enumerate([(ED['run'][0]+.25,.45,.4),(ED['run'][0]+.9,.5,-.4),(ED['run'][0]+1.5,.5,.1),(ED['eat'][0]+1.9,.42,-.3),(ED['run'][0]+2.2,.45,.5)]):
    put('fx',o,wav(f'tts/g{i}.wav',1.55),g*.75,p);put('fx',o+.35,wav(f'tts/g{(i+1)%3 if i!=3 else 3}.wav',1.75),g*.3,-p)
put('fx',ED['eat'][0]+.1,wav('tts/g4.wav',1.7),.28,.3)
def chew(a,b,g,den):
    t=a
    while t<b:
        s=rng.uniform(.04,.10);x=noise(s);put('fx',t,bp(x,rng.uniform(300,700),rng.uniform(1500,4200))*np.hanning(len(x)),g*rng.uniform(.4,1),rng.uniform(-.5,.5));t+=rng.exponential(den)+.02
chew(ED['eat'][0]+.3,sum(ED['eat']),.22,.03);chew(ED['empty'][0],sum(ED['empty']),.10,.16);chew(ED['s7'][0],sum(ED['s8']),.055,.22);chew(ED['s9'][0],sum(ED['last'])-.3,.06,.22)
put('fx',ED['last'][0]+2.0,ring([1568,3136,4704],[.8,.4,.2],[.5,.25,.1],1.8),.16,.3)
# --- ambience
nn=N+SR*4;am=lp(rng.standard_normal(nn),500)*.012+.0035*np.sin(2*np.pi*60*np.arange(nn)/SR)+.0025*np.sin(2*np.pi*120*np.arange(nn)/SR)
B['amb'][:,0]=am;B['amb'][:,1]=np.roll(am,911)
# --- music: a small original waltz for plucked strings
def pluck(m,d=1.2,b=.5):
    f=440*2**((m-69)/12);p=int(SR/f);L=int(d*SR);x=lp(rng.uniform(-1,1,p),2200+b*3500);o=np.zeros(L);o[:p]=x-x.mean()
    k=p
    while k<L:
        e=min(k+p,L);q=o[k-p:e-p];r=np.r_[o[k-p-1] if k>p else 0,q[:-1]];o[k:e]=.4985*(q+r);k=e
    return o*np.minimum(1,(L-np.arange(L))/(.05*SR))
C={'Am':(45,57,60,64),'Dm':(50,57,62,65),'E':(40,56,59,64),'F':(41,57,60,65)}
def waltz(t0,t1,beat,g,mel=True):
    ch=['Am','Am','Dm','E','Am','F','E','Am'];ML=[(69,72,71),(76,None,72),(74,77,74),(71,None,68),(69,71,72),(77,76,74),(71,68,71),(69,None,None)];t=t0;i=0
    while t<t1-.05:
        c=C[ch[i//3%8]];b=i%3;h=rng.uniform(-.006,.006)
        if b==0:put('mus',t+abs(h),pluck(c[0],1.3,.2),g*.9)
        else:
            for m in c[1:]:put('mus',t+abs(h),pluck(m,.35,.2),g*.26,-.25)
        m=ML[i//3%8][b]
        if mel and m:
            for q in range(3):put('mus',t+q*beat/3+abs(h),pluck(m,.5,.8),g*(.42 if q==0 else .24),.3)
        t+=beat;i+=1
waltz(.3,ED['s1'][0]+.1,.40,.50);waltz(ED['s1'][0]+.1,ED['i3'][0],.46,.17,False);waltz(ED['run'][0],sum(ED['eat']),.21,.42);waltz(ED['c8'][0]+.5,ED['s9'][0]+.2,.55,.13,False)
e0=ED['last'][0]+2.3
for d,m in((0,45),(0,57),(0,64),(0,69)):put('mus',e0,pluck(m,1.2,.4),.4)
# --- mix
ir=np.stack([noise(.45)*np.exp(-np.arange(int(.45*SR))/SR/.10) for _ in range(2)],1);ir=np.stack([bp(ir[:,c],250,5000) for c in range(2)],1);ir/=np.sqrt((ir**2).sum(0))
def rev(x,w):return x+w*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in range(2)],1)
v=B['vox'];ve=lp(np.abs(v).sum(1),4);duck=1-.55*np.clip(ve/(ve.max()*.35),0,1)
mix=rev(v,.13)+rev(B['fx'],.16)+rev(B['mus'],.12)*duck[:,None]+B['amb'];mix=mix[:N];f=int(.5*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]
mix=np.tanh(mix*1.25/np.quantile(abs(mix),.9995))*.88;sf.write('mix.wav',mix,SR);print(TOT,np.sqrt((mix**2).mean()))
for k,(a,d) in ED.items():print(k,round(a,1),round(20*np.log10(np.sqrt((mix[int(a*SR):int((a+d)*SR)]**2).mean())),1),end=' | ')
