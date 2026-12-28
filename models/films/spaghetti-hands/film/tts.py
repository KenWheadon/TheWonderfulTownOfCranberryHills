import os,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
k=Kokoro(os.path.expanduser('~/w/assets/kokoro-v1.0.onnx'),os.path.expanduser('~/w/assets/voices-v1.0.bin'))
for n,t,v,sp in[('bite',"I'm gonna bite it.",'am_michael',.88),('cop',"License and registration.",'am_onyx',.86),('yes',"Yes!",'am_michael',.85),('aah',"Aaaaaaah!",'am_michael',.7),('sigh',"Hm.",'am_michael',.8)]:
    a,sr=k.create(t,voice=v,speed=sp,lang='en-us'); sf.write(f'snd/{n}.wav',a,sr)
    e=[round(float(np.sqrt(np.mean(a[i:i+sr//24]**2))),2) for i in range(0,len(a)-sr//24,sr//24)]; print(n,sr,len(a)/sr,e)
