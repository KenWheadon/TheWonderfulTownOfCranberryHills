"""vor.py KOKORO_DIR [voice_b64spec] : the regular guy's lines. Kokoro, nobody else speaks. Writes vo/NAME.mp3 and words.json. each part: (gap before, words, speed, semitones up, widen the tune)"""
import sys,os,json,re,subprocess,numpy as np; H=os.path.dirname(os.path.abspath(__file__))
from kokoro_onnx import Kokoro; import pyworld
K=Kokoro(sys.argv[1]+'/kokoro-v1.0.onnx',sys.argv[1]+'/voices-v1.0.bin'); MIX=sys.argv[2] if len(sys.argv)>2 else 'am_eric:.6,am_echo:.4'; OUT=sys.argv[3] if len(sys.argv)>3 else H+'/../vo'; G=sum(float(w)*K.get_voice_style(n) for n,w in(x.split(':') for x in MIX.split(',')))
LINES=dict(
 r1=[(0,'I live in the sewer!',1.12,2.,1.35),(.12,'And I eat pickles!',1.03,3.,1.45)],
 r2=[(0,"I'll come to your house,",1.16,1.5,1.3),(.06,"and I'll eat your pickles.",1.10,1.5,1.35)],
 r3=[(0,"It doesn't cost anything!",1.20,2.5,1.35),(.14,'Just leave the door open.',1.10,1.,1.2)],
 r4=[(0,"Or don't!",.90,0.,1.25)],
 r5=[(0,"You don't have to tell me if you have pickles.",1.06,1.,1.25)],
 r6=[(0,"I'll smell them.",.84,0.,1.15)],
 r7=[(0,'Pickles are gone.',1.0,1.,1.2),(.12,"You bought pickles,",1.14,1.,1.25),(.06,"and they're gone.",1.02,.5,1.2)],
 r8=[(0,'I did it.',.86,1.5,1.3),(.26,"You're welcome.",.90,1.,1.25)],
 r9=[(0,'Pay me if you want.',1.14,1.,1.25),(.14,'Money,',1.0,1.5,1.2),(.10,'or pickles.',1.02,1.5,1.3)],
 ra=[(0,'All money will be converted into pickles.',1.0,1.,1.2)],
 rb=[(0,"I'm just a regular guy, though.",.88,.5,1.15)])
def say(t,sp,li,wi):
    v,sr=K.create(t,voice=G,speed=sp,lang='en-us'); v=np.asarray(v).squeeze().astype(float); f,tt=pyworld.harvest(v,sr); s,a=pyworld.cheaptrick(v,f,tt,sr),pyworld.d4c(v,f,tt,sr); on=f>0; m=np.exp(np.log(f[on]).mean()); g=f.copy(); g[on]=m*(f[on]/m)**wi*2**(li/12); v=pyworld.synthesize(g,s,a,sr); q=np.where(abs(v)>.012)[0]; v=v[q[0]:q[-1]+1]; return v/np.sqrt((v[abs(v)>.03]**2).mean())*.1,sr,m*2**(li/12)
W={}; os.makedirs(OUT,exist_ok=True)
for n,S in LINES.items():
    P=[];T=[];at=.05
    for i,(gap,t,sp,li,wi) in enumerate(S):
        v,sr,m=say(t,sp,li,wi); g=gap if i else .05; P+=[np.zeros(int(g*sr)),v]; at+=gap if i else 0; T.append([round(at,2),round(at+len(v)/sr,2),re.sub('[^a-z ]','',t.lower())]); at+=len(v)/sr
    v=np.concatenate(P+[np.zeros(int(.1*sr))]); v=v/abs(v).max()*.8; subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-q:a','2',f'{OUT}/{n}.mp3'],input=v.astype('<f4').tobytes(),check=True); W[n]=T; print(n,round(at,2),round(m),T)
json.dump(W,open((H if len(sys.argv)<4 else OUT)+'/words.json','w'),indent=0)
