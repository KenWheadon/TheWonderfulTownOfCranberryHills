"""hearlines.py [FILE] [names] : two speech recognisers listen to every line alone (vo/), or, with a sound file first, to every shot of the finished mix"""
import sys,os,subprocess,numpy as np,sherpa_onnx as so; H=os.path.dirname(os.path.abspath(__file__)); A=H+'/../speech/'; W=A+'sherpa-onnx-whisper-small.en/small.en-'; P=A+'sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'; sys.path.insert(0,H)
E=dict(whisper=so.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='en',num_threads=2),parakeet=so.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',num_threads=2,model_type='nemo_transducer'))
def hear(r,x): s=r.create_stream(); s.accept_waveform(16000,np.r_[np.zeros(4000),x,np.zeros(6000)].astype(np.float32)); r.decode_stream(s); return s.result.text.strip()
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
a=sys.argv[1:]
if a and os.path.exists(a[0]):
    import bpy; from shots import FILM as SHOTS,START; v=load(a[0])
    for s in SHOTS:
        if s.get('vo') and (not a[1:] or s['id'] in a[1:]): t=START[s['id']]; print(s['id'],[q[0] for q in s['vo']],*('| '+hear(r,v[max(0,int((t-.1)*16000)):int((t+s['s']+.25)*16000)]) for r in E.values()),flush=True)
else:
    for n in a or sorted(f[:-4] for f in os.listdir(H+'/../vo') if f.endswith('.mp3')): x=load(f'{H}/../vo/{n}.mp3'); print(n,*('| '+hear(r,x) for r in E.values()),flush=True)
