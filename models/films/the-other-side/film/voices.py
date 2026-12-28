import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('~/w/assets/kokoro-v1.0.onnx','~/w/assets/voices-v1.0.bin')
F,O='am_onyx','bf_isabella'
L=[('f1',F,"My office is right across the street.",.9),('f2',F,"They're going a little fast.",.85),('f3',F,"I'll just push the button.",.9),('f4',F,"I needed that.",.8),
('l1',O,"You just go, dear.",.72),('f5',F,"Okay. My turn.",.85),('f6',F,"This is worse.",.8),('f7',F,"After you.",.85),('f8',F,"Finally.",.8),('f9',F,"No.",.75),('f10',F,"Excuse me. Chicken?",.85)]
out={}
for i,v,t,sp in L:
    la='en-gb' if v==O else 'en-us';a,sr=k.create(t,voice=v,speed=sp,lang=la);ph=k.tokenizer.phonemize(t,la);a=np.asarray(a).squeeze()
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400];a=a/abs(a).max()*.8;sf.write(f'tts/{i}.wav',a,sr);out[i]=dict(dur=len(a)/sr,ph=ph,text=t);print(i,round(len(a)/sr,2),ph)
json.dump(out,open('tts/lines.json','w'))
