"""hear.py [SONG] : two speech recognisers write down every sung and spoken line, from a finished song or, without one, from the voice alone. The models: see songcheck.py in films/please-hold/film."""
import sys,os,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); import sherpa_onnx as so; from score import *
A=os.path.expanduser('~/w/speech/'); W=A+'sherpa-onnx-whisper-small.en/small.en-'; P=A+'sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
E=[so.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='en',num_threads=4),so.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',num_threads=4,model_type='nemo_transducer')]
def hear(r,a): s=r.create_stream(); z=np.zeros(6400,np.float32); s.accept_waveform(16000,np.concatenate([z,a/(abs(a).max()+1e-6)*.7,z]).astype(np.float32)); r.decode_stream(s); return s.result.text.strip()
if len(sys.argv)>1: F=sys.argv[1]; off=PRE
else: F=H+'/vo/song_v.mp3'; off=0
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
L=[(n[0][0],n[-1][0]+n[-1][1]+.3,t) for t,n,_ in VOID]+([(b-.3,b+6.5,t) for _,b,t in SAY]+[(47.7,52,'(records) Living Records!'),(63.7,68,'(records) Living Records!')]+([(253.6,257.5,'(goat) Living Rec')] if FILM else []) if off else [])
for a,b,t in sorted(L): print(f'{t:42}','|',' | '.join(hear(r,v[int(max(0,off+at(a)-.15)*16000):int((off+at(b))*16000)]) for r in E),flush=True)
