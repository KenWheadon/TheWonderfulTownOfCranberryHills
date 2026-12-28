import os,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
k=Kokoro(os.path.expanduser('~/w/assets/kokoro-v1.0.onnx'),os.path.expanduser('~/w/assets/voices-v1.0.bin'))
for n,t,v,sp in[('h1',"Honey? Are there beans out here?",'am_puck',.95),('w1',"No.",'af_heart',.8),('w2',"There are no beans.",'af_heart',.85),('h2',"I'm stepping on something.",'am_puck',.95),('w3',"That's the dog.",'af_heart',.85),('a1',"Good evening. There are no beans in this bathroom.",'bm_george',.92),('w4',"Finally.",'af_heart',.75),('a2',"This just in.",'bm_george',.85),('a3',"Beans.",'bm_george',.8),('h3',"Honey?",'am_puck',.9),('w5',"Don't come in.",'af_heart',.85)]:
    a,sr=k.create(t,voice=v,speed=sp,lang='en-us'); sf.write(f'snd/{n}.wav',a,sr)
    e=[round(float(np.sqrt(np.mean(a[i:i+sr//24]**2)))*10) for i in range(0,len(a)-sr//24,sr//24)]; print(n,len(e),e)
