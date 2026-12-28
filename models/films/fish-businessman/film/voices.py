import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('~/w/assets/kokoro-v1.0.onnx','~/w/assets/voices-v1.0.bin')
F,B,D='am_onyx','bf_emma','am_liam'
L=[('b1',B,"Mister Finley. This contract has to be signed by five.",.95),('f1',F,"Consider it signed.",.9),('f2',F,"That was my good pen.",.85),
('f3',F,"These are all defective.",.9),('f4',F,"There you are.",.85),('d1',D,"That's my lunch.",.9),('f5',F,"That's a pen.",.85),('f6',F,"That was a pen.",.8),
('f7',F,"Found one.",.8),('f8',F,"There's one up here!",.9),('f9',F,"Never mind.",.85),('b2',B,"Mister Finley. It's five o'clock.",.95),
('f10',F,"I just need one more pen.",.85),('b3',B,"I would not touch that.",.9),('f11',F,"It's a very nice pen.",.8),('f12',F,"It works.",.75),
('b4',B,"Well. He signed it.",.9),('f13',F,"It still works!",.9),('f14',F,"Does anyone have a pen?",.85)]
out={}
for i,v,t,sp in L:
    la='en-gb' if v==B else 'en-us';a,sr=k.create(t,voice=v,speed=sp,lang=la);ph=k.tokenizer.phonemize(t,la);a=np.asarray(a).squeeze()
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400];a=a/abs(a).max()*.8;sf.write(f'tts/{i}.wav',a,sr);out[i]=dict(dur=len(a)/sr,ph=ph,text=t);print(i,round(len(a)/sr,2),ph)
json.dump(out,open('tts/lines.json','w'))
