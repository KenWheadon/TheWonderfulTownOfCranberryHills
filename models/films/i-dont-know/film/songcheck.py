"""songcheck.py LETTERS a-b ... : two speech recognisers listen to these singers (out/*_song.npy), one by one and all together, between these beats"""
import sys,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); from beats import *; import sherpa_onnx as so
from scipy.signal import resample_poly
A=os.path.expanduser('~/w/speech/'); W=A+'sherpa-onnx-whisper-small.en/small.en-'; P=A+'sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
E=dict(whisper=so.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='en',num_threads=3),parakeet=so.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',num_threads=3,model_type='nemo_transducer'))
def hear(r,a):
    s=r.create_stream()
    try: s.set_option('max_tokens_per_second','40'); s.set_option('max_context_tokens','400')
    except Exception: pass
    z=np.zeros(6400,np.float32); s.accept_waveform(16000,np.concatenate([z,a.astype(np.float32),z])); r.decode_stream(s); return s.result.text.strip()
if __name__=='__main__':
    J={w:np.load(f'{H}/../out/{w}_song.npy').astype(float) for w in sys.argv[1]}; J['all']=sum(J.values()); S=[tuple(map(float,x.split('-'))) for x in sys.argv[2:]]
    for k,v in J.items():
        v=resample_poly(v,2,3); v=v/abs(v).max()*.7
        for a,b in S:
            x=v[int(max(0,at(a)-.1)*16000):int(at(b)*16000)]
            if abs(x).max()>.05: print(k,a,b,*(f'| {hear(r,x)}' for r in E.values()),flush=True)
