"""vo3.py KOKORO_DIR : every voice in the three Volume 3 commercials. Melikoi (m1-m7) and Shrimp Detective (s1-s3) are ElevenLabs recordings, cut at the pauses; Doreen (d1-d6, her own voice) and the shoe salesman (v1-v5) are Kokoro. Writes vo/NAME.mp3 and words.json"""
import sys,os,re,json,subprocess,numpy as np,scipy.signal as ss,pyworld as pw
from kokoro_onnx import Kokoro
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import voice as V
A=sys.argv[1]; ONLY=sys.argv[2:]; SR=24000; k=Kokoro(A+'/kokoro-v1.0.onnx',A+'/voices-v1.0.bin'); g=k.get_voice_style
G=lambda s:re.sub('[^a-z ]','',s.lower()); W={}
def raw(f,af=''): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def save(n,P,polish='n'):
    """P: [(gap before, sound, words)]"""
    o=[np.zeros(int(.05*SR))]; at=.05; T=[]
    for gap,y,txt in P: o+=[np.zeros(int(gap*SR)),y]; at+=gap; T.append([round(at,2),round(at+len(y)/SR,2),G(txt)]); at+=len(y)/SR
    a=np.concatenate(o+[np.zeros(int(.12*SR))]); a=V.polish(a,SR,polish) if polish else a; a=a/abs(a).max()*.9; W[n]=T
    if ONLY and n not in ONLY: return
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-q:a','1',f'{H}/../vo/{n}.mp3'],input=a.astype('<f4').tobytes(),check=True); print(n,round(len(a)/SR,2),T)
def ends(y,a=.006,b=.03): y=y.copy(); i,j=int(a*SR),int(b*SR); y[:i]*=np.linspace(0,1,i); y[-j:]*=np.linspace(1,0,j); return y
# ---- the recordings: (gap, from, to, words) and how much faster
REC=dict(
 m1=('melikoi',1.18,[(0,.14,1.01,'Melikoi'),(.05,1.16,2.61,'also a detective')]),
 m2=('melikoi',1.18,[(0,3.75,4.98,'every case solved'),(.05,5.05,5.97,'same day')]),
 m3=('melikoi',1.05,[(0,7.01,8.12,'it was me')]),
 m4=('melikoi',1.10,[(0,9.11,10.11,'missing husband')]),
 m5=('melikoi',1.05,[(0,10.83,11.80,'found him')]),
 m6=('melikoi',1.15,[(0,12.76,13.71,'same hat'),(.07,14.03,15.00,'same coat'),(.07,15.29,16.55,'way cooler')]),
 m7=('melikoi',1.0,[(0,17.55,18.51,'they do fit'),(.06,18.59,19.02,'though')]),
 s1=('shrimp',1.0,[(0,.12,1.37,'identity theft'),(.14,1.76,2.68,'case closed'),(.22,3.11,3.86,'same day')]),
 s2=('shrimp',1.0,[(0,5.07,6.28,'i ordered spaghetti'),(.28,6.92,7.57,'yesterday'),(.30,8.19,9.12,'thats a crime')]),
 s3=('shrimp',1.0,[(0,10.28,12.02,'matchmaking is a crime')]))
