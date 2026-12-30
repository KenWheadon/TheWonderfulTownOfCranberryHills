"""songcheck.py [who ...] : two speech recognisers listen to the singers alone and together"""
import sys,os,numpy as np,sherpa_onnx as so
from scipy.signal import resample_poly
from beats import *
A=os.path.expanduser('~/w/speech/'); W=A+'sherpa-onnx-whisper-small.en/small.en-'; P=A+'sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
E=dict(whisper=so.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='en',num_threads=4),parakeet=so.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',num_threads=4,model_type='nemo_transducer'))
def hear(r,a): s=r.create_stream(); z=np.zeros(6400,np.float32); s.accept_waveform(16000,np.concatenate([z,a.astype(np.float32),z])); r.decode_stream(s); return s.result.text.strip()
if __name__=='__main__':
    J=dict(np.load('../out/song.npz')); J['all']=sum(J.values())/3
    for k in sys.argv[1:] or ['c','d','l','all']:
        v=resample_poly(J[k].astype(float),2,3); v=v/abs(v).max()*.7
        for nm,a,b in(('chorus1',63.5,80),('chorus2',79.5,96),('verse',95.5,112),('move',125.5,134),('sorry',135.5,143),('recruit',31,63)):
            x=v[int(at(a)*16000):int(at(b)*16000)]
            if abs(x).max()>.05: print(k,nm,*(f'| {e}: {hear(r,x)}' for e,r in E.items()),flush=True)
