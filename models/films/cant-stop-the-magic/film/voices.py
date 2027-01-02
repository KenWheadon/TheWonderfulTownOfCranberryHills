"""voices.py KOKORO_FOLDER : all the lines of Can't Stop the Magic. Taco Shoes Guy (t) is cut out of one ElevenLabs recording in his own voice (vo/taco-shoes-guy-elevenlabs.mp3); Man (m), Bro (b), Dude (d) and Fat Rat (f) are Kokoro. Times go to words.json."""
import sys,os,json,re,subprocess,warnings,numpy as np; warnings.filterwarnings('ignore')
SR=24000; H=os.path.dirname(os.path.abspath(__file__)); VO=H+'/../vo/'
MAN='am_michael+am_echo'; BRO='af_nicole*.3+af_nova*.7'; DUDE='am_onyx*.6+am_puck*.4'; RAT='bm_fable'
LINES=dict(
 m_park=(['Whoa, man.',.20,"You can't use a skate park like that."],MAN,.96,-1.5), m_stand=(["That one's just standing."],MAN,.90,-1.5),
 b_food=(['Bro.',.28,"You're getting food everywhere."],BRO,.92,-.5), d_rats=(["Dude, you can't do that.",.22,"It's gonna attract the rats."],DUDE,1.0,-.5),
 f_here=(['I was already here.'],RAT,.86,1.5), f_love=(['How lovely.'],RAT,.84,1.5), f_use=(['Excuse me.',.26,'You cannot use a rat like that.'],RAT,.94,1.5))
CUT=dict(   # from, to, [word, word start, word end]...: seconds in the recording
 t_sick=(.10,4.28,[(.16,.80,'yeah'),(.96,1.60,'whoa'),(1.76,3.36,'these jumps are sick'),(3.52,4.16,'woo')]), t_triple=(5.28,8.74,[(5.36,6.20,'woohoo'),(6.32,6.96,'triple'),(7.12,7.92,'half pipe'),(8.08,8.60,'flip')]),
 t_cow=(9.62,10.62,[(9.68,10.52,'cow')]), t_sow=(11.54,12.54,[(11.60,12.44,'sow')]), t_simple=(13.60,14.66,[(13.68,14.08,'simple'),(14.28,14.52,'do')]),
 t_magic=(15.70,18.95,[(15.76,16.48,'yeah'),(16.64,17.44,'cant stop the'),(17.60,18.68,'magic')]), t_tuesday=(19.22,21.22,[(19.28,20.12,'reverse'),(20.24,21.08,'tuesday')]),
 t_oh=(22.16,23.14,[(22.24,22.32,'the'),(22.40,23.0,'magic')]), t_again=(24.22,26.74,[(24.32,24.96,'cant'),(25.04,25.65,'stop'),(25.71,26.60,'the magic')]), t_far=(27.60,29.57,[(28.0,29.4,'woohoo yeah')]))
def mp3(p,y,sr,k=.85): y=y/(abs(y).max()+1e-9)*k; subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-b:a','160k',p],input=y.astype(np.float32).tobytes(),check=True)
def style(K,v):
    L=[(q.split('*')+['1'])[:2] for q in v.split('+')]; w=sum(float(x) for _,x in L); return sum(K.get_voice_style(n)*(float(x)/w) for n,x in L)
def say(K,parts,voice,speed,pitch):
    o=[];T=[];t=0
    for p in parts:
        if not isinstance(p,str): o.append(np.zeros(int(p*SR))); t+=p; continue
        v,_=K.create(p,voice=style(K,voice),speed=speed/2**(pitch/12),lang='en-gb' if voice[0]=='b' else 'en-us'); v=np.asarray(v,float).squeeze(); on=np.where(np.convolve(abs(v),np.ones(240)/240,'same')>.012*abs(v).max())[0]; v=v[max(0,on[0]-240):on[-1]+480]
        v=np.interp(np.arange(0,len(v)-1,2**(pitch/12)),np.arange(len(v)),v); j=int(.01*SR); v[:j]*=np.linspace(0,1,j); v[-j:]*=np.linspace(1,0,j); v=v/abs(v).max(); o.append(v); d=len(v)/SR; T.append([round(t+.02,3),round(t+d-.04,3),re.sub("[^a-z ]",'',p.lower())]); t+=d
    return np.concatenate(o),T
if __name__=='__main__':
    W={}; R=44100; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',VO+'taco-shoes-guy-elevenlabs.mp3','-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
    for n,(a,b,w) in CUT.items():
        y=x[int(a*R):int(b*R)].copy(); e=np.sqrt(np.convolve(y**2,np.ones(900)/900,'same')); on=np.where(e>.03*e.max())[0]; i,j=max(0,on[0]-int(.02*R)),min(len(y),on[-1]+int(.06*R)); y=y[i:j]; k=int(.01*R); y[:k]*=np.linspace(0,1,k); y[-3*k:]*=np.linspace(1,0,3*k); mp3(f'{VO}{n}.mp3',y,R); W[n]=[[round(max(0,p-a-i/R),3),round(min(q-a-i/R,len(y)/R),3),s] for p,q,s in w]; print(n,round(len(y)/R,2),W[n])
    # he says "so" for a lady pig: an S made of noise, and then the rest of his own "cow"
    import pyworld; L=lambda n:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',VO+n+'.mp3','-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float); so,cow=L('t_sow'),L('t_cow')
    def voiced(v): f,t=pyworld.harvest(v,R,f0_floor=70,f0_ceil=600); i=np.where((f[:-4]>0)&(f[2:-2]>0)&(f[4:]>0))[0]; return t[i[0]]
    a,b=voiced(so),voiced(cow); print('voice starts',a,b); j=int(.012*R); r=np.random.default_rng(2); n=int(.19*R); F=np.fft.rfft(r.normal(size=n)); q=np.fft.rfftfreq(n,1/R); s_=np.fft.irfft(F*np.exp(-((q-6800)/2600)**2),n); s_*=np.sin(np.pi*np.clip(np.arange(n)/n*1.08,0,1))**.5; s_*=.60*abs(cow).max()/abs(s_).max(); c=cow[int((b-.006)*R):].copy(); s_[-j:]*=np.linspace(1,0,j); c[:j]*=np.linspace(0,1,j); y=np.zeros(len(s_)+len(c)-j); y[:len(s_)]+=s_; y[len(s_)-j:]+=c; mp3(VO+'t_sow.mp3',y,R); W['t_sow']=[[.04,round(len(y)/R-.03,3),'sow']]
    from kokoro_onnx import Kokoro; K=Kokoro(sys.argv[1]+'/kokoro-v1.0.onnx',sys.argv[1]+'/voices-v1.0.bin')
    for n,(parts,v,sp,pi) in LINES.items(): y,T=say(K,parts,v,sp,pi); mp3(f'{VO}{n}.mp3',y,SR); W[n]=T; print(n,round(len(y)/SR,2),T)
    json.dump(W,open(H+'/words.json','w'),indent=0)
