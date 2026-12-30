"""heard.py [LINE...] : a speech recogniser listens to each line alone"""
import sys,os,re,subprocess,numpy as np, sherpa_onnx as so
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); from voices import L
P='~/asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'; r=so.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',model_type='nemo_transducer',num_threads=2)
ld=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); n_=lambda s:re.sub('[^a-z ]','',s.lower().replace('-',' ')).split(); Z=np.zeros(8000,np.float32)
def hear(a): q=r.create_stream(); q.accept_waveform(16000,np.concatenate([Z,a,Z])); r.decode_stream(q); return q.result.text.strip()
if __name__=='__main__':
    for n in sys.argv[1:] or L:
        a=ld(f'{H}/../vo/{n}.mp3'); h=hear(a); print('ok ' if n_(h)==n_(L[n][0]) else 'BAD',n,round(len(a)/16000,2),'|',L[n][0],'|',h)
