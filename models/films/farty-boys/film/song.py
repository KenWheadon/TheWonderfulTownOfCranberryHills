"""song.py KOKORO_FOLDER : the Farty Boys song, sung by Kokoro voices. Each syllable is spoken once, then put on its note and its beat with WORLD.
Writes vo/{n,k,j}_song.mp3 (one track per singer, as long as the song, for the lips), out/{gang,...}.npy for the mix, and the syllable times into words.json.
The words are Ken's. The melody, the chords and the beat are drafts."""
import sys,os,json,re,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); SR=24000; BPM=120; BT=60/BPM; BARS=8; VERSE=32*BT
# ---- the song, in beats from the start of a verse: beat, length, syllable, sounds, note, chord-third above for the harmony
U=[(-1,.5,"i'm",'aɪm',55),(-.5,.5,'a','ʌ',55),(0,.75,'far','fˈɑːɹ',60),(.75,.75,'tee','dˈiː',60),(1.5,1.4,'boy','bˈɔɪ',64),
(3,.5,'you','jˈuː',57),(3.5,.5,'a','ʌ',57),(4,.75,'far','fˈɑːɹ',60),(4.75,.75,'tee','dˈiː',60),(5.5,1.4,'boy','bˈɔɪ',64),
(7.25,.75,"we're",'wˈɪɹ',60),(8,1.,'all','ˈɔːl',65),(9,.75,'far','fˈɑːɹ',65),(9.75,.75,'tee','dˈiː',64),(10.5,1.3,'boys','bˈɔɪz',60),
(12,2.2,'yeah','jˈɛə',67),
(14.5,.5,'we','wˈiː',60),(15,.5,'like','lˈaɪk',64),(15.5,.5,'to','tˈuː',64),(16,.75,'far','fˈɑːɹ',64),(16.75,1.4,'tee','dˈiː',60),
(19,.5,"we're",'wˈɪɹ',57),(19.5,.5,'the','ðˈʌ',57),(20,1.6,'boys','bˈɔɪz',65),(22,.95,'woo','wˈuː',72),
(23,.5,"we're",'wˈɪɹ',59),(23.5,.5,'the','ðˈʌ',59),(24,2.2,'boys','bˈɔɪz',67),
(27,.5,'far','fˈɑːɹ',67),(27.5,.5,'tee','dˈiː',67),(28,.5,'far','fˈɑːɹ',65),(28.5,.5,'tee','dˈiː',65),(29,.5,'far','fˈɑːɹ',62),(29.5,.5,'tee','dˈiː',62),(30,1.,'boys','bˈɔɪz',60)]
SCALE=[0,2,4,5,7,9,11]
def third(m):
    """the note two steps up in C major"""
    o,p=divmod(m,12); i=SCALE.index(p)+2; return 12*(o+i//7)+SCALE[i%7]
VOICE=dict(n=('am_puck+am_fenrir',1.),k=('am_eric',1.),j=('af_sky+bf_lily',1.),g=('am_michael',1.),h=('bm_george',1.),i=('af_bella',1.),m=('am_santa',1.))
START_V=[1.0,1.0+VERSE,1.0+VERSE*2+8.0]          # song seconds: a beat of pickup is inside the first second (two beats); the break is 8 s
LEN=START_V[2]+VERSE+2.
if __name__=='__main__':
    import pyworld; from kokoro_onnx import Kokoro
    K=Kokoro(sys.argv[1]+'/kokoro-v1.0.onnx',sys.argv[1]+'/voices-v1.0.bin'); C={}
    def spoken(who,ph):
        if (who,ph) not in C:
            ns=VOICE[who][0].split('+'); st=sum(K.get_voice_style(x) for x in ns)/len(ns); v,_=K.create(ph,voice=st,speed=.8,is_phonemes=True); v=np.asarray(v,float).squeeze(); on=np.where(abs(v)>.012*abs(v).max()/.5)[0]; v=v[max(0,on[0]-120):on[-1]+240]; v=v/abs(v).max()*.8
            f,t=pyworld.harvest(v,SR,f0_floor=60,f0_ceil=600); C[who,ph]=(pyworld.cheaptrick(v,f,t,SR),pyworld.d4c(v,f,t,SR),f,np.array([np.sqrt((v[max(0,int(x*SR)-240):int(x*SR)+240]**2).mean()) for x in t]))
        return C[who,ph]
    def ahead(who,ph): sp,ap,f,e=spoken(who,ph); return np.where((f>0)&(e>(.38 if ph[0]=='f' else .10)*e.max()))[0][0]*.005
    def sing(who,ph,note,dur,prev=None,seed=0):
        """one syllable on one note: the consonants keep their speed, the vowel is held. Returns the sound and how long before the beat it starts"""
        sp,ap,f,e=spoken(who,ph); vo=np.where((f>0)&(e>(.38 if ph[0]=='f' else .10)*e.max()))[0]; a=vo[0]; b=vo[-1]; n=len(f); hi=np.where(e>.55*e.max())[0]; a2=min(a+6,hi[0]+3); z=min(n-1,max(hi[-1]-2,a2+4)); on=np.arange(0,a2); lead=a*.005
        tail=np.arange(z,min(n,z+(24 if ph[-1]=='z' else 16 if ph[-1] in 'kmlɹ' else 8))); L=max(6,int(dur/.005)-(a2-a)-len(tail)); u=np.linspace(0,1,L); mid=a2+(z-a2)*(u**1.35 if 'ɪ' in ph[-3:] else u); q=np.concatenate([on,mid,tail]); i=np.clip(q.astype(int),0,n-2); w=(q-i)[:,None]; S=np.exp(np.log(sp[i])*(1-w)+np.log(sp[i+1])*w); A=ap[i]*(1-w)+ap[i+1]*w
        k=len(q); s=(np.arange(k)-a)*.005; r=np.random.default_rng(seed); no=np.full(k,float(note)); g=np.clip(s/.07,0,1); no=no+((prev-note)*(1-g*g*(3-2*g))*.8 if prev is not None and abs(prev-note)<9 else -1.2*np.exp(-np.maximum(0,s)/.045)); no+=.38*np.clip((s-.28)/.25,0,1)*np.sin(2*np.pi*5.6*s)*(dur>.45); 
        if ph=='wˈuː': no=note-9+11*np.clip(s/dur*1.6,0,1)**.7-4*np.clip((s/dur-.7)/.3,0,1)
        no+=np.convolve(r.normal(0,.10,k),np.ones(12)/12,'same'); voiced=np.r_[(f[on]>0)&((on>=a)|(ph[0]!='f')),np.ones(L,bool),(f[tail]>0) if ph[-1]!='z' else np.ones(len(tail),bool)]; F=np.where(voiced,440*2**((no-69)/12),0.)
        ee=np.interp(q,np.arange(n),e); y=pyworld.synthesize(F.astype(np.float64),np.ascontiguousarray(S),np.ascontiguousarray(np.clip(A,0,1)),SR,5.); y=y[:int(k*.005*SR)]
        m=np.sqrt((y[int(a*.005*SR):]**2).mean())+1e-9; y=y/m*.12; lead_=int(a*.005*SR)
        if ph[0]=='f': y[:lead_]*=.115*2.4/max(.02,abs(y[:lead_]).max()*2.2)     # an F has to be heard over a drum
        j=int(.03*SR); y[-j:]*=np.linspace(1,0,j); y[:60]*=np.linspace(0,1,60); return y,lead
    N=int(LEN*SR)
    def track(who,verses,tr=lambda m:m,only=None,cents=0.,late=0.,seed=0):
        o=np.zeros(N); T=[]
        for v in verses:
            prev=None; end=-9
            for q,(b,d,w,ph,m) in enumerate(U):
                if only and not only(v,q,w): prev=None; continue
                nt=tr(m)+cents/100; nx=U[q+1] if q+1<len(U) else None; cut=max(0,b*BT+d*BT-(nx[0]*BT-ahead(who,nx[3]))) if nx else 0; y,lead=sing(who,ph,nt,max(.12,d*BT*.98-cut),prev if b-end<.3 else None,seed+q); t=START_V[v]+b*BT; i=int((t-lead+late)*SR); y=y*(1.12 if w in('far','boy','boys','all','yeah','woo') else .85); o[i:i+len(y)]+=y[:N-i]; T.append([round(t-lead,3),round(t+d*BT,3),w]); prev=nt; end=b+d
        return o,T
    W=json.load(open(H+'/words.json')) if os.path.exists(H+'/words.json') else {}
    os.makedirs(H+'/../out',exist_ok=True); O=H+'/../vo/'
    woo=lambda v,q,w:w=='woo'; late_=lambda v,q,w:True
    J={}
    solo=lambda v,q,w:v>0 or w!='woo'; J['n'],W['n_song']=track('n',[0,1,2],only=solo); J['n2'],_=track('n',[0,1,2],only=solo,cents=9,late=.014,seed=50); J['n3'],_=track('n',[0,1,2],only=solo,cents=-10,late=.022,seed=90)
    # he only says WOO in the first verse. It gets out by itself
    J['k'],W['k_song']=track('k',[0,1,2],tr=lambda m:m if m==72 else m-12,only=lambda v,q,w:v>0 or w=='woo'); J['j'],W['j_song']=track('j',[1,2],tr=lambda m:m if m==72 else third(m))
    for x,wh,tr in(('g','g',lambda m:m),('h','h',lambda m:m-12),('i','i',lambda m:m+12 if m<65 else m),('m','m',lambda m:m)): J[x],_=track(x,[2],tr=tr,late=.01,seed=ord(x))
    for x in 'nkj':
        v=J[x]/abs(J[x]).max()*.85; subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-q:a','3',O+x+'_song.mp3'],input=v.astype('<f4').tobytes(),check=True)
    np.savez_compressed(H+'/../out/song.npz',**{k:v.astype(np.float32) for k,v in J.items()}); json.dump(W,open(H+'/words.json','w')); print('sung',LEN,{k:round(float(abs(v).max()),2) for k,v in J.items()})
