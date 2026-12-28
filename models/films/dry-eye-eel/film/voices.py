import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('~/w/assets/kokoro-v1.0.onnx','~/w/assets/voices-v1.0.bin')
E_,C='bm_lewis','af_kore'
L=[('e1',E_,"I'm Dry Eye Eel.",.82),('e2',E_,"I'm very dry.",.80),('e3',E_,"These are my eyes.",.82),('e4',E_,"This is my tracksuit.",.84),
('e5',E_,"Gummy bear.",.80),('e6',E_,"No.",.75),('e7',E_,"Gummy bear.",.78),('e8',E_,"Close enough.",.80),
('e9',E_,"Gummy bears, please.",.85),('c1',C,"We're out.",.90),('c2',C,"That's a bell.",.88),('e10',E_,"It's chewy.",.80),
('e11',E_,"Gummy bear?",.80),('e12',E_,"Salty.",.78),('e13',E_,"Sometimes there aren't any. So I just think about one.",.88),
('e14',E_,"Cherry.",.78),('e15',E_,"Gummy bear?",.80),('e16',E_,"No.",.75)]
out={}
for i,v,t,sp in L:
    la='en-gb' if v==E_ else 'en-us';a,sr=k.create(t,voice=v,speed=sp,lang=la);ph=k.tokenizer.phonemize(t,la);a=np.asarray(a).squeeze()
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400];a=a/abs(a).max()*.8
    if v==E_:a=np.interp(np.arange(0,len(a),.93),np.arange(len(a)),a)      # a shade lower and slower
    sf.write(f'tts/{i}.wav',a,sr);out[i]=dict(dur=len(a)/sr,ph=ph,text=t);print(i,round(len(a)/sr,2),ph)
json.dump(out,open('tts/lines.json','w'))
