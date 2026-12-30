"""Records Madame Hem (Kokoro, new voice) and, until the ElevenLabs file is here, a stand-in for Eye Witness. Writes vo/*.mp3 and words.json"""
import json,os,sys,subprocess,numpy as np
from kokoro_onnx import Kokoro
A='~/w/speech/'; H=os.path.dirname(os.path.abspath(__file__)); VO='~/w/vo/'; K=Kokoro(A+'kokoro-v1.0.onnx',A+'voices-v1.0.bin')
HEM=.5*K.get_voice_style('bf_isabella')+.5*K.get_voice_style('bf_emma'); EWS=K.get_voice_style('af_nicole')
L=dict(h1=('You stain it... you buy it.',HEM,.86,-1.2),h2=('Try it on. Walk it out.',HEM,.84,-1.2),h3=('You flood it... you buy it.',HEM,.80,-1.2),
 w1=('I saw that.',EWS,.88,-1),w2=("That's my eye.",EWS,.88,-1),w3=("It's... beautiful.",EWS,.82,-1),w4=('It was beautiful.',EWS,.85,-1),w5=('Cover the mouth.',EWS,.88,-1),w6=('I saw... nothing.',EWS,.85,-1),w7=('No stains. I see no stains!',EWS,.92,-1),w8=('Oh no. Nutmeg.',EWS,.88,-1),w9=('I see... a clean shirt.',EWS,.82,-1))
W=json.load(open(H+'/words.json')) if os.path.exists(H+'/words.json') else {}
only=sys.argv[1:]
for n,(txt,st,sp,pt) in L.items():
    if only and n not in only: continue
    x,sr=K.create(txt,voice=st,speed=sp*2**(-pt/12),lang='en-gb' if n[0]=='h' else 'en-us'); x=np.asarray(x,np.float32); e=np.convolve(np.abs(x),np.ones(240)/240,'same'); on=np.nonzero(e>.012)[0]; x=x[max(0,on[0]-900):on[-1]+2400]; x*=.35/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.5; r=int(sr*2**(pt/12))
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(r),'-ac','1','-i','-','-ar','44100','-b:a','192k',VO+n+'.mp3'],input=x.astype(np.float32).tobytes(),check=True); d=len(x)/r
    y=np.abs(x); w=int(r*.02); ee=np.array([y[i:i+w].mean() for i in range(0,len(y)-w,w)]); loud=ee>.012*2; runs=[];i=0
    while i<len(loud):
        if loud[i]:
            j=i
            while j<len(loud) and loud[j:j+7].any(): j+=1
            runs.append((i*.02,j*.02)); i=j
        else: i+=1
    parts=[p.strip() for p in txt.replace('...','|').replace('. ','|').strip('.!|').split('|') if p.strip()]
    if len(runs)!=len(parts): runs=[(runs[0][0],runs[-1][1])]; parts=[' '.join(parts)]
    W[n]=[[round(a,3),round(b,3),p.lower().strip('.!,')] for (a,b),p in zip(runs,parts)]; print(n,round(d,2),W[n])
json.dump({k:v for k,v in W.items() if k in L},open(H+'/words.json','w'),indent=0)
