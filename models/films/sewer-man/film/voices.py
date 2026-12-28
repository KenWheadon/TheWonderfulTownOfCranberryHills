import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('~/w/assets/kokoro-v1.0.onnx','~/w/assets/voices-v1.0.bin')
S,C='bm_george','af_kore'
L=[('s1',S,"Good afternoon. One large pepperoni pizza, please.",.95),
('c1',C,"One large pepperoni.",.95),
('s2',S,"This is pineapple.",.9),
('c2',C,"Yes.",.9),
('s3',S,"I ordered pepperoni.",.92),
('s4',S,"This is a shoe.",.85),
('c4',C,"It's a large.",.9),
('s5',S,"This is a sewer grate.",.85),
('c5',C,"With pepperoni.",.9),
('s6',S,"That's enough!",.88),
('c6',C,"Large pepperoni.",.92),
('s7',S,"They ate it. They ate all of it.",.88),
('s8',S,"I waited forty minutes. I had a coupon!",.95),
('c8',C,"Do you want to order another one?",.95),
('s9',S,"One. Large. Pepperoni.",.8),
('c9',C,"One large shoe.",.95)]
out={}
for i,v,t,sp in L:
    a,sr=k.create(t,voice=v,speed=sp,lang='en-gb' if v==S else 'en-us')
    ph=k.tokenizer.phonemize(t,'en-gb' if v==S else 'en-us')
    a=np.asarray(a).squeeze(); nz=np.where(abs(a)>.01)[0]; a=a[max(0,nz[0]-600):nz[-1]+2400]
    a=a/abs(a).max()*.8
    sf.write(f'tts/{i}.wav',a,sr); out[i]=dict(dur=len(a)/sr,ph=ph,text=t,who='S' if v==S else 'C'); print(i,round(len(a)/sr,2),ph)
json.dump(out,open('tts/lines.json','w'))
