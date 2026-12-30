"""song.py KOKORO_FOLDER : everybody who sings along in The Shrimp Dance, made with Kokoro voices.
The chorus: each syllable is spoken once, then put on its note and its beat with WORLD (the method of Farty Boys). The answers ("Hands up!") are really spoken, only higher, louder and in time.
Writes out/song.npz (one track for each singer, from beat 0) and vo/{letter}_song.mp3 with their syllable times in words.json, for the lips."""
import sys,os,json,subprocess,numpy as np
from beats import *
H=os.path.dirname(os.path.abspath(__file__)); SR=24000; N=int(at(152)*SR)
VOICE=dict(c='am_adam+am_puck',d='af_sarah+af_kore',p='am_eric+am_liam',m='am_onyx+am_santa',w='af_nicole+am_puck')
REG=dict(c=-12,d=0,p=-12,m=-12,w=0); CENT=dict(c=4,d=-5,p=-7,m=6,w=8); LATE=dict(c=.0,d=.008,p=.014,m=.02,w=.012); GAIN=dict(c=1.,d=1.,p=.8,m=.75,w=.55)
SAY=dict(hands=('Hands up!','hands up',1.55),down=('Get down!','get down',1.6),legs=('Little legs!','little legs',1.6),back=('Step back!','step back',1.55),move=('Move along!','move along',1.6),song=('Not in the song!','not in the song',2.4),sorry=('Sorry!','sorry',1.4),loiter=('Loitering!','loitering',1.6))
if __name__=='__main__':
    import warnings; warnings.filterwarnings('ignore'); import pyworld; from kokoro_onnx import Kokoro
    K=Kokoro(sys.argv[1]+'/kokoro-v1.0.onnx',sys.argv[1]+'/voices-v1.0.bin'); C={}
    st=lambda who:(lambda ns:sum(K.get_voice_style(x) for x in ns)/len(ns))(VOICE[who].split('+'))
    def trim(v): on=np.where(abs(v)>.02*abs(v).max())[0]; return v[max(0,on[0]-120):on[-1]+240]
    def spoken(who,ph):
        if (who,ph) not in C:
            v,_=K.create(ph,voice=st(who),speed=.8,is_phonemes=True); v=trim(np.asarray(v,float).squeeze()); v=v/abs(v).max()*.8
            f,t=pyworld.harvest(v,SR,f0_floor=60,f0_ceil=600); C[who,ph]=(pyworld.cheaptrick(v,f,t,SR),pyworld.d4c(v,f,t,SR),f,np.array([np.sqrt((v[max(0,int(x*SR)-240):int(x*SR)+240]**2).mean()) for x in t]))
        return C[who,ph]
    def ons(who,ph): sp,ap,f,e=spoken(who,ph); vo=np.where((f>0)&(e>.12*e.max()))[0]; return vo
    def sing(who,ph,note,dur,prev=None,seed=0):
        """one syllable on one note: the consonants keep their speed, the vowel is held"""
        sp,ap,f,e=spoken(who,ph); vo=ons(who,ph); a=vo[0]; n=len(f); hi=np.where(e>.55*e.max())[0]; a2=min(a+7,hi[0]+3); z=min(n-1,max(hi[-1]-2,a2+4)); on=np.arange(0,a2); tl=64 if ph[-2:] in('ns','nd') else 34 if ph[-1]=='s' else 22 if ph[-1] in 'pd' else 12 if ph[-1] in 'ɹð' else 8; tail=np.arange(z,min(n,z+tl)); L=max(6,int(dur/.005)-(a2-a)-min(len(tail),14)); u=np.linspace(0,1,L); q=np.concatenate([on,a2+(z-a2)*u,tail]); i=np.clip(q.astype(int),0,n-2); w=(q-i)[:,None]; S=np.exp(np.log(sp[i])*(1-w)+np.log(sp[i+1])*w); A=ap[i]*(1-w)+ap[i+1]*w
        if ph[0]=='ʃ': S[:a]*=6.       # the sh, or it is a trim dance
        k=len(q); s=(np.arange(k)-a)*.005; r=np.random.default_rng(seed); no=np.full(k,float(note)); g=np.clip(s/.07,0,1); no=no+((prev-note)*(1-g*g*(3-2*g))*.8 if prev is not None and abs(prev-note)<9 else -1.4*np.exp(-np.maximum(0,s)/.05)); no+=.35*np.clip((s-.28)/.25,0,1)*np.sin(2*np.pi*5.6*s)*(dur>.45); no+=np.convolve(r.normal(0,.16,k),np.ones(12)/12,'same')
        voiced=np.r_[(f[on]>0)&(on>=a),np.ones(L,bool),f[tail]>0]; F=np.where(voiced,440*2**((no-69)/12),0.); y=pyworld.synthesize(F.astype(np.float64),np.ascontiguousarray(S),np.ascontiguousarray(np.clip(A,0,1)),SR,5.); y=y[:int(k*.005*SR)]; m=np.sqrt((y[int(a*.005*SR):]**2).mean())+1e-9; y=y/m*.12; j=int(.02*SR); y[-j:]*=np.linspace(1,0,j); y[:60]*=np.linspace(0,1,60); return y,a*.005
    def shout(who,k,up=3.,seed=0):
        """the line as a person at a party shouts it: spoken, then lifted and stretched to its beats"""
        tx,_,beats=SAY[k]; v,_=K.create(tx,voice=st(who),speed=1.0); v=trim(np.asarray(v,float).squeeze()); f,t=pyworld.harvest(v,SR,f0_floor=60,f0_ceil=600); sp=pyworld.cheaptrick(v,f,t,SR); ap=pyworld.d4c(v,f,t,SR); n=len(f); L=int(at(beats)/.005); L=int(np.clip(L,n*.75,n*1.35)); q=np.linspace(0,n-1.01,L); i=q.astype(int); w=(q-i)[:,None]
        S=sp[i]*(1-w)+sp[i+1]*w; A=ap[i]*(1-w)+ap[i+1]*w; F=np.where((f[i]>0)&(f[i+1]>0),f[i]*(1-w[:,0])+f[i+1]*w[:,0],0); m=np.median(F[F>0]); F=np.where(F>0,m*(np.maximum(F,1)/m)**1.35*2**(up/12),0); fr=np.linspace(0,1,S.shape[1])*SR/2; S=S*10**(np.interp(fr,(0,700,1800,4500,12000),(0,0,5,7,3))/10); y=pyworld.synthesize(F,np.ascontiguousarray(S),np.ascontiguousarray(np.clip(A,0,1)),SR,5.); y=np.tanh(y/np.sqrt((y[abs(y)>.05*abs(y).max()]**2).mean())*.20*1.6)/1.6; return y,np.where(f>0)[0][0]*.005*L/n
    J={}; W=json.load(open(H+'/words.json')) if os.path.exists(H+'/words.json') else {}
    for who in sys.argv[2:] or ALL:
        o=np.zeros(N); T=[]
        for b0,cut in CHORUS:
            prev=None; end=-9
            for q,(b,d,sy,ph,m) in enumerate(CHO):
                if b>=cut: continue
                nt=m+REG[who]+CENT[who]/100; nx=CHO[q+1] if q+1<len(CHO) else None; gap=max(0,at(b+d)-(at(nx[0])-ons(who,nx[3])[0]*.005)) if nx else 0
                y,lead=sing(who,ph,nt,max(.11,at(d)*.96-gap),prev if b-end<.3 else None,q+ord(who)); t=at(b0+b)+LATE[who]; i=int((t-lead)*SR); y=y*(1.1 if d>.7 else .9); o[i:i+len(y)]+=y; T.append([round(t-lead,3),round(t+at(d),3),sy]); prev=nt; end=b+d
        for q,(b,k,ws) in enumerate(SHOUT):
            if who in ws: y,lead=shout(who,k,3.+(q%3)*.7,q); t=at(b)+LATE[who]*1.6-.02; i=int((t-lead)*SR); o[i:i+len(y)]+=y*1.15; T.append([round(t-lead,3),round(t-lead+len(y)/SR,3),SAY[k][1]])
        J[who]=o*GAIN[who]; W[who+'_song']=sorted(T); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-q:a','4',f'{H}/../vo/{who}_song.mp3'],input=(o/abs(o).max()*.8).astype('<f4').tobytes(),check=True)
    if sys.argv[2:]:       # one singer at a time, several at once: then merge.py
        [json.dump([W[w+'_song'],J[w].round(5).tolist()],open(f'{H}/../out/part_{w}.json','w')) for w in J]; sys.exit()
    W.pop('l_song',0); W['q_song']=W['c_song']; np.savez_compressed(H+'/../out/song.npz',**{k:v.astype(np.float32) for k,v in J.items()}); json.dump(W,open(H+'/words.json','w')); print('sung',{k:round(float(abs(v).max()),2) for k,v in J.items()})
