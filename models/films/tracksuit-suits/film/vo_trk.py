"""vo_trk.py KOKORO_DIR [lines] : the voices of the Tracksuit Suits commercial. Tracksuit Crab (c1-c5) and Dry Eye Eel (e1-e4): Kokoro bm_lewis at their own two pitches, as in their films. Shrimp Detective (s1) is ElevenLabs, see README. Writes vo/NAME.mp3 and words.json"""
import sys,os,re,json,subprocess,numpy as np
from kokoro_onnx import Kokoro
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import voice as V
A=sys.argv[1]; ONLY=sys.argv[2:]; SR=24000; k=Kokoro(A+'/kokoro-v1.0.onnx',A+'/voices-v1.0.bin'); G=lambda s:re.sub('[^a-z ]','',s.lower()); F=H+'/words.json'; W=json.load(open(F)) if ONLY else {}
def cut(y,th=.02): on=np.where(abs(y)>th*abs(y).max())[0]; return y[max(0,on[0]-int(.02*SR)):on[-1]+int(.06*SR)]
def say(txt,sp,pitch): r=2**(pitch/12); v,_=k.create(txt,voice='bm_lewis',speed=sp/r,lang='en-gb',trim=False); v=np.asarray(v).squeeze().astype(float); return cut(np.interp(np.arange(int(len(v)/r))*r,np.arange(len(v)),v))
L=dict(c1=[(0,'Track suit. Suits!',1.0)],c2=[(0,'We LOVE tracksuits!',1.0)],c3=[(0,'And YOU, need a tracksuit!',1.05)],c4=[(0,'Come in today, and you might get a gummy bear!',1.12)],c5=[(0,"If we don't eat them first!",1.05)],
 e1=[(0,'Dry clean only.',.84)],e2=[(0,'Gummy bear.',.72)],e3=[(0,'Lime.',.68)],e4=[(0,'Crab.',.72)])
for n,S in L.items():
    if ONLY and n not in ONLY: continue
    c=n[0]=='c'; o=[np.zeros(int(.05*SR))]; at=.05; T=[]
    for gap,t,sp in S:
        y=say(t,sp,-2.5 if c else -1.3); y=np.tanh(1.6*y/abs(y).max()) if c else y; o+=[np.zeros(int(gap*SR)),y]; at+=gap; T.append([round(at,2),round(at+len(y)/SR,2),G(t).replace('track suit','tracksuit')]); at+=len(y)/SR
    a=np.concatenate(o+[np.zeros(int(.12*SR))]); a=a/abs(a).max()*.9; W[n]=T; subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-q:a','1',f'{H}/../vo/{n}.mp3'],input=a.astype('<f4').tobytes(),check=True); print(n,round(len(a)/SR,2),T)
json.dump(W,open(F,'w'),indent=0)
