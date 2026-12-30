"""singer.py : makes Kokoro voices sing. S=Singers(KOKORO_FOLDER, {letter: voice}); S.sing(who, phonemes, midi note, seconds) puts one spoken syllable on one note with WORLD, S.shout(...) lifts a spoken line, track(...) lays a whole part.
The method of Farty Boys and The Shrimp Dance."""
import os,json,subprocess,numpy as np
SR=24000
class Singers:
    def __init__(s,folder,voices):
        import warnings; warnings.filterwarnings('ignore'); from kokoro_onnx import Kokoro
        s.K=Kokoro(folder+'/kokoro-v1.0.onnx',folder+'/voices-v1.0.bin'); s.V=voices; s.C={}
    def style(s,who): ns=s.V[who].split('+'); return sum(s.K.get_voice_style(x) for x in ns)/len(ns)
    def trim(s,v): on=np.where(abs(v)>.02*abs(v).max())[0]; return v[max(0,on[0]-120):on[-1]+240]
    def spoken(s,who,ph):
        import pyworld
        if (who,ph) not in s.C:
            v,_=s.K.create(ph,voice=s.style(who),speed=.8,is_phonemes=True); v=s.trim(np.asarray(v,float).squeeze()); v=v/abs(v).max()*.8; f,t=pyworld.harvest(v,SR,f0_floor=60,f0_ceil=600); s.C[who,ph]=(pyworld.cheaptrick(v,f,t,SR),pyworld.d4c(v,f,t,SR),f,np.array([np.sqrt((v[max(0,int(x*SR)-240):int(x*SR)+240]**2).mean()) for x in t]))
        return s.C[who,ph]
    def ons(s,who,ph): _,_,f,e=s.spoken(who,ph); return np.where((f>0)&(e>.12*e.max()))[0]
    def sing(s,who,ph,note,dur,prev=None,seed=0,vib=.35,rate=5.6,late=.28,bleat=0.,bend=0.):
        """the consonants keep their speed, the vowel is held. bleat: how much of a goat is in the held part. bend: semitones it climbs at the end"""
        import pyworld
        sp,ap,f,e=s.spoken(who,ph); vo=s.ons(who,ph); a=vo[0]; n=len(f); hi=np.where(e>.55*e.max())[0]; a2=min(a+7,hi[0]+3); z=min(n-1,max(hi[-1]-2,a2+4)); on=np.arange(0,a2); L1=ph[-1]; tl=64 if ph[-2:] in('ns','nd','ld') else 34 if L1 in 'sz' else 24 if L1 in 'tpdk' else 12 if L1 in 'ɹðnmŋl' else 8; tail=np.arange(z,min(n,z+tl)); L=max(6,int(dur/.005)-(a2-a)-min(len(tail),14)); u=np.linspace(0,1,L); q=np.concatenate([on,a2+(z-a2)*u,tail]); i=np.clip(q.astype(int),0,n-2); w=(q-i)[:,None]; S=np.exp(np.log(sp[i])*(1-w)+np.log(sp[i+1])*w); A=ap[i]*(1-w)+ap[i+1]*w
        if ph[0] in 'ʃs': S[:a]*=3.
        if ph[0] in 'hp': S[:a]*=2.5
        k=len(q); x=(np.arange(k)-a)*.005; r=np.random.default_rng(seed); no=np.full(k,float(note)); g=np.clip(x/.07,0,1); no=no+((prev-note)*(1-g*g*(3-2*g))*.8 if prev is not None and abs(prev-note)<9 else -1.4*np.exp(-np.maximum(0,x)/.05)); sw=np.clip((x-late)/.30,0,1); no+=vib*sw*np.sin(2*np.pi*rate*x)*(dur>.45); no+=bend*np.clip(x/max(.1,dur),0,1)**2; no+=np.convolve(r.normal(0,.16,k),np.ones(12)/12,'same')
        if bleat: ph_=np.sin(2*np.pi*8.3*x+.6*np.sin(2*np.pi*1.1*x)); no+=bleat*.9*sw*ph_; S=S*np.exp(bleat*1.1*sw*ph_)[:,None]
        voiced=np.r_[(f[on]>0)&(on>=a),np.ones(L,bool),f[tail]>0]; F=np.where(voiced,440*2**((no-69)/12),0.); y=pyworld.synthesize(F.astype(np.float64),np.ascontiguousarray(S),np.ascontiguousarray(np.clip(A,0,1)),SR,5.); y=y[:int(k*.005*SR)]; m=np.sqrt((y[int(a*.005*SR):]**2).mean())+1e-9; y=y/m*.12; j=int(.02*SR); y[-j:]*=np.linspace(1,0,j); y[:60]*=np.linspace(0,1,60); return y,a*.005
    def part(s,who,notes,at,N,reg=0,cent=0,late=0.,seed=0,**k):
        """notes: (beat, length, syllable, phonemes, midi[, extra dict]) -> samples and syllable times"""
        o=np.zeros(N); T=[]; prev=None; end=-9; notes=sorted(notes,key=lambda q:q[0])
        for q,nn in enumerate(notes):
            b,d,sy,ph,m=nn[:5]; ex={**k,**(nn[5] if len(nn)>5 else {})}; nt=m+reg+cent/100; nx=notes[q+1] if q+1<len(notes) else None; gap=max(0,at(b+d)-(at(nx[0])-s.ons(who,nx[3])[0]*.005)) if nx else 0
            y,lead=s.sing(who,ph,nt,max(.11,at(d)*.96-gap),prev if b-end<.3 else None,seed+q+ord(who),**ex); t=at(b)+late; i=int((t-lead)*SR); y=y*(1.1 if d>.7 else .92); j=max(0,-i); y=y[j:]; i=max(0,i); y=y[:N-i]; o[i:i+len(y)]+=y; T.append([round(max(0,t-lead),3),round(t+at(d),3),sy]); prev=nt; end=b+d
        return o,T
