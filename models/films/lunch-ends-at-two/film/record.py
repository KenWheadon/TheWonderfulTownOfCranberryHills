"""record.py : the lines again, clearer. Same voices and the same timing as the drawn lips, so the lips still fit. Writes vo2/NAME_CONFIG.wav (24 kHz)"""
import sys,os,json,re,numpy as np,soundfile as sf; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from kokoro_onnx import Kokoro
from hear import SAY
A=os.environ.get('KOKORO',H+'/../../avatar-assets/'); K=Kokoro(A+'kokoro-v1.0.onnx',A+'voices-v1.0.bin'); W=json.load(open(H+'/words.json')); SR=24000
TRUCKER=dict(voice='am_liam+am_santa',pitch=1.)      # from models/voices-kokoro.json
VOICE=dict(n='am_fenrir+am_onyx',d='af_sarah+af_kore',p=None)
def loud(v): return np.sqrt(np.mean(v[abs(v)>.03]**2))
def edges(v,th): on=np.where(abs(v)>th*abs(v).max())[0]; return on[0],on[-1]+1
def say(text,style,speed,pitch):
    r=2**(pitch/12); v,_=K.create(text,voice=style,speed=float(np.clip(speed/r,.5,2)),lang='en-us',trim=False); v=np.asarray(v).squeeze(); return np.interp(np.arange(int(len(v)/r))*r,np.arange(len(v)),v)
def hiss(q):
    """a clean S at the start: take the hum out of it and turn the hiss up, up to where the vowel begins"""
    import scipy.signal as ss
    lo=ss.sosfiltfilt(ss.butter(4,900,'low',fs=SR,output='sos'),q); hi=ss.sosfiltfilt(ss.butter(4,2600,'high',fs=SR,output='sos'),q); w=int(.012*SR); e=np.sqrt(np.convolve(lo**2,np.ones(w)/w,'same')); v=int(np.argmax(e>.45*e.max())); x=int(.012*SR); m=np.ones(len(q)); m[:max(0,v-x)]=0; a=max(0,v-x); m[a:v]=np.linspace(0,1,v-a) if v>a else 1
    r=np.sqrt(np.mean(hi[max(0,v-int(.07*SR)):v]**2))+1e-9; g=min(5.,.22*np.sqrt(np.mean(q[v:v+int(.1*SR)]**2))/r); return q*m+hi*max(1,g)*(1-m)
def line(n,voice,pitch,text=None):
    st=sum(K.get_voice_style(x) for x in voice.split('+'))/len(voice.split('+')); T=W[n]; S=re.findall(r'[^.!?]+[.!?]',text or SAY[n]); S=[s.strip() for s in S]
    assert len(S)==len(T),(n,S,T); end=T[-1][1]+.45; out=np.zeros(int(end*SR))
    for s,(a,b,_) in zip(S,T):
        want=b-a; sp=.9
        for _ in range(5): v=say(s,st,sp,pitch); i,j=edges(v,.012); got=(j-i)/SR; sp=float(np.clip(sp*(got/want),.55,1.6)); 
        v=say(s,st,sp,pitch); i,j=edges(v,.012); lead=min(i,int(.15*SR)); tail=min(len(v)-j,int(.12*SR)); q=v[i-lead:j+tail].copy(); q/=loud(q); q=hiss(q) if s[0]=='S' else q; k=int(.004*SR); q[:k]*=np.linspace(0,1,k); q[-k:]*=np.linspace(1,0,k)
        o=int(a*SR)-lead; q=q[max(0,-o):]; o=max(0,o); out[o:o+len(q)]+=q[:len(out)-o]
        print(n,s,'wanted %.2f got %.2f speed %.2f'%(want,(j-i)/SR,sp),flush=True)
    return out*.12
if __name__=='__main__':
    os.makedirs(H+'/../vo2',exist_ok=True); C=TRUCKER
    for n in (sys.argv[1:] or [k for k in SAY if k[0]!='c']):
        for cfg,p in(('m1',-1.),('z0',0.)): sf.write(f'{H}/../vo2/{n}_{cfg}.wav',line(n,VOICE[n[0]] or C['voice'],p if n[0]!='p' else C.get('pitch',0)+(1 if cfg=='z0' else 0)),SR)
