"""The voice lines. The finished recordings are in tts/, so only a missing one is recorded again:
delete tts/<key>.wav to redo it. A line in two parts is spoken in two goes and joined, with `gap` seconds between."""
import json,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
F=('am_onyx',.86,0);F2=('am_onyx',.88,0);M=('af_heart',.86,-1.);K1=('af_nova',.92,3.2);K2=('af_bella',.90,5.5)
L=[('m1',M,"There. Now he'll know he's wanted."),('k1a',K1,"What about the small print?"),('m2',M,"Everybody reads the small print."),
('k2a',K2,"Somebody burnt Dad."),('m3',M,"Put up another one."),('k1b',K1,"Who would do this?"),('m4',M,"A monster."),
('f1',F,"Wanted."),('f2',F,"By the law."),('f3',F,"This is about the go-kart."),('f4',F,"Never happened."),
('f5',F,"Dinner is at six."),('f5b',F2,"That's when,|they raid the house."),('f6',F,"Their sketch artist is terrible."),
('m5',M,"Excuse me, sir. Have you seen this man?"),('f8',F,"Oh."),('f7',F,"Never seen him in my life."),('k2b',K2,"He looked like Dad."),
('m6',M,"Your father isn't on fire."),('f9',F,"They want milk."),('f10',F,"So the law can be bought.")]
os.makedirs('tts',exist_ok=True);out=json.load(open('tts/lines.json')) if os.path.exists('tts/lines.json') else {};k=None
for i,(v,sp,st),t in L:
    if i in out and os.path.exists(f'tts/{i}.wav'):continue
    k=k or Kokoro('~/w/assets/kokoro-v1.0.onnx','~/w/assets/voices-v1.0.bin');r=2**(st/12);parts=t.split('|');A=[]
    for p in parts:
        a,sr=k.create(p,voice=v,speed=sp/r,lang='en-us');a=np.asarray(a).squeeze();n=int(len(a)/r);a=np.interp(np.arange(n)*r,np.arange(len(a)),a)
        nz=np.where(abs(a)>.01)[0];A.append(a[max(0,nz[0]-600):nz[-1]+2400])
    a=np.concatenate(A);a=a/abs(a).max()*.8;sf.write(f'tts/{i}.wav',a,sr)
    out[i]=dict(dur=len(a)/sr,ph=' '.join(k.tokenizer.phonemize(p,'en-us') for p in parts),text=' '.join(parts));print(i,round(len(a)/sr,2),out[i]['text'])
json.dump(out,open('tts/lines.json','w'))