def mp3(path,v,peak=.8): os.makedirs(os.path.dirname(path),exist_ok=True); v=v/(abs(v).max()+1e-9)*peak; subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-q:a','4',path],input=v.astype('<f4').tobytes(),check=True)
def words(H,**k):
    """adds to words.json, safely when several singers run at once"""
    import fcntl
    with open(H+'/words.lock','w') as l: fcntl.flock(l,fcntl.LOCK_EX); p=H+'/words.json'; W=json.load(open(p)) if os.path.exists(p) else {}; W.update(k); open(p+'.t','w').write(json.dumps(W)); os.replace(p+'.t',p)
# ---- whole phrases: said in one breath, so that the words run into each other as they should, then bent to the tune
def _feat(sp):
    """what a frame sounds like, whoever says it: 20 smooth numbers from the spectrum"""
    L=np.log(sp+1e-12); n=L.shape[1]; e=np.geomspace(4,n*.7,25).astype(int); B=np.stack([L[:,a:max(a+1,b)].mean(1) for a,b in zip(e,e[1:])],1); en=B.mean(1,keepdims=True); C=np.fft.rfft(np.concatenate([B-en,(B-en)[:,::-1]],1),axis=1).real[:,1:14]; C/=C.std(0)+1e-6; return np.c_[C,2.*(en-en.mean())/(en.std()+1e-6)]
def _dtw(A,B):
    D=np.sqrt(((A[:,None]-B[None])**2).sum(2)); n,m=D.shape; C=np.full((n+1,m+1),1e18); C[0,0]=0
    for i in range(1,n+1):
        up=np.minimum(C[i-1,:-1],C[i-1,1:]+D[i-1]*.4)+D[i-1]; row=C[i]
        for j in range(1,m+1): row[j]=min(up[j-1],row[j-1]+D[i-1,j-1]*1.4)
    i,j=n,m; M=np.zeros(n,int)
    while i>0 and j>0:
        M[i-1]=j-1; k=min(((C[i-1,j-1],0),(C[i-1,j],1),(C[i,j-1],2)))[1]
        if k==0: i-=1;j-=1
        elif k==1: i-=1
        else: j-=1
    return M
