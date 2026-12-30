"""hear.py [MIX.wav] : two speech recognisers listen to every line, alone and in the mix (pip install sherpa-onnx, and its whisper-small.en and parakeet-tdt-0.6b-v2 models in ~/w/speech)"""
import sys,os,re,subprocess,numpy as np; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import sherpa_onnx as so
A=os.environ.get('SPEECH',os.path.expanduser('~/w/speech/')); W=A+'sherpa-onnx-whisper-small.en/small.en-'; P=A+'sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
SAY=dict(p1='Excuse me? Are you eating me?',p2="I'm a person! I have a mortgage!",p3='Aaah!',p4="Fish! I'm covered in fish!",p5='Oh no.',p6='That was my spine!',p7='Who wants it now?',p8='Oh my God!',p9="I'm a person! I have a",pa='Mm. Oh no.',**{f'g{i}':'Business is good.' for i in range(1,7)},n1='Oh. Sorry.',n2='Rates went up.',n3="Now he's underwater.",n4='They flip houses.',n5='Ooh. It comes with ham.')
def engines(): return dict(whisper=so.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='en',num_threads=4),parakeet=so.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',num_threads=4,model_type='nemo_transducer'))
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
def hear(r,a,pad=.4): s=r.create_stream(); z=np.zeros(int(pad*16000),np.float32); s.accept_waveform(16000,np.concatenate([z,a.astype(np.float32),z])); r.decode_stream(s); return s.result.text.strip()
def norm(s): return [w for w in re.sub('[^a-z ]',' ',s.lower().replace("'",'')).split() if w not in('hm','hmm','mm','mmm','um','ooh','oh')]
if __name__=='__main__':
    E=engines()
    if len(sys.argv)<2:
        for n,s in SAY.items(): v=load(f'{HERE}/../vo/{n}.mp3'); H={k:hear(r,v) for k,r in E.items()}; print(n,'ok ' if any(norm(h)==norm(s) for h in H.values()) else 'BAD',f'[{s}]',H)
    else:
        from shots import SHOTS,START; mix=load(sys.argv[1])
        for s in SHOTS:
            for n,t in s.get('vo',[]): g=START[s['id']]+t; L=len(load(f'{HERE}/../vo/{n}.mp3')); m=mix[int(max(0,g-.15)*16000):int((g+.2)*16000)+L]; H={k:hear(r,m) for k,r in E.items()}; print(s['id'],n,'ok ' if any(norm(h)==norm(SAY[n]) for h in H.values()) else 'BAD',f'[{SAY[n]}]',H)
