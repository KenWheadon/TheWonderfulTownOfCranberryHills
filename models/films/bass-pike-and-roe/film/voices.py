import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('~/w/assets/kokoro-v1.0.onnx','~/w/assets/voices-v1.0.bin')
F,B,S='am_onyx','bf_emma','am_michael'
L=[('f1',F,"Bass, Pike and Roe!",1.05),('f2',F,"Your paperwork? Gone by five!",1.08),('f3',F,"Divorce papers?",1.05),('f4',F,"Gone! Still married!",1.0),('f5',F,"Small print? Gone!",1.02),('f6',F,"Evidence? Gone!",1.0),
('s1',S,"Destroying evidence, is a crime.",.82),('b1',B,"Gone by five.",.86)]
FIX={'f1':('bˈeɪs','bˈæs')}      # the fish, not the guitar
out={}
for i,v,t,sp in L:
    la='en-gb' if v==B else 'en-us';ph=k.tokenizer.phonemize(t,la);raw=ph
    if i in FIX:ph=ph.replace(*FIX[i])
    a,sr=k.create(ph,voice=v,speed=sp,lang=la,is_phonemes=True);a=np.asarray(a).squeeze()
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400];a=a/abs(a).max()*.8;sf.write(f'tts/{i}.wav',a,sr);out[i]=dict(dur=len(a)/sr,ph=ph,text=t);print(i,round(len(a)/sr,2),raw,ph)
json.dump(out,open('tts/lines.json','w'))
