"""vo_dco.py KOKORO_DIR [lines] : the voices of DRY CLEAN ONLY, all free Kokoro voices. Tracksuit Crab (c) and Dry Eye Eel (e) as in the commercial (bm_lewis at their two pitches); Pig Man (p) and Granny (g) from models/voices-kokoro.json. Writes vo/NAME.mp3 and words.json"""
import sys,os,re,json,subprocess,numpy as np
from kokoro_onnx import Kokoro
H=os.path.dirname(os.path.abspath(__file__)); A=sys.argv[1]; ONLY=sys.argv[2:]; SR=24000; k=Kokoro(A+'/kokoro-v1.0.onnx',A+'/voices-v1.0.bin'); G=lambda s:re.sub('[^a-z ]','',s.lower()); F=H+'/words.json'; W=json.load(open(F)) if ONLY else {}
ST={w:(lambda n:sum(k.get_voice_style(x) for x in n)/len(n))(v.split('+')) for w,v in dict(c='bm_lewis',e='bm_lewis',p='am_eric+am_liam',g='am_echo+am_santa').items()}
PIT=dict(c=-2.5,e=-1.3,p=1.,g=2.)
def cut(y,th=.02): on=np.where(abs(y)>th*abs(y).max())[0]; return y[max(0,on[0]-int(.02*SR)):on[-1]+int(.06*SR)]
def last(v):
    h=SR//100; e=np.array([np.sqrt((v[i:i+h]**2).mean()) for i in range(0,len(v)-h,h)]); on=np.where(e>.012)[0]; i=on[-1]; gap=0
    while i>0 and gap<4: gap=gap+1 if e[i]<.012 else 0; i-=1
    return v[(i+gap)*h:]
def say(w,txt,sp,carrier=None):
    r=2**(PIT[w]/12); v,_=k.create((carrier+' ' if carrier else '')+txt,voice=ST[w],speed=min(max(sp/r,.5),2.),lang='en-gb' if w in 'ce' else 'en-us',trim=False); v=np.asarray(v).squeeze().astype(float); v=last(v) if carrier else v; return cut(np.interp(np.arange(int(len(v)/r))*r,np.arange(len(v)),v))
L=dict(
 p1=[(0,'One tracksuit, please.',.95)],
 c1=[(0,'We LOVE tracksuits!',1.)],
 e1=[(0,'Dry clean only.',.84)],
 p2=[(0,"Fine. I won't wash it.",1.0)],
 e2=[(0,'Not it.',.80),(.18,'You.',.72)],
 e3=[(0,'Dry.',.70)],
 e4=[(0,'Not clean.',.78)],
 e5=[(0,'Clean.',.70)],
 e6=[(0,'Not dry.',.76)],
 e7=[(0,'Dry.',.72),(.30,'Clean.',.72)],
 p3=[(0,"He's covered in cheese!",1.04)],
 e8=[(0,'Where?',.74)],
 p4=[(0,'How do I get clean, without getting wet?',.98)],
 c2=[(0,'Dry cleaners!',1.),(.12,'Next door!',1.05)],
 p5=[(0,'One tracksuit, please.',.95)],
 e9=[(0,'Dry.',.70),(.34,'Clean.',.70)],
 c3=[(0,'NOW you need a tracksuit!',1.02)],
 p6=[(0,"I'm a customer.",.95)],
 e10=[(0,"You're on a hanger.",.82)],
 g1=[(0,"Ooh. This one's warm.",.80)],
 g2=[(0,'How much?',.82)],
 e11=[(0,'Nineteen dollars.',.82)],
 p7=[(0,"I'll take me.",.92)],
 c4=[(0,'Sold!',.92)])
for n,S in L.items():
    if ONLY and n not in ONLY: continue
    w=n[0]; o=[np.zeros(int(.05*SR))]; at=.05; T=[]
    for gap,t,sp,*c in S:
        y=say(w,t,sp,*c); y=np.tanh(1.6*y/abs(y).max()) if w=='c' else y/abs(y).max(); o+=[np.zeros(int(gap*SR)),y]; at+=gap; T.append([round(at,2),round(at+len(y)/SR,2),G(t)]); at+=len(y)/SR
    a=np.concatenate(o+[np.zeros(int(.12*SR))]); a=a/abs(a).max()*.9; W[n]=T; subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-q:a','1',f'{H}/../vo/{n}.mp3'],input=a.astype('<f4').tobytes(),check=True); print(n,round(len(a)/SR,2),T)
json.dump(W,open(F,'w'),indent=0)