def phrase(S,who,text,notes,at,speed=.85,vib=.35,rate=5.6,late=.28,bleat=0.,seed=0,cent=0,sib=2.2,glide=.06):
    """notes as in Singers.part -> samples, second at which they start, syllable times"""
    import pyworld
    v,_=S.K.create(text,voice=S.style(who),speed=speed); v=S.trim(np.asarray(v,float).squeeze()); v=v/abs(v).max()*.8; f,t=pyworld.harvest(v,SR,f0_floor=60,f0_ceil=600); sp=pyworld.cheaptrick(v,f,t,SR); ap=pyworld.d4c(v,f,t,SR); n=len(f); e=np.array([np.sqrt((v[max(0,int(x*SR)-240):int(x*SR)+240]**2).mean()) for x in t])
    F=[];on=[];k=0                      # the same words, syllable by syllable: we know where those begin
    for q in notes: a=S.spoken(who,q[3]); o=S.ons(who,q[3])[0]; F.append(_feat(a[0])); on.append(k+o); k+=len(a[2])
    M=_dtw(np.concatenate(F),_feat(sp)); V=[int(M[o]) for o in on]
    for i in range(1,len(V)): V[i]=max(V[i],V[i-1]+5)
    V=[min(x,n-8) for x in V]; hold=(f>0)&(e>.35*np.percentile(e,95)); fr=lambda b:int(round(at(b)/.005))
    pre=V[0]; q=[np.arange(0,pre)]; t0=at(notes[0][0])-pre*.005; notef=[np.full(pre,float(notes[0][4]))]; T=[]; since=[np.zeros(pre)]; blt=[np.zeros(pre)]
    for i,nn in enumerate(notes):
        a=V[i]; last=i+1==len(notes); b=n if last else V[i+1]; tgt=fr(nn[0]+nn[1])-fr(nn[0])+(20 if last else 0) if last else fr(notes[i+1][0])-fr(nn[0]); h=hold[a:b].copy(); L=b-a
        if last: z=np.where(h)[0]; z=z[-1] if len(z) else L//2
        else:                             # the sounds before the next vowel keep their speed
            z=np.where(h)[0]; g=np.where(e[a:b]<.5*e[a:b].max())[0]; g=g[g>L*.35]; z=g[0] if len(g) else int(L*.75)
        z=max(3,min(L,z)); c=L-z; 
        if c>tgt*.6: c2=int(tgt*.6)
        else: c2=c
        w0=min(5,z-1); m=max(3,tgt-c2-w0); idx=np.concatenate([a+np.arange(w0),a+np.linspace(w0,z-1,m),a+z+np.linspace(0,c-1,c2) if c2>0 else np.zeros(0)]); q.append(np.clip(idx,0,n-1.01)); notef.append(np.full(len(idx),float(nn[4]))); since.append(np.arange(len(idx))*.005); ex=nn[5] if len(nn)>5 else {}; blt.append(np.full(len(idx),ex.get('bleat',bleat))); T.append([round(max(0,at(nn[0])-.03),3),round(at(nn[0]+nn[1]),3),nn[2]])
    q=np.concatenate(q); no=np.concatenate(notef); x=np.concatenate(since); bl=np.concatenate(blt); k=len(q); g=int(glide/.005); no=np.convolve(np.r_[np.full(g,no[0]),no,np.full(g,no[-1])],np.hanning(g*2+1)/np.hanning(g*2+1).sum(),'same')[g:-g]; r=np.random.default_rng(seed); sw=np.clip((x-late)/.3,0,1); no=no+cent/100+vib*sw*np.sin(2*np.pi*rate*x)+np.convolve(r.normal(0,.16,k),np.ones(12)/12,'same')
    i=np.clip(q.astype(int),0,n-2); w=(q-i)[:,None]; Sx=np.exp(np.log(sp[i])*(1-w)+np.log(sp[i+1])*w); A=ap[i]*(1-w)+ap[i+1]*w; ph=np.sin(2*np.pi*8.3*x+.6*np.sin(2*np.pi*1.1*x)); no=no+bl*.9*sw*ph; Sx=Sx*np.exp(bl*1.1*sw*ph)[:,None]
    vd=f[i]>0; hf=Sx[:,Sx.shape[1]//3:].sum(1)/(Sx.sum(1)+1e-12); Sx[(~vd)&(hf>.25)]*=sib**2; lv=np.convolve(np.where(vd,e[i],0),np.ones(15)/15,'same'); G=np.where(vd,np.clip(.55*np.percentile(e,90)/np.maximum(lv,1e-4),.6,2.6),1.2); G=np.convolve(np.r_[np.full(12,G[0]),G,np.full(12,G[-1])],np.ones(25)/25,'same')[12:-12]; Sx*=(G**2)[:,None]
    y=pyworld.synthesize(np.where(vd,440*2**((no-69)/12),0.).astype(np.float64),np.ascontiguousarray(Sx),np.ascontiguousarray(np.clip(A,0,1)),SR,5.); m=np.sqrt((y[abs(y)>.1*abs(y).max()]**2).mean())+1e-9; y=y/m*.12; j=int(.05*SR); y[-j:]*=np.linspace(1,0,j); return y,t0,T
def phrases(S,who,P,at,N,late=0.,**k):
    """P: [(text, notes[, extra settings of phrase])]. late: seconds behind the beat"""
    o=np.zeros(N); T=[]
    for j,p in enumerate(P):
        y,t0,tt=phrase(S,who,p[0],p[1],at,**{'seed':j,**k,**(p[2] if len(p)>2 else {})}); i=int((t0+late)*SR); y=y[max(0,-i):]; i=max(0,i); y=y[:N-i]; o[i:i+len(y)]+=y; T+=tt
    return o,sorted(T)
