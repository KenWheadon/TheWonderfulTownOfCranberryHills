"""voices.py KOKORO_FOLDER [line ...] : records the lines in lines.py with Kokoro. Writes vo/<line>.mp3 and words.json. Without names it records what is missing or has changed."""
import sys,os,json,re,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); from lines import CAST,LINES
K=sys.argv[1]; O=H+'/../vo/'; WJ=H+'/words.json'; DJ=O+'done.json'; W=json.load(open(WJ)); D=json.load(open(DJ)) if os.path.exists(DJ) else {}
from kokoro_onnx import Kokoro
k=Kokoro(K+'/kokoro-v1.0.onnx',K+'/voices-v1.0.bin')
def lifted(v,sr,st,wide=1.):
    """the same speaker, higher, and with more song in the sentence"""
    import pyworld; v=v.astype(np.float64); f,t=pyworld.harvest(v,sr); on=f>0; m=np.exp(np.log(f[on]).mean()) if on.any() else 1.; g=np.where(on,m*(np.where(on,f,m)/m)**wide*2**(st/12),0.); return pyworld.synthesize(g,pyworld.cheaptrick(v,f,t,sr),pyworld.d4c(v,f,t,sr),sr)
def toned(v,sr,P): f=np.fft.rfftfreq(len(v),1/sr); hz,db=zip(*P); return np.fft.irfft(np.fft.rfft(v)*10**(np.interp(f,hz,db)/20),len(v))
for n,(who,text,*o) in LINES.items():
    o=o[0] if o else {}; c={**CAST[who],**o}; sig=json.dumps([text,c],sort_keys=True)
    if len(sys.argv)>2 and n not in sys.argv[2:] or len(sys.argv)<3 and D.get(n)==sig and os.path.exists(O+n+'.mp3'): continue
    names=c['voice'].split('+'); st=sum(k.get_voice_style(x) for x in names)/len(names); r=2**(c.get('pitch',0)/12); P=[];tm=[];at=.05; lang='en-gb' if c['voice'][0]=='b' else 'en-us'
    for i,s in enumerate(text.split('|')):      # | separates pieces with a pause between them
        s=s.strip(); v,sr=k.create(s,voice=st,speed=min(max(c.get('speed',1.)/r,.5),2.),lang=lang); v=np.asarray(v,float).squeeze(); v=np.interp(np.arange(int(len(v)/r))*r,np.arange(len(v)),v)
        if c.get('lift') or c.get('wide'): v=lifted(v,sr,c.get('lift',0),c.get('wide',1.))
        on=np.where(abs(v)>.012)[0]; v=v[on[0]:on[-1]+1].copy(); v[:100]*=np.linspace(0,1,100); v[-400:]*=np.linspace(1,0,400); v/=np.sqrt((v[abs(v)>.03]**2).mean()); g=c.get('pause',.35); g=g[i-1] if isinstance(g,list) and i else g if not isinstance(g,list) else 0
        P+=[np.zeros(int((g if i else at)*sr)),v]; at+=g if i else 0; d=len(v)/sr; tm.append([round(at,2),round(at+d,2),re.sub('[^a-z ]','',s.lower().replace('-',' ')).strip()]); at+=d
    v=np.concatenate(P+[np.zeros(int(.1*sr))]); v=toned(v,sr,c['tone']) if c.get('tone') else v; v=v/abs(v).max()*.8
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-q:a','2',O+n+'.mp3'],input=v.astype('<f4').tobytes(),check=True); W[n]=tm; D[n]=sig; print(n,f'{len(v)/sr:.2f}s',text)
json.dump(W,open(WJ,'w')); json.dump(D,open(DJ,'w'))
