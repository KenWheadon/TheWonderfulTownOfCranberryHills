"""voices.py KOKORO_FOLDER : the spoken lines made with Kokoro: Mr. Noon, Doreen, and stand-ins for Shrimp Detective until his ElevenLabs recording is here (cutvo.py replaces them)."""
import sys,os,json,re,subprocess,warnings,numpy as np; warnings.filterwarnings('ignore'); import pyworld
H=os.path.dirname(os.path.abspath(__file__)); SR=24000
TONE=[[60,-9.5],[100,-3.1],[150,-1.8],[200,-0.4],[300,0.4],[450,-3.0],[700,0.0],[1000,3.8],[1500,6.8],[2200,8.1],[3200,-1.6],[4500,6.9],[6000,0.6],[8000,9.0],[10000,0.0],[11900,0.0]]
# line: words, seconds from and to in the ElevenLabs recording
CUTS=dict(s_intro=('This... is the Shrimp Dance.',.16,2.36),s_hands=('Hands up!',3.13,3.89),s_down=('Get down!',4.28,5.01),s_legs=('Little legs!',5.33,6.09),s_back=('Step back!',6.50,7.21),s_part=("That's your part.",7.53,8.45),s_hands2=('Hands up!',8.81,9.53),s_down2=('Get down!',9.77,10.61),s_legs2=('Little legs!',10.81,11.69),s_back2=('Step back!',12.10,12.81),s_words=('They know the words.',13.13,14.57),s_ohno=('Oh no.',14.97,16.05),s_move=('Move along!',16.41,17.13),s_song=("That's not in the song!",17.41,18.73),s_sorry=('Sorry!',18.97,19.61),s_loiter=('Loitering!',19.90,20.61),s_foot=('Lovely footwork.',20.97,22.25),s_metoo=('Me too.',22.70,23.37))
K_=dict(n1=("I'm waiting for the bus.",'am_fenrir+am_onyx',.84,-1),n2=("I'm waiting for the bus.",'am_fenrir+am_onyx',.78,-1),d_thanks=('Thank you, hon.','af_sarah+af_kore',.86,-1))
def clean(s): return re.sub('[^a-z ]','',s.lower()).strip()
def save(n,v): v=v/np.abs(v).max()*.85; j=int(.01*SR); v[:j]*=np.linspace(0,1,j); v[-j:]*=np.linspace(1,0,j); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-q:a','3',f'{H}/../vo/{n}.mp3'],input=v.astype('<f4').tobytes(),check=True); return len(v)/SR
if __name__=='__main__':
    from kokoro_onnx import Kokoro; K=Kokoro(sys.argv[1]+'/kokoro-v1.0.onnx',sys.argv[1]+'/voices-v1.0.bin'); W=json.load(open(H+'/words.json')); only=sys.argv[2:]
    def say(tx,voice,speed,pitch,dur=None):
        st=sum(K.get_voice_style(x) for x in voice.split('+'))/len(voice.split('+')); v,_=K.create(tx,voice=st,speed=speed); v=np.asarray(v,float).squeeze(); on=np.where(abs(v)>.02*abs(v).max())[0]; v=v[max(0,on[0]-240):on[-1]+480]; r=2**(pitch/12); v=np.interp(np.arange(0,len(v)-1,r),np.arange(len(v)),v)
        if dur:
            f,t=pyworld.harvest(v,SR); sp=pyworld.cheaptrick(v,f,t,SR); ap=pyworld.d4c(v,f,t,SR); L=int(dur/.005); i=np.clip(np.linspace(0,len(f)-1,L).astype(int),0,len(f)-1); v=pyworld.synthesize(f[i],np.ascontiguousarray(sp[i]),np.ascontiguousarray(ap[i]),SR,5.); X=np.fft.rfft(v); q=np.fft.rfftfreq(len(v),1/SR); v=np.fft.irfft(X*10**(np.interp(q,*zip(*TONE))/20),len(v))
        return v
    for n,(tx,a,b) in CUTS.items():
        if not only or n in only: d=save(n,say(tx,'am_michael',.9,-1,b-a)); W[n]=[[0.03,round(d-.05,2),clean(tx)]]
    for n,(tx,vv,sp,pi_) in K_.items():
        if not only or n in only: d=save(n,say(tx,vv,sp,pi_)); W[n]=[[.03,round(d-.05,2),clean(tx)]]; print(n,round(d,2))
    json.dump(W,open(H+'/words.json','w'))
