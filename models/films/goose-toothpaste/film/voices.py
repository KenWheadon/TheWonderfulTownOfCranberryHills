import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('~/w/assets/kokoro-v1.0.onnx','~/w/assets/voices-v1.0.bin')
D=('bm_lewis',.95,-2.5);T=('bm_daniel',1.0,2);K=('bf_lily',.95,4.5)
L=[('d1',D,"Kids. We're out of toothpaste."),('t1',T,"So buy some."),('d2',D,"No. In times of need... we use the goose."),
('d3',D,"Few people know this. A goose is full of toothpaste."),('t2',T,"Dad. That's not a thing."),
('d4',D,"Step one. Be polite. Good evening, madam."),('d5',D,"Step two. A gentle tickle."),('d6',D,"There. Naturally occurring."),
('t3',T,"It has stripes?"),('d7',D,"Now you try. Gently."),('k1',K,"Tickle tickle tickle!"),('d8',D,"That's the extra whitening."),('k2',K,"I did it!"),
('t4',T,"Why does it have teeth?"),('d9',D,"Because it brushes.")]
out={}
for i,(v,sp,st),t in L:
    la='en-gb';r=2**(st/12);a,sr=k.create(t,voice=v,speed=sp/r,lang=la);a=np.asarray(a).squeeze();n=int(len(a)/r);a=np.interp(np.arange(n)*r,np.arange(len(a)),a)
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400];a=a/abs(a).max()*.8;sf.write(f'~/w/tts/{i}.wav',a,sr);out[i]=dict(dur=len(a)/sr,ph=k.tokenizer.phonemize(t,la),text=t);print(i,round(len(a)/sr,2),t)
json.dump(out,open('~/w/tts/lines.json','w'))