SRC={f:raw(f'{H}/../src/{f}_raw.mp3') for f in('melikoi','shrimp') if os.path.exists(f'{H}/../src/{f}_raw.mp3')}
def tempo(y,r):
    if r==1: return y
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={r}','-f','f32le','-'],input=y.astype('<f4').tobytes(),capture_output=True,check=True).stdout,np.float32).astype(float)
for n,(f,r,S) in REC.items(): f in SRC and save(n,[(gap,ends(tempo(SRC[f][int(a*SR):int(b*SR)],r)),t) for gap,a,b,t in S],'n')
# ---- Kokoro
def cut(y,th): on=np.where(abs(y)>th*abs(y).max())[0]; return y[max(0,on[0]-int(.02*SR)):on[-1]+int(.05*SR)]
def say(txt,st,sp,pitch=0.): r=2**(pitch/12); v,_=k.create(txt,voice=st,speed=sp/r,lang='en-us',trim=False); v=np.asarray(v).squeeze().astype(float); return cut(np.interp(np.arange(int(len(v)/r))*r,np.arange(len(v)),v),.02)
DOR=.5*g('af_sarah')+.5*g('af_kore')
for n,S in dict(d1=[(0,"Doreen's Diner.",.80)],d2=[(0,'Fresh honey.',.92),(.12,'Straight from the waitress.',1.0)],d3=[(0,'Bees included.',.92)],d4=[(0,'Slow food.',.86),(.14,'Slower service.',.92)],d5=[(0,'One spaghetti.',.95)],d6=[(0,'Order up.',.88)]).items(): save(n,[(gap,ends(say(t,DOR,sp,-1.)),t) for gap,t,sp in S],'d')
# v1: Mates and Shoes run together either way; written as 'Sole Mate Shoes' nobody (two recognisers, clean and as a noisy phone) hears another word
MAN=.6*g('am_michael')+.4*g('bm_fable')
def weep(v,lift,wide,hold,vib=.022):
    """louder, higher, with a wobble in it and a sob at the front of the long vowels"""
    v=np.ascontiguousarray(v); f,t=pw.harvest(v,SR,f0_floor=60,f0_ceil=600); sp=pw.cheaptrick(v,f,t,SR); ap=pw.d4c(v,f,t,SR); n=len(f); on=f>0; m=np.exp(np.log(f[on]).mean()); f[on]=np.clip(m*(f[on]/m)**wide*2**(lift/12),80,430); q=np.fft.rfftfreq((sp.shape[1]-1)*2,1/SR); sp=sp*10**(np.interp(q,[0,300,700,1200,2200,3600,5500,9000,12000],[-6,-3,2,5,7,7,3,0,-3])/10)
    w=np.ones(n); x=np.arange(n)/n
    for a,b,r in hold: w[(x>=a)&(x<b)]=r
    c=np.cumsum(w); idx=np.interp(np.arange(int(c[-1])),c,np.arange(n)); i0=idx.astype(int); i1=np.minimum(i0+1,n-1); u=idx-i0; F=np.where((f[i0]>0)&(f[i1]>0),f[i0]*(1-u)+f[i1]*u,f[i0]*(u<.5)+f[i1]*(u>=.5)); tt=np.arange(len(F))*.005
    F=F*(1+vib*np.sin(tt*2*np.pi*5.6)*np.clip((tt-.12)/.25,0,1)); y=pw.synthesize(np.ascontiguousarray(F),np.ascontiguousarray(sp[i0]*(1-u)[:,None]+sp[i1]*u[:,None]),np.ascontiguousarray(ap[i0]),SR); return cut(np.tanh(y/np.sqrt((y[abs(y)>.02*abs(y).max()]**2).mean())*.75),.03)
for n,S in dict(v1=[(0,'Sole Mate Shoes!',.90,4.5,1.5,[(.66,.95,1.15)])],v2=[(0,'Every shoe, sold single!',.92,4.,1.6,[(.68,.86,1.2)])],v3=[(0,'A perfect match!',.90,5.,1.6,[(.66,.86,1.35)])],v4=[(0,'Tied for life!',.90,5.,1.6,[(.62,.88,1.4)])],v5=[(0,'And your sole mate,',.90,3.5,1.6,[(.70,.9,1.2)]),(.10,'is him!',.85,6.,1.7,[(.45,.85,1.6)])]).items(): save(n,[(gap,ends(weep(say(t,MAN,sp),li,wi,ho)),t) for gap,t,sp,li,wi,ho in S],'n')
json.dump(W,open(H+'/words.json','w'),indent=0)
