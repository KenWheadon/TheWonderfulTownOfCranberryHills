import sys,os,json,re,subprocess,numpy as np,warnings; warnings.filterwarnings('ignore')
W='~/w/'; A='~/w/voice/'
SM=dict(v='am_echo',s=.85,p=0)                          # voices-kokoro.json
BZ=dict(v='am_michael+am_puck',s=.83,p=1)
CP=dict(v='bm_george+am_michael',s=.92,p=-1.5)
AT=dict(v='af_heart+bf_emma',s=.95,p=0)
TK=dict(v='am_liam+am_santa',s=.84,p=1)                # voices-kokoro.json, just awake
GR=dict(v='am_echo+am_santa',s=.78,p=2)
L={
 'n1':(GR,"Flying to work?"),
 's1':(SM,"No."),
 's2':(dict(SM,s=1.02),"Nine o'clock. Never late."),
 'a1':(AT,"Chicken, or fish?"),
 'b1':(BZ,"Chicken."),
 'c1':(CP,"After you."),
 's3':(SM,"After you."),
 's4':(SM,"Traffic."),
 'c2':(CP,"Ladies and gentlemen. We have begun our descent."),
 'a2':(AT,"Chicken, or fish?"),
 'b2':(BZ,"Still chicken."),
 's5':(SM,"We only have fish."),
 'c3':(CP,"We have now reached our cruising altitude."),
 'a3':(AT,"One chicken."),
 'b3':(BZ,"Thank you."),
 's6':(dict(SM,s=.90),"You are birds. Fly."),
 'b4':(BZ,"I'm a chicken."),
 'a4':(AT,"I just run."),
 'b5':(BZ,"How do you do it?"),
 's7':(SM,"Do what?"),
 's9':(SM,"Family size."),
 'b6':(BZ,"This is not better."),
 'b7':(BZ,"Fine. I'll have the fish."),
 'c4':(CP,"We have landed. Please remain seated."),
 'b8':(BZ,"Wait. You can fly?"),
 's10':(dict(SM,s=.97),"Of course not."),
 's12':(SM,"Chicken, or fish?"),
 's13':(SM,"Carpool."),
 't1':(TK,"Did I miss breakfast?"),
 's11':(dict(SM,s=.95),"I'm just a sushi man."),
}
def main(only=None):
    from kokoro_onnx import Kokoro
    k=Kokoro(A+'kokoro-v1.0.onnx',A+'voices-v1.0.bin'); wj=W+'film/words.json'; J=json.load(open(wj)) if only else {}
    os.makedirs(W+'vo',exist_ok=True)
    for n,(c,txt) in L.items():
        if only and n not in only: continue
        ns=c['v'].split('+'); st=sum(k.get_voice_style(x) for x in ns)/len(ns); r=2**(c['p']/12); parts=[];times=[];at=.05
        for s in re.findall(r"\S.*?(?:[.!?]+(?=\s|$)|$)",txt):
            v,sr=k.create(s,voice=st,speed=min(max(c['s']/r,.5),2.),lang='en-gb' if c['v'][0]=='b' else 'en-us'); v=np.asarray(v).squeeze(); v=np.interp(np.arange(int(len(v)/r))*r,np.arange(len(v)),v)
            on=np.where(abs(v)>.01)[0]; v=v[on[0]:on[-1]+1]; v=v/np.sqrt((v[abs(v)>.03]**2).mean()); g=.35 if times else at; parts+=[np.zeros(int(g*sr)),v]; at+=.35 if times else 0; d=len(v)/sr; times.append([round(at,2),round(at+d,2),re.sub('[^a-z ]','',s.lower().replace('-',' ')).strip()]); at+=d
        v=np.concatenate(parts+[np.zeros(int(.1*sr))]); v=v/abs(v).max()*.8
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-q:a','2',f'{W}vo/{n}.mp3'],input=v.astype('<f4').tobytes(),check=True); J[n]=times; print(n,round(len(v)/sr,2),txt)
    json.dump(J,open(wj,'w'))
def hear():
    import sherpa_onnx as so
    P=A+'sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'; H=A+'sherpa-onnx-whisper-small.en/small.en-'
    E=dict(parakeet=so.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',model_type='nemo_transducer',num_threads=4),whisper=so.OfflineRecognizer.from_whisper(encoder=H+'encoder.int8.onnx',decoder=H+'decoder.int8.onnx',tokens=H+'tokens.txt',language='en',num_threads=4))
    for n,(c,t) in L.items():
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{W}vo/{n}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); a=np.concatenate([np.zeros(6400,np.float32),a,np.zeros(6400,np.float32)]); o=[]
        for e,r in E.items(): s=r.create_stream(); s.accept_waveform(16000,a); r.decode_stream(s); o.append(s.result.text.strip())
        print(n,'|',t,'|',' || '.join(o))
if __name__=='__main__':
    if sys.argv[1]=='hear': hear()
    else: main(sys.argv[2:] or None)
