import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('~/w/assets/kokoro-v1.0.onnx','~/w/assets/voices-v1.0.bin')
F=('am_onyx',.86,0);E=('bm_lewis',.84,-1.256);K1=('af_nova',.92,3.2);K2=('af_bella',.90,5.5)
L=[('f1',F,"Stay close. I'm the flashlight.",),('e1',E,"Finally. Moisture.",),('e2',E,"Didn't help.",),
('e3',E,"Gummy bears.",),('f2',F,"Those are rocks.",),('e4',E,"Close enough.",),
('f3',F,"You've got a little cave on you.",),('e5',E,"That's my arm.",),('e6',E,"You've got a stalactite.",),('f4',F,"This is my good suit.",),
('f5',F,"I think we're becoming part of the cave.",),('e7',E,"I do feel roomier.",),('e8',E,"Excuse me.",),
('e9',E,"I'm Dry Eye Eel Cave.",),('f6',F,"Well. I'm spelunking now.",),('f7',F,"Good thing I don't have a family.",),
('k1',K1,"I want Dad to finally come home.",),('k2',K2,"He hasn't seen me since I was a baby.",),
('e10',E,"Is there somebody in me?",),('f8',F,"Just me.",)]
out={}
for i,(v,sp,st),t in L:
    la='en-gb' if v[0]=='b' else 'en-us';r=2**(st/12);a,sr=k.create(t,voice=v,speed=sp/r,lang=la);a=np.asarray(a).squeeze();n=int(len(a)/r);a=np.interp(np.arange(n)*r,np.arange(len(a)),a)
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400];a=a/abs(a).max()*.8;sf.write(f'tts/{i}.wav',a,sr);out[i]=dict(dur=len(a)/sr,ph=k.tokenizer.phonemize(t,la),text=t);print(i,round(len(a)/sr,2),t)
json.dump(out,open('tts/lines.json','w'))
