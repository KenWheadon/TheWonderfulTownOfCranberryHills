"""songcheck.py [line ...] : two speech recognisers listen to every recording on its own, in pieces where it falls silent"""
import sys,os,glob,subprocess,numpy as np,sherpa_onnx as so
A=os.path.expanduser('~/w/speech/'); W=A+'sherpa-onnx-whisper-small.en/small.en-'; P=A+'sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
E=dict(whisper=so.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='en',num_threads=4),parakeet=so.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',num_threads=4,model_type='nemo_transducer'))
def hear(r,a): s=r.create_stream(); z=np.zeros(6400,np.float32); s.accept_waveform(16000,np.concatenate([z,a.astype(np.float32),z])); r.decode_stream(s); T=getattr(s.result,'timestamps',None); return s.result.text.strip()+(' '+' '.join(f'{k.strip()}@{t-.4:.2f}' for k,t in zip(s.result.tokens,T)) if T and '-t' in sys.argv else '')
if __name__=='__main__':
    H=os.path.dirname(os.path.abspath(__file__)); L=[x for x in sys.argv[1:] if x!='-t']
    for f in sorted(glob.glob(H+'/../vo/*.mp3')):
        n=os.path.basename(f)[:-4]
        if L and n not in L: continue
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); print(n,*(f'| {hear(r,a)}' for r in E.values()),flush=True)
