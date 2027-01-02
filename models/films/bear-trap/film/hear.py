"""hear.py [MIX.wav] : two speech recognisers listen to every line: alone, in the mix, and in the mix as a phone in a noisy room plays it"""
import sys,os,re,subprocess,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sherpa_onnx as so
A=os.path.expanduser('~/w/speech/'); W=A+'sherpa-onnx-whisper-small.en/small.en-'; P=A+'sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
SAY=dict(n1='Soup. Please.',n2="I'm never late.",n3="It's one fifty nine.",n4="Then I'll have the soup.",n5='Nobody move.',n6='I said, nobody move.',d1='Lunch ends at two.',d2='So it is.',d3="Soup's ready at two.",d4='Lunch ends at two.',d6="That's four pies.",d7="I'm on till six.",d8="Careful. It's hot.",d9='Give it a minute.',p1='I have eaten this pie four times.',c1='Cuckoo! Cuckoo!',c2='Cuckoo. Cuckoo.',c3='Two.')
def engines(): return dict(whisper=so.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='en',num_threads=4),parakeet=so.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',num_threads=4,model_type='nemo_transducer'))
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
def hear(r,a,pad=.4): s=r.create_stream(); z=np.zeros(int(pad*16000),np.float32); s.accept_waveform(16000,np.concatenate([z,a.astype(np.float32),z])); r.decode_stream(s); return s.result.text.strip()
def norm(s):
    s=s.lower().replace("'",'').replace('1:59','one fifty nine').replace('159','one fifty nine').replace('1.59','one fifty nine')
    for a,b in(('2:00','two'),('2','two'),('4','four'),('6','six'),('until','till')): s=s.replace(a,b)
    s=re.sub(r'\b(pis|pi s)\b','pies',s.replace('soops','soups')); s=s.replace('cuckoo','cuckoo').replace('coo coo','cuckoo').replace('cuckoos','cuckoo'); return re.sub('[^a-z ]',' ',s).split()
def phone(a,snr=14):
    """a small speaker, across a room with some noise"""
    X=np.fft.rfft(a); f=np.fft.rfftfreq(len(a),1/16000); a=np.fft.irfft(X/(1+(350/np.maximum(f,1))**6)/(1+(f/6500)**8),len(a)); r=np.random.default_rng(1).normal(size=len(a)); q=np.fft.rfft(r)/np.maximum(np.fft.rfftfreq(len(a),1/16000),60)**.5; r=np.fft.irfft(q,len(a)); v=np.sqrt(np.mean(a**2)); return (a+r/np.sqrt(np.mean(r**2))*v*10**(-snr/20))
if __name__=='__main__':
    import bpy; from shots import SHOTS,START
    E=engines(); mix=load(sys.argv[1]) if len(sys.argv)>1 else None; bad=0
    for s in SHOTS:
        for n,t in s.get('vo',[]):
            v=load(f'{os.path.dirname(os.path.abspath(__file__))}/../vo/{n}.mp3'); g=START[s['id']]+t; T={'alone':v}
            if mix is not None: m=mix[int(max(0,g-.15)*16000):int((g+len(v)/16000+.2)*16000)]; T.update(mix=m,phone=phone(m),noisy=phone(m,5))
            print(f"{s['id']} {n} [{SAY[n]}]")
            for k,a in T.items():
                for e,r in E.items(): h=hear(r,a); ok=norm(h)==norm(SAY[n]); bad+=not ok; print('   ','ok ' if ok else 'BAD',k,e,'' if ok else '-> '+h)
    print('bad',bad)
