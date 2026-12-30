"""hearmix.py [MIX.wav] : a speech recogniser listens for every line inside the finished mix"""
import sys,subprocess,re,numpy as np,bpy
import sherpa_onnx as so; from shots import SHOTS,START; from voices import L
P='~/asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'; r=so.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',model_type='nemo_transducer',num_threads=1)
ld=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
m=ld(sys.argv[1] if len(sys.argv)>1 else '../out/mix.wav'); n_=lambda s:re.sub('[^a-z ]','',s.lower()).split()
for s in SHOTS:
    for n,t in s.get('vo',[]):
        d=len(ld(f'../vo/{n}.mp3'))/16000; g=START[s['id']]+t; a=m[int(max(0,g-.12)*16000):int((g+d+.12)*16000)]; q=r.create_stream(); q.accept_waveform(16000,np.concatenate([np.zeros(6400,np.float32),a,np.zeros(6400,np.float32)])); r.decode_stream(q); h=q.result.text.strip(); print('ok ' if n_(h)==n_(L[n][0]) else 'BAD',n,'|',L[n][0],'|',h)
