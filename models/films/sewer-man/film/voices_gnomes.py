import numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('~/w/assets/kokoro-v1.0.onnx','~/w/assets/voices-v1.0.bin')
for i,(v,t) in enumerate([('am_puck','Pizza! Pizza! Pizza!'),('am_fenrir','Pepperoni! Yes! Pepperoni!'),('bm_fable','Get the pizza! Go, go, go!'),('am_echo','Mmm! Mmm. Oh, that is good.'),('bm_lewis','Pizza pizza pizza pizza!')]):
    a,sr=k.create(t,voice=v,speed=.85,lang='en-us');sf.write(f'tts/g{i}.wav',np.asarray(a).squeeze(),sr)
