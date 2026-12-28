import json,sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('~/w/assets/kokoro-v1.0.onnx','~/w/assets/voices-v1.0.bin')
CR=2**(-2.5/12)
E_,C_='bm_lewis','af_kore'
L=[('e1',E_,"There's money down there.",.82),('e2',E_,"That's a lot of gummy bears.",.82),('e3',E_,"Fourteen dollars.",.80),('e4',E_,"And a tooth.",.78),('e5',E_,"All of it. On gummy bears.",.82),('e6',E_,"All of it.",.76),('e7',E_,"Finally.",.76),('e8',E_,"Ah, dang it.",.78),('e9',E_,"They're boogers.",.80),
('k1',C_,"All of it?",.88),('k2',C_,"No refunds.",.90)]
L+=[('c1','bm_lewis','Aye, gummies.',1.063),('c2','bm_lewis','Bit dry.',1.02)]
try:out=json.load(open('~/w/tts/lines.json'))
except Exception:out={}
for i,v,t,sp in L:
    la='en-gb' if v[0]=='b' else 'en-us';a,sr=k.create(t,voice=v,speed=sp,lang=la);ph=k.tokenizer.phonemize(t,la);a=np.asarray(a).squeeze()
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400];a=a/abs(a).max()*.8
    if v=='bm_lewis' and i[0]=='e':a=np.interp(np.arange(0,len(a),.93),np.arange(len(a)),a)
    if i[0]=='c':a=np.interp(np.arange(0,len(a),CR),np.arange(len(a)),a)
    sf.write(f'~/w/tts/{i}.wav',a,sr);out[i]=dict(dur=len(a)/sr,ph=ph,text=t);print(i,round(len(a)/sr,2),ph)
json.dump(out,open('~/w/tts/lines.json','w'))
