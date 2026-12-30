"""voices.py [names] : records the assistant's lines with Kokoro.  voices.py hear : two speech recognisers listen to every line.
Business Meh (m1, m13) and Gold Suit Man (p1 to pd) speak with their own old ElevenLabs recordings, from Business Meh and Business Is Good."""
import sys,os,json,re,subprocess,numpy as np,warnings; warnings.filterwarnings('ignore')
W=os.path.expanduser('~/w/'); A=os.path.expanduser('~/w/voice/')
AS=dict(v='af_river+bf_lily',s=.92,p=1.5)
L={
 'a0':(AS,"Good morning, Business Meh."),
 'a1':(AS,"It's for sale."),
 'a2':(AS,"Then make an offer."),
 'a3':(AS,"The Zebra has a negotiator."),
 'a4':(AS,"There is an offer on the table."),
 'a5':(AS,"The offer is off the table."),
 'a6':(AS,"There is money on the table."),
 'a7':(AS,"The money is off the table."),
 'a9':(AS,"There is a house on the table."),
 'a8':(AS,"The offer is back on the table."),
}
OLD={'m1':"Business.",'m2o':"Ooh!",'m3':"Aaah... it's so FAR!",'m9':"And I have ARMS... but I don't WANNA!",'m12':"It's in another ZIP CODE!",'m6':"Business.",'m10':"And THAT... is called negotiating.",'p1':"BUSINESS IS GOOD!",'p4':"Business... is good.",'p2':"Business is good!",'p3':"Business is good.",'z21':"You see anybody with a lamp?",'zl':"That's my lamp.",'z4':"That's my house.",'z14':"Oh, thank goodness.",'zh':"Where's my house?"}
def main(only=None):
    from kokoro_onnx import Kokoro
    k=Kokoro(A+'kokoro-v1.0.onnx',A+'voices-v1.0.bin'); wj=W+'film/words.json'; J=json.load(open(wj))
    for n,(c,txt) in L.items():
        if only and n not in only: continue
        ns=c['v'].split('+'); st=sum(k.get_voice_style(x) for x in ns)/len(ns); r=2**(c['p']/12); parts=[];times=[];at=.05
        for s in re.findall(r"\S.*?(?:[.!?]+(?=\s|$)|$)",txt):
            v,sr=k.create(s,voice=st,speed=min(max(c['s']/r,.5),2.),lang='en-us'); v=np.asarray(v).squeeze(); v=np.interp(np.arange(int(len(v)/r))*r,np.arange(len(v)),v)
            pk=abs(v).max(); e=np.sqrt(np.convolve(v*v,np.ones(240)/240,'same')); on=np.where(e>.045*pk)[0]; v=v[max(0,on[0]-480):on[-1]+480]; q=np.ones(len(v)); q[-900:]=np.linspace(1,0,900); q[:200]=np.linspace(0,1,200); v=v*q; v=v/np.sqrt((v[abs(v)>.03]**2).mean()); g=.35 if times else at; parts+=[np.zeros(int(g*sr)),v]; at+=.35 if times else 0; d=len(v)/sr; times.append([round(at,2),round(at+d,2),re.sub('[^a-z ]','',s.lower().replace('-',' ')).strip()]); at+=d
        v=np.concatenate(parts+[np.zeros(int(.1*sr))]); v=v/abs(v).max()*.8
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-q:a','2',f'{W}vo/{n}.mp3'],input=v.astype('<f4').tobytes(),check=True); J[n]=times; print(n,round(len(v)/sr,2),txt)
    json.dump(J,open(wj,'w'))
def load16(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
def ears(n=2):
    import sherpa_onnx as so
    P=A+'sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'; H=A+'sherpa-onnx-whisper-small.en/small.en-'
    return dict(parakeet=so.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',model_type='nemo_transducer',num_threads=n),whisper=so.OfflineRecognizer.from_whisper(encoder=H+'encoder.int8.onnx',decoder=H+'decoder.int8.onnx',tokens=H+'tokens.txt',language='en',num_threads=n))
def said(r,a): s=r.create_stream(); s.accept_waveform(16000,np.concatenate([np.zeros(6400,np.float32),a.astype(np.float32),np.zeros(6400,np.float32)])); r.decode_stream(s); return s.result.text.strip()
def hear():
    E=ears()
    for n,t in {**{k:v[1] for k,v in L.items()},**OLD}.items(): a=load16(f'{W}vo/{n}.mp3'); print(n,round(len(a)/16000,2),'|',t,'|',' || '.join(said(r,a) for r in E.values()),flush=True)
if __name__=='__main__': hear() if sys.argv[1:]==['hear'] else main(sys.argv[1:])
