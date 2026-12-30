"""shout.py ASSETS : Tony's lines as a man who sells pizza by shouting. Kokoro says them (free, on this computer), then the voice is pushed: higher and wider melody, a bright pressed tone, long vowels, a little overload."""
import sys,os,re,json,subprocess,numpy as np, pyworld as pw
from kokoro_onnx import Kokoro
H=os.path.dirname(os.path.abspath(__file__)); A=sys.argv[1]; k=Kokoro(A+'/kokoro-v1.0.onnx',A+'/voices-v1.0.bin'); ST=.65*k.get_voice_style('am_fenrir')+.35*k.get_voice_style('am_onyx'); SR=24000
def push(v,lift,wide,hold):
    """lift in semitones; wide: how much bigger the melody gets; hold=[(from,to,times longer)] in parts of the sentence"""
    v=v.astype(np.float64); f,t=pw.harvest(v,SR,f0_floor=60,f0_ceil=500); sp=pw.cheaptrick(v,f,t,SR); ap=pw.d4c(v,f,t,SR); n=len(f); on=f>0; m=np.exp(np.log(f[on]).mean())
    f[on]=np.clip(m*(f[on]/m)**wide*2**(lift/12),80,430); q=np.fft.rfftfreq((sp.shape[1]-1)*2,1/SR); sp=sp*10**(np.interp(q,[0,300,700,1200,2200,3600,5500,9000,12000],[-7,-4,2,5,8,8,3,0,-3])/10)   # effort: the energy moves up
    w=np.ones(n); x=np.arange(n)/n
    for a,b,r in hold: w[(x>=a)&(x<b)]=r
    c=np.cumsum(w); idx=np.interp(np.arange(int(c[-1])),c,np.arange(n)); i0=idx.astype(int); i1=np.minimum(i0+1,n-1); u=(idx-i0)
    F=np.where((f[i0]>0)&(f[i1]>0),f[i0]*(1-u)+f[i1]*u,f[i0]*(u<.5)+f[i1]*(u>=.5)); tt=np.arange(len(F))*.005; F=F*(1+.012*np.sin(tt*2*np.pi*6.5)*np.clip((tt-.3)/.3,0,1))
    y=pw.synthesize(np.ascontiguousarray(F),np.ascontiguousarray(sp[i0]*(1-u)[:,None]+sp[i1]*u[:,None]),np.ascontiguousarray(ap[i0]),SR)
    e=np.sqrt(np.convolve(y*y,np.ones(960)/960,'same'))+1e-4; y=y*(np.maximum(e,.02*e.max())/e.max())**-.55; y/=np.sqrt((y[abs(y)>.02*abs(y).max()]**2).mean()); return np.tanh(y*.95)/np.tanh(.95)
L=dict(
 c1=[("Tony's Pizza!",1.0,4.5,1.7,[(.72,.97,2.0)],0)],
 c2=[("Free spit!",.88,5.0,1.7,[(.55,.85,1.35)],0),("With every order!",1.15,5.5,1.7,[(.72,.97,1.4)],.05)],
 c3=[("Extra spit?",1.0,5.5,1.9,[(.60,.88,1.3)],0),("Just ask!",.95,6.0,1.7,[(.40,.80,1.7)],.52)],
 c4=[("Floor pizza!",1.0,5.0,1.7,[(.70,.97,1.6)],0),("Half price!",.95,6.0,1.7,[(.45,.88,1.5)],.22)],
 c5=[("No!",.95,6.0,1.8,[(.3,.95,1.5)],0),("Substitutions!",1.05,5.0,1.7,[(.72,.97,1.4)],.05)])
W=json.load(open(H+'/words.json')); G=lambda s:re.sub('[^a-z ]','',s.lower())
for n,S in L.items():
    P=[np.zeros(int(.05*SR))]; at=.05; T=[]
    for txt,sp_,li,wi,ho,gap in S:
        v,_=k.create(txt,voice=ST,speed=sp_,lang='en-us'); v=np.asarray(v).squeeze(); on=np.where(abs(v)>.012)[0]; y=push(v[on[0]:on[-1]+1],li,wi,ho); on=np.where(abs(y)>.03)[0]; y=y[on[0]:on[-1]+1]; r=int(.012*SR); y[:r]*=np.linspace(0,1,r); y[-r*3:]*=np.linspace(1,0,r*3)
        P+=[np.zeros(int(gap*SR)),y]; at+=gap; T.append([round(at,2),round(at+len(y)/SR,2),G(txt)]); at+=len(y)/SR
    y=np.concatenate(P+[np.zeros(int(.1*SR))]); y=y/abs(y).max()*.85
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-q:a','2',f'{H}/../vo/{n}.mp3'],input=y.astype('<f4').tobytes(),check=True); W[n]=T; print(n,round(len(y)/SR,2),T)
json.dump(W,open(H+'/words.json','w'))
