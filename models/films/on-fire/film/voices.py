import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('~/w/assets/kokoro-v1.0.onnx','~/w/assets/voices-v1.0.bin')
F,B,D,I='am_onyx','bf_emma','am_liam','af_nova'
L=[('b1',B,"Mister Finley. That's your fortieth today.",.95),('f1',F,"I'm a businessman.",.88),('d1',D,"You know those are bad for you.",.92),('f2',F,"I've never felt better.",.88),
('b2',B,"No more smoking in this office.",.92),('f3',F,"One last one.",.82),('f4',F,"Huh.",.8),('d2',D,"Does it hurt?",.88),('f5',F,"No.",.75),('f5b',F,"It's quite cozy.",.82),
('f6',F,"Okay. I quit.",.8),('b3',B,"You are still on fire.",.88),('b4',B,"That was the only copy.",.9),('f7',F,"Stop that, Dave.",.82),('i1',I,"Got a light?",.9),('f8',F,"That's how it starts.",.8),
('f9',F,"It doesn't hurt.",.8),('f10',F,"I just miss having curtains.",.82)]
out={}
for i,v,t,sp in L:
    la='en-gb' if v==B else 'en-us';a,sr=k.create(t,voice=v,speed=sp,lang=la);ph=k.tokenizer.phonemize(t,la);a=np.asarray(a).squeeze()
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400];a=a/abs(a).max()*.8;sf.write(f'tts/{i}.wav',a,sr);out[i]=dict(dur=len(a)/sr,ph=ph,text=t);print(i,round(len(a)/sr,2),ph)
json.dump(out,open('tts/lines.json','w'))
