import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('~/w/assets/kokoro-v1.0.onnx','~/w/assets/voices-v1.0.bin')
F,E,C='am_onyx','bm_lewis','crab'
L=[('p1',C,"Still... gummies mine.",1.0),('f1',F,"You're a puddle.",.86),('p2',C,"Gummies mine.",1.0),('f2',F,"I heard you ate an eel.",.88),('p3',C,"Aye. Eel.",1.0),
('f3',F,"Let's do lunch.",.85),('f4',F,"The burger place crashed out. So it's all basically free.",.92),('p4',C,"Aye! Burgers!",1.0),('p5',C,"Too salty!",1.05),
('e1',E,"Thank goodness for the burgers.",.82),('e2',E,"I knew there was a use for them.",.82),('e3',E,"Zero.",.75),('f5',F,"That's rough.",.85),('e4',E,"Might as well be crispy.",.80),
('e5',E,"Crispy.",.75),('f6',F,"Good lunch.",.85),('p6',C,"Fries... mine.",1.0)]
out={}
for i,v,t,sp in L:
    la='en-us' if v==F else 'en-gb';a,sr=k.create(t,voice=E if v==C else v,speed=sp*(1.063 if v==C else 1),lang=la);ph=k.tokenizer.phonemize(t,la);a=np.asarray(a).squeeze()
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400];a=a/abs(a).max()*.8
    r={E:.93,C:2**(-2.5/12)}.get(v,1)
    if r!=1:a=np.interp(np.arange(0,len(a),r),np.arange(len(a)),a)
    sf.write(f'tts/{i}.wav',a,sr);out[i]=dict(dur=len(a)/sr,ph=ph,text=t);print(i,round(len(a)/sr,2),ph)
json.dump(out,open('tts/lines.json','w'))
