import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('~/w/assets/kokoro-v1.0.onnx','~/w/assets/voices-v1.0.bin')
F,B,D,K,A='am_onyx','bf_emma','am_liam','af_nova','af_kore'
L=[('o1',F,"Oh my goodness! Get out of here!",1.05),('o2',F,"You're in my way!",1.0),('o3',F,"Oh my goodness! Who put all these people here?",1.1),
('o4',F,"Get out of here! Get out of here!",1.15),('o5',F,"You're in my way.",.82),('o6',F,"Oh my goodness! It's going the wrong way!",1.08),('o7',F,"There were people in my way.",.86),('o8',F,"Now you're in my way.",.82),
('o9',F,"Move! Move! I have a meeting!",1.12),
('d1',D,"Morning, Mister Finley.",.95),('d2',D,"Morning, Mister Finley.",.9),('k1',K,"Sir. You're on fire.",.9),('b1',B,"Mister Finley. You're late.",.9),
('a1',A,"Stand clear of the closing doors.",.92),('a2',A,"Smoking is not permitted on this train.",.9),
('h1','am_puck',"Hey!",1.),('h2','af_bella',"Whoa!",1.),('h3','am_michael',"My coffee!",1.05),('h4','bm_george',"Oh, dear.",.95),('h5','af_sarah',"Ow!",1.),('h6','am_echo',"Not again!",1.05)]
out={}
for i,v,t,sp in L:
    la='en-gb' if v[0]=='b' else 'en-us';a,sr=k.create(t,voice=v,speed=sp,lang=la);ph=k.tokenizer.phonemize(t,la);a=np.asarray(a).squeeze()
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400];a=a/abs(a).max()*.8;sf.write(f'tts/{i}.wav',a,sr);out[i]=dict(dur=len(a)/sr,ph=ph,text=t);print(i,round(len(a)/sr,2),ph)
json.dump(out,open('tts/lines.json','w'))
