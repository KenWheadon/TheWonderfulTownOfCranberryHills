"""sell.py KOKORO_DIR : every voice in the Rug Exchange ad, all Kokoro (free, on this computer). The salesman is pushed with shout.py's method: a bright, nasal, much too loud man.
r1-r6 the salesman, s1 Shrimp Detective (his Kokoro stand-in, record_line.py's tone), p1, p2 Pig Man's screams, g2 Granny's, b2 the gym guy's."""
import sys,os,re,json,subprocess,numpy as np, pyworld as pw
from kokoro_onnx import Kokoro
H=os.path.dirname(os.path.abspath(__file__)); A=sys.argv[1]; k=Kokoro(A+'/kokoro-v1.0.onnx',A+'/voices-v1.0.bin'); SR=24000
g=k.get_voice_style; MAN=.6*g('am_puck')+.4*g('am_eric')
def warp(v,F0,hold=[],shift=1.,eq=None,vib=.012,rate=6.5):
    v=np.ascontiguousarray(v,dtype=np.float64); f,t=pw.harvest(v,SR,f0_floor=60,f0_ceil=700); sp=pw.cheaptrick(v,f,t,SR); ap=pw.d4c(v,f,t,SR); n=len(f); f=F0(f)
    q=np.fft.rfftfreq((sp.shape[1]-1)*2,1/SR)
    if shift!=1.: sp=np.stack([np.interp(q/shift,q,r) for r in sp])          # a smaller or a bigger head
    if eq: sp=sp*10**(np.interp(q,*eq)/10)
    w=np.ones(n); x=np.arange(n)/n
    for a,b,r in hold: w[(x>=a)&(x<b)]=r
    c=np.cumsum(w); idx=np.interp(np.arange(int(c[-1])),c,np.arange(n)); i0=idx.astype(int); i1=np.minimum(i0+1,n-1); u=idx-i0
    F=np.where((f[i0]>0)&(f[i1]>0),f[i0]*(1-u)+f[i1]*u,f[i0]*(u<.5)+f[i1]*(u>=.5)); tt=np.arange(len(F))*.005; F=F*(1+vib*np.sin(tt*2*np.pi*rate)*np.clip((tt-.25)/.25,0,1))
    return F,np.ascontiguousarray(sp[i0]*(1-u)[:,None]+sp[i1]*u[:,None]),np.ascontiguousarray(ap[i0])
def press(y,d=.95):
    e=np.sqrt(np.convolve(y*y,np.ones(960)/960,'same'))+1e-4; y=y*(np.maximum(e,.02*e.max())/e.max())**-.55; y/=np.sqrt((y[abs(y)>.02*abs(y).max()]**2).mean()); return np.tanh(y*d)/np.tanh(d)
LOUD=([0,300,700,1200,2200,3600,5500,9000,12000],[-8,-4,2,6,9,8,3,0,-3])
def push(v,lift,wide,hold):
    def F0(f): on=f>0; m=np.exp(np.log(f[on]).mean()); f=f.copy(); f[on]=np.clip(m*(f[on]/m)**wide*2**(lift/12),90,460); return f
    return press(pw.synthesize(*warp(v,F0,hold,1.04,LOUD),SR))
def cut(y,th=.03): on=np.where(abs(y)>th)[0]; y=y[on[0]:on[-1]+1].copy(); r=int(.012*SR); y[:r]*=np.linspace(0,1,r); y[-r*3:]*=np.linspace(1,0,r*3); return y
def say(txt,st,sp): v,_=k.create(txt,voice=st,speed=sp,lang='en-us'); return cut(np.asarray(v).squeeze(),.012)
def save(n,y): subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-q:a','2',f'{H}/../vo/{n}.mp3'],input=(y/abs(y).max()*.85).astype('<f4').tobytes(),check=True)
L=dict(
 r1=[("Rug Exchange!",.95,5.0,1.8,[(.62,.95,1.6)],0)],
 r2=[("Every rug,",1.05,4.5,1.7,[],0),("pulled by hand!",.95,6.0,1.8,[(.62,.95,1.4)],.03)],
 r3=[("Stand in the middle!",.88,5.0,1.8,[(.58,.95,1.35)],0)],
 r4=[("We do the rest!",.95,6.0,1.8,[(.62,.94,1.5)],0)],
 r5=[("Group rates!",.8,3.5,1.8,[],0)],
 r6=[("All sales, final!",.85,5.0,1.8,[(.6,.92,1.3)],0)])
W={'s1':json.load(open(H+'/words.json'))['s1']}; G=lambda s:re.sub('[^a-z ]','',s.lower())
for n,S in L.items():
    P=[np.zeros(int(.05*SR))]; at=.05; T=[]
    for txt,sp_,li,wi,ho,gap in S:
        y=cut(push(say(txt,MAN,sp_),li,wi,ho)); P+=[np.zeros(int(gap*SR)),y]; at+=gap; T.append([round(at,2),round(at+len(y)/SR,2),G(txt)]); at+=len(y)/SR
    save(n,np.concatenate(P+[np.zeros(int(.1*SR))])); W[n]=T; print(n,round(at,2),T)
# screams: one held "aah", its own pitch line, its own head
def scream(n,st,d,pts,shift,rough=0.,txt="Aaah!"):
    v=say(txt,st,.9); m=len(v); v=v[int(.12*m):int(.72*m)]; r=d/(len(v)/SR)
    def F0(f): x=np.linspace(0,1,len(f)); return np.interp(x,*pts)
    F,sp,ap=warp(v,F0,[(0,1,r)],shift,LOUD,.03,8.5)
    if rough: s=np.where(np.arange(len(F))%3==0,1-rough,1+rough*.5); F=F*s; ap=np.clip(ap+.25*rough,0,1)
    y=press(pw.synthesize(np.ascontiguousarray(F),sp,np.ascontiguousarray(ap),SR),1.3); y=y*np.interp(np.arange(len(y))/len(y),[0,.04,.6,1],[0,1,.85,0]); y=np.concatenate([np.zeros(int(.03*SR)),y,np.zeros(int(.05*SR))]); save(n,y); W[n]=[[.03,round(.03+d,2),"aah"]]; print(n,d)
scream('p1',g('am_onyx'),1.22,([0,.10,.5,1],[300,640,580,250]),1.12,.10)
scream('g2',g('bf_isabella'),1.18,([0,.10,.45,1],[420,780,720,430]),1.10,.05)
scream('b2',g('am_adam'),1.07,([0,.10,.6,1],[500,1000,960,700]),1.0,.0)      # the biggest man has the smallest scream
scream('p2',g('am_onyx'),.96,([0,.12,.5,1],[280,560,600,280]),1.12,.12)
json.dump(W,open(H+'/words.json','w'))
