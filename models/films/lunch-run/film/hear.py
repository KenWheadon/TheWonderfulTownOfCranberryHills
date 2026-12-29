"""hear.py [MIX.wav] : two speech recognisers listen to every line: alone, in the mix, and as a phone plays it"""
import sys,os,re,subprocess,json,numpy as np; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import sherpa_onnx as so
A='~/w/speech/'; W=A+'sherpa-onnx-whisper-small.en/small.en-'; P=A+'sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
SAY=dict(p1='SANDWICH! TODAY ONLY!',p2='Woo-hoo-hoo!',p3='BREAD!',p4='BREAD!',p5='MUSTARD!',d1="Where's the meat?",p6='OHHH.',p7="I'm the ham!",p8='HNNNGH!',p10='One sandwich.',p11='TWO me!',v1="I'm vegetarian.")
def engines(): return dict(whisper=so.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='en',num_threads=3),parakeet=so.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',num_threads=3,model_type='nemo_transducer'))
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
def hear(r,a,pad=.4): s=r.create_stream(); z=np.zeros(int(pad*16000),np.float32); s.accept_waveform(16000,np.concatenate([z,a.astype(np.float32),z])); r.decode_stream(s); return s.result.text.strip()
def phone(a,snr=14):
    X=np.fft.rfft(a); f=np.fft.rfftfreq(len(a),1/16000); a=np.fft.irfft(X/(1+(350/np.maximum(f,1))**6)/(1+(f/6500)**8),len(a)); r=np.random.default_rng(1).normal(size=len(a)); q=np.fft.rfft(r)/np.maximum(np.fft.rfftfreq(len(a),1/16000),60)**.5; r=np.fft.irfft(q,len(a)); v=np.sqrt(np.mean(a**2)); return a+r/np.sqrt(np.mean(r**2))*v*10**(-snr/20)
if __name__=='__main__':
    E=engines()
    if sys.argv[1]=='takes':      # the raw takes, word by word: which one is clearest
        seg=json.load(open(sys.argv[2]))
        for name,(tk,a,b) in seg.items(): x=load(f'~/w/vo/raw/{tk}.mp3')[int(a*16000):int(b*16000)]; x=x/np.abs(x).max()*.7; print(name,tk,{k:hear(r,x) for k,r in E.items()},{k:hear(r,phone(x)) for k,r in E.items()})
        sys.exit()
    mix=load(sys.argv[1]); L=json.load(open(sys.argv[2]))
    for n,(g,d) in L.items():
        v=load(f'~/w/vo/{n}.mp3'); m=mix[int(max(0,g-.12)*16000):int((g+d+.15)*16000)]; print(n,f'[{SAY.get(n,"")}]'); [print('   ',k,{e:hear(r,a) for e,r in E.items()}) for k,a in dict(alone=v,mix=m,phone=phone(m)).items()]
    print('WHOLE',{e:hear(r,mix) for e,r in list(E.items())[1:]})
