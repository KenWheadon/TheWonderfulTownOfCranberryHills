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
PH={'wˈuːhˈuː!':'woo hoo'}      # written in sounds
def hiss(style,word,span,secs,shape):
    """a breathed sound (shh, sss) of any length, coloured like the speaker's own: the model spells "shh" out as letters, so its sh is taken from a word and held"""
    v,sr=k.create(word,voice=style,speed=.8,lang='en-us'); v=np.asarray(v,float).squeeze(); h=480; W=np.hanning(h); f=np.fft.rfftfreq(h,1/sr); H=[abs(np.fft.rfft(v[i:i+h]*W))**2 for i in range(0,len(v)-h,h//2)]; H=[x for x in H if x.sum()>.02 and x[f>2000].sum()>.97*x.sum()]; e=np.sqrt(np.mean(H,0)); n=int(secs*sr); r=np.random.default_rng(5).normal(size=n); q=np.fft.rfft(r); q*=np.interp(np.fft.rfftfreq(n,1/sr),f,e); y=np.fft.irfft(q,n); x=np.linspace(0,1,n); return y/abs(y).max()*np.interp(x,*zip(*shape)),sr
def special(s,style):
    if s=='<shh>': return hiss(style,'She saw a shoe.',0,1.15,[(0,0),(.10,.75),(.25,1),(.60,.9),(1,0)])
    if s=='<psst>':
        a,sr=hiss(style,'See the sea.',0,.34,[(0,.5),(.15,1),(.85,.9),(1,.4)]); z=lambda d:np.zeros(int(d*sr)); r=np.random.default_rng(2); p=r.normal(size=int(.014*sr))*np.exp(-np.linspace(0,5,int(.014*sr)))*.35; t_=hiss(style,'See the sea.',0,.045,[(0,1),(1,0)])[0]*1.1; return np.concatenate([p,a,z(.035),t_]),sr
def last(v,sr):
    """only the last word: a single short word comes out better when it is said at the end of a sentence"""
    h=sr//100; e=np.array([np.sqrt((v[i:i+h]**2).mean()) for i in range(0,len(v)-h,h)]); on=np.where(e>.012)[0]; i=on[-1]; gap=0
    while i>0 and gap<4: gap=gap+1 if e[i]<.012 else 0; i-=1
    return v[(i+gap)*h:]
for n,(who,text,*o) in LINES.items():
    o=o[0] if o else {}; c={**CAST[who],**o}; sig=json.dumps([text,c],sort_keys=True)
    if len(sys.argv)>2 and n not in sys.argv[2:] or len(sys.argv)<3 and D.get(n)==sig and os.path.exists(O+n+'.mp3'): continue
    names=c['voice'].split('+'); st=sum(k.get_voice_style(x) for x in names)/len(names); r=2**(c.get('pitch',0)/12); P=[];tm=[];at=.05; lang='en-gb' if c['voice'][0]=='b' else 'en-us'
    for i,s in enumerate(text.split('|')):      # | separates pieces with a pause between them
        s=s.strip()
        if s[0]=='<': v,sr=special(s,st)
        else:
            v,sr=k.create((c.get('carrier','')+' '+s).strip(),voice=st,speed=min(max(c.get('speed',1.)/r,.5),2.),lang=lang,is_phonemes=s in PH); v=np.asarray(v,float).squeeze(); v=last(v,sr) if c.get('carrier') else v; v=np.interp(np.arange(int(len(v)/r))*r,np.arange(len(v)),v)
        if s[0]!='<' and (c.get('lift') or c.get('wide')): v=lifted(v,sr,c.get('lift',0),c.get('wide',1.))
        on=np.where(abs(v)>.012)[0]; v=v[on[0]:on[-1]+1].copy(); v[:100]*=np.linspace(0,1,100); v[-400:]*=np.linspace(1,0,400); v/=np.sqrt((v[abs(v)>.03]**2).mean()); g=c.get('pause',.35); g=g[i-1] if isinstance(g,list) and i else g if not isinstance(g,list) else 0
        P+=[np.zeros(int((g if i else at)*sr)),v]; at+=g if i else 0; d=len(v)/sr; tm.append([round(at,2),round(at+d,2),re.sub('[^a-z ]','',PH.get(s,s).lower().replace('-',' ')).strip()]); at+=d
    v=np.concatenate(P+[np.zeros(int(.1*sr))]); v=toned(v,sr,c['tone']) if c.get('tone') else v; v=v/abs(v).max()*.8
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-q:a','2',O+n+'.mp3'],input=v.astype('<f4').tobytes(),check=True); W[n]=tm; D[n]=sig; print(n,f'{len(v)/sr:.2f}s',text)
json.dump(W,open(WJ,'w')); json.dump(D,open(DJ,'w'))
