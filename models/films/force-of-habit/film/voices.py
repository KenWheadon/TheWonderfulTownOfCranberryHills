import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('~/w/assets/kokoro-v1.0.onnx','~/w/assets/voices-v1.0.bin')
J=('bm_fable',.98,.8);JP=('bm_fable',1.12,3.5);K=('bf_isabella',.92,0);H=('am_michael',1.0,-1);C=('bm_daniel',1.0,0);M=('bf_emma',.98,0);B=('af_bella',.9,6.5);Q=('bm_george',.90,-2.5)
L=[('a1',J,"Only my own three balls today. Nobody else's things. I am cured."),
('k1',K,"Excuse me. Is that my pie?"),('a2',J,"No, no. These are my juggling balls. Ball. Ball."),('a2b',J,"Pie."),
('a3',JP,"That's not a ball!"),('k2',K,"That was apple."),('a4',J,"Right. New street. New me."),
('h1',H,"Is that my hat?"),('c1',C,"Is that my chicken?"),('m1',M,"Excuse me. Have you seen my baby?"),
('a5',J,"Sorry, madam. I've got my hands full."),('a6',J,"That's a baby."),('a7',JP,"That's a baby!"),
('b1',B,"Again."),('a8',J,"Your Majesty, I am cured. I only juggle what's mine."),('q1',Q,"Then put me down."),('a9',J,"Oh, no."),
('a10',J,"These aren't mine either."),('s1',JP,"Aaaaaah!"),('s2',JP,"Waaaaaaah!"),('s3',('bf_emma',1.0,2),"Aaaaaah!")]
out={}
for i,(v,sp,st),t in L:
    la='en-gb' if v[0]=='b' else 'en-us';r=2**(st/12);a,sr=k.create(t,voice=v,speed=sp/r,lang=la);a=np.asarray(a).squeeze();n=int(len(a)/r);a=np.interp(np.arange(n)*r,np.arange(len(a)),a)
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400];a=a/abs(a).max()*.8;sf.write(f'~/w/tts/{i}.wav',a,sr);out[i]=dict(dur=len(a)/sr,ph=k.tokenizer.phonemize(t,la),text=t);print(i,round(len(a)/sr,2),t)
json.dump(out,open('~/w/tts/lines.json','w'))
