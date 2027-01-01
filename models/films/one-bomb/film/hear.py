"""hear.py FILE[:from:to] ... : a speech recogniser listens"""
import sys,subprocess,numpy as np,sherpa_onnx as so
P='/home/user/sp/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'; r=so.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',num_threads=4,model_type='nemo_transducer')
for a in sys.argv[1:]:
    f,*w=a.split(':'); v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    if w: v=v[int(float(w[0])*16000):int(float(w[1])*16000)]
    z=np.zeros(8000,np.float32); s=r.create_stream(); s.accept_waveform(16000,np.concatenate([z,v,z])); r.decode_stream(s); print(a.split('/')[-1],'|',s.result.text.strip(),flush=True)
