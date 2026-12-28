import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('~/w/assets/kokoro-v1.0.onnx','~/w/assets/voices-v1.0.bin')
T=('am_michael',1.0,1.0);M=('am_puck',1.0,3.5);B=('am_onyx',.92,-3.0);C=('af_kore',.95,0);G=('bm_george',.92,-1.5)
L=[('t1',T,"Okay. Everybody act like one llama."),('b1',B,"I'm doing most of it."),('c1',C,"Next."),
('t2',T,"Hello. One ticket for Spaghetti Hands Two, please."),('c2',C,"That's three tickets."),
('t3',T,"No, no. One."),('c3',C,"There are three of you."),('t4',T,"But we're only going to take up the one seat!"),
('c4',C,"It's per llama."),('m1',M,"It does say each."),('t5',T,"Whose side are you on?"),('m2',M,"I'm on his back."),
('b2',B,"I can't even see the movie. I'm the legs."),
('t6',T,"Watch this. One seat."),('t7',T,"See? One seat."),
('c5',C,"So. Three tickets."),('g1',G,"One, please."),('c6',C,"Twelve dollars. Enjoy the movie."),('t8',T,"That is at least two llamas.")]
out={}
for i,(v,sp,st),t in L:
    la='en-gb' if v[0]=='b' else 'en-us';r=2**(st/12);a,sr=k.create(t,voice=v,speed=sp/r,lang=la);a=np.asarray(a).squeeze();n=int(len(a)/r);a=np.interp(np.arange(n)*r,np.arange(len(a)),a)
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400];a=a/abs(a).max()*.8;sf.write(f'~/w/tts/{i}.wav',a,sr);out[i]=dict(dur=len(a)/sr,ph=k.tokenizer.phonemize(t,la),text=t);print(i,round(len(a)/sr,2),t)
json.dump(out,open('~/w/tts/lines.json','w'))
