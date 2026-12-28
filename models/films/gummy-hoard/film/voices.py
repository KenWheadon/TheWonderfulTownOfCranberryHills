import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('~/w/assets/kokoro-v1.0.onnx','~/w/assets/voices-v1.0.bin')
D=('bm_lewis',.92,-2.5);M=('bf_isabella',.92,0);T=('bm_daniel',.95,2);K=('bf_lily',.92,4.5)
L=[('d1',D,"Family. I got bad news."),('d2',D,"There's no food."),('m1',M,"None?"),('d3',D,"None. I looked everywhere."),
('t1',T,"What's that on your sleeve?"),('d4',D,"Lint."),('k1',K,"What are we gonna eat?"),('d5',D,"Unfortunately, you're all just gonna have to fend for yourselves."),
('k2',K,"I'm four."),('d6',D,"Then you've had four years to prepare."),('d7',D,"I'll be in the back room. Being sad."),
('d8',D,"Except..."),('d9',D,"the gummy hoard is all mine!"),('d10',D,"Aye, gummies."),('d11',D,"Hey. Off. Get off."),('d12',D,"That's too many gummies."),('d13',D,"Oh no."),
('k3',K,"Dad?"),('t2',T,"Is that soup?"),('d14',D,"Still gummies... mine.")]
out={}
for i,(v,sp,st),t in L:
    la='en-gb';r=2**(st/12);a,sr=k.create(t,voice=v,speed=sp/r,lang=la);a=np.asarray(a).squeeze();n=int(len(a)/r);a=np.interp(np.arange(n)*r,np.arange(len(a)),a)
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400];a=a/abs(a).max()*.8;sf.write(f'~/w/tts/{i}.wav',a,sr);out[i]=dict(dur=len(a)/sr,ph=k.tokenizer.phonemize(t,la),text=t);print(i,round(len(a)/sr,2),t)
json.dump(out,open('~/w/tts/lines.json','w'))
