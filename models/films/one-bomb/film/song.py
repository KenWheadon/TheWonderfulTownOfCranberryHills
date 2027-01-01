"""song.py KOKORO_FOLDER : sings ONE BOMB with Kokoro and WORLD (the method of Farty Boys): each syllable is spoken once, then put on its note and its beat.
Writes out/song.npz, vo/m_song.mp3 with its syllables in words.json for the lips (second 0 = beat 0), and one mp3 for the crowd."""
import sys,os,json,subprocess,numpy as np
from beats import *
H=os.path.dirname(os.path.abspath(__file__)); SR=24000; N=int(at(132)*SR); TILT={'m':1.}
VOICE=dict(m='am_liam+am_adam',k='am_puck+bm_lewis',n='am_onyx+am_santa',b='af_heart+bf_lily',r='am_michael+bm_fable'); REG=dict(m=0,k=-12,n=-12,b=0,r=-12)
import pyworld; from kokoro_onnx import Kokoro
K=Kokoro(sys.argv[1]+'/kokoro-v1.0.onnx',sys.argv[1]+'/voices-v1.0.bin'); C={}
def spoken(who,ph):
    if (who,ph) not in C:
        ns=VOICE[who].split('+'); st=sum(K.get_voice_style(x) for x in ns)/len(ns); v,_=K.create(ph,voice=st,speed=.8,is_phonemes=True); v=np.asarray(v,float).squeeze(); on=np.where(abs(v)>.02*abs(v).max())[0]; v=v[max(0,on[0]-120):on[-1]+240]; v=v/abs(v).max()*.8
        f,t=pyworld.harvest(v,SR,f0_floor=60,f0_ceil=600); C[who,ph]=(pyworld.cheaptrick(v,f,t,SR),pyworld.d4c(v,f,t,SR),f,np.array([np.sqrt((v[max(0,int(x*SR)-240):int(x*SR)+240]**2).mean()) for x in t]))
    return C[who,ph]
def ons(who,ph): sp,ap,f,e=spoken(who,ph); return np.where((f>0)&(e>.12*e.max()))[0]
def sing(who,ph,note,dur,prev=None,seed=0,shake=0.):
    sp,ap,f,e=spoken(who,ph); a=ons(who,ph)[0]; n=len(f); hi=np.where(e>.55*e.max())[0]; a2=min(a+7,hi[0]+3); z=min(n-1,max(hi[-1]-2,a2+4)); on=np.arange(0,a2); tl=30 if ph[-2:] in('st','nt','nd') else 26 if ph[-1] in 'sz' else 20 if ph[-1] in 'pdt' else 18 if ph[-1] in 'mvl' else 8; tail=np.arange(z,min(n,z+tl)); L=max(6,int(dur/.005)-(a2-a)-min(len(tail),14)); u=np.linspace(0,1,L); q=np.concatenate([on,a2+(z-a2)*(u**1.35 if 'ɪ' in ph[-2:] else u),tail]); i=np.clip(q.astype(int),0,n-2); w=(q-i)[:,None]; S=np.exp(np.log(sp[i])*(1-w)+np.log(sp[i+1])*w); A=ap[i]*(1-w)+ap[i+1]*w
    if ph[0] in 'ʃsθhkt': S[:a]*=4.
    if ph[0]=='b': S[:a2]*=1.6
    k=len(q); s=(np.arange(k)-a)*.005; r=np.random.default_rng(seed); no=np.full(k,float(note)); g=np.clip(s/.06,0,1); no=no+((prev-note)*(1-g*g*(3-2*g))*.8 if prev is not None and abs(prev-note)<9 else -1.4*np.exp(-np.maximum(0,s)/.05)); no+=(.40+shake)*np.clip((s-.22)/.22,0,1)*np.sin(2*np.pi*6.2*s)*(dur>.45)
    if ph=='ˈuː': no=note-7+7*np.clip(s/dur*2.2,0,1)**.7-2.5*np.clip((s/dur-.75)/.25,0,1)          # the Ooh slides up like a man on a ledge
    no+=np.convolve(r.normal(0,.16,k),np.ones(12)/12,'same'); voiced=np.r_[(f[on]>0)&(on>=a),np.ones(L,bool),f[tail]>0]; F=np.where(voiced,440*2**((no-69)/12),0.); fr=np.linspace(0,1,S.shape[1])*SR/2; S=S*10**(np.interp(fr,(0,300,1500,2600,4500,12000),(-2,0,2,6,5,2))/10)
    y=pyworld.synthesize(F.astype(np.float64),np.ascontiguousarray(S),np.ascontiguousarray(np.clip(A,0,1)),SR,5.)[:int(k*.005*SR)]; y=y/(np.sqrt((y[int(a*.005*SR):]**2).mean())+1e-9)*.12; j=int(.02*SR); y[-j:]*=np.linspace(1,0,j); y[:60]*=np.linspace(0,1,60); return y,a*.005
def feat(S,e): 
    f=np.linspace(0,SR/2,S.shape[1]); m=np.linspace(0,1,25); c=700*(np.exp(m*np.log(1+9000/700))-1); B=np.maximum(0,1-abs(f[None]-c[1:-1,None])/((c[2:]-c[:-2])/2)[:,None]); X=np.log(S@B.T+1e-9); X-=X.mean(1,keepdims=True)*.8; return X/X.std()
def dtw(A,B):
    D=((A[:,None]-B[None])**2).mean(2); n,m=D.shape; C_=np.full((n+1,m+1),1e9); C_[0,0]=0; P=np.zeros((n,m),int)
    for i in range(n):
        for j in range(m): o=(C_[i,j]+D[i,j]*1.6,C_[i,j+1]+D[i,j],C_[i+1,j]+D[i,j]); k=int(np.argmin(o)); C_[i+1,j+1]=o[k]; P[i,j]=k
    i,j=n-1,m-1; M=np.zeros(n,int)
    while i>=0 and j>=0: M[i]=j; k=P[i,j]; i-=k in(0,1); j-=k in(0,2)
    return M
PH={}
def phrase(who,U):
    """the whole phrase said once in one breath, and where each syllable starts and where its vowel starts (in 5 ms steps)"""
    key=(who,tuple(u[3] for u in U))
    if key in PH: return PH[key]
    ns=VOICE[who].split('+'); st=sum(K.get_voice_style(x) for x in ns)/len(ns); tx=''
    for u in U: tx+=u[3]+('' if u[2]in('sin','ma') else ' ')
    v,_=K.create(tx.strip()+'!',voice=st,speed=.78,is_phonemes=True); v=np.asarray(v,float).squeeze(); on=np.where(abs(v)>.02*abs(v).max())[0]; v=v[max(0,on[0]-240):on[-1]+480]; v=v/abs(v).max()*.8; f,t=pyworld.harvest(v,SR,f0_floor=60,f0_ceil=600); sp=pyworld.cheaptrick(v,f,t,SR); ap=pyworld.d4c(v,f,t,SR); e=np.array([np.sqrt((v[max(0,int(x*SR)-240):int(x*SR)+240]**2).mean()) for x in t])
    R=[spoken(who,u[3]) for u in U]; L=[len(r[2]) for r in R]; M=dtw(np.concatenate([feat(r[0],r[3]) for r in R]),feat(sp,e)); b=[0]; c=0
    for l in L: c+=l; b.append(int(M[min(c,len(M)-1)]))
    b[-1]=len(f); vo=[]; c=0
    for i,u in enumerate(U):
        a=ons(who,u[3]); vow=[k for k,x in enumerate(u[3]) if x in 'aeiouɑæʌəɛɪʊɔ'][0]; k0=a[0]; r=R[i]; hi=np.where(r[3]>.6*r[3][a].max())[0]; k0=hi[hi>=k0][0] if vow else k0; x=int(np.clip(M[min(c+k0,len(M)-1)],b[i],b[i+1]-3)); vo.append(x); c+=L[i]
    PH[key]=(sp,ap,f,e,b,vo); return PH[key]
def singp(who,U,b0,up):
    """the phrase again, with every vowel on its beat and every note in its place"""
    sp,ap,f,e,b,vo=phrase(who,U); n=len(f); t0=[at(b0+u[0]) for u in U]; X=[(t0[0]-min(.16,(vo[0]-b[0])*.005),b[0])]
    for i,u in enumerate(U):
        X.append((t0[i],vo[i]))
        if i+1<len(U):
            gap=t0[i+1]-t0[i]; lead=min((vo[i+1]-b[i+1])*.005,.42*min(gap,.24)); coda=t0[i+1]-lead; end=min(coda,t0[i]+at(u[1])*1.05)
            if end<coda-.05: X.append((end-.05,b[i+1]-6)); X.append((end+.04,b[i+1])); X.append((coda-.005,b[i+1]+.1))
            else: X.append((coda,b[i+1]))
        else: X.append((t0[i]+at(u[1])-.06,max(vo[i]+2,n-14))); X.append((t0[i]+at(u[1])+.05,n-1.01))
    Y=[X[0]]
    for p in X[1:]: Y.append((max(p[0],Y[-1][0]+.004),max(p[1],Y[-1][1]+.01)))
    tx,qx=zip(*Y); T=np.arange(tx[0],tx[-1],.005); q=np.clip(np.interp(T,tx,qx),0,n-1.01); i=q.astype(int); w=(q-i)[:,None]; S=np.exp(np.log(sp[i])*(1-w)+np.log(sp[i+1])*w); A=ap[i]*(1-w)+ap[i+1]*w; k=len(T); no=np.zeros(k); amp=np.ones(k); r=np.random.default_rng(len(U)+int(b0))
    for j,u in enumerate(U):
        m=u[4]+up+REG[who]; a_=T>=t0[j]-.035 if j else T>-9; s=T-t0[j]; d=at(u[1]); no[a_]=m
        vib=(.40+.35*(b0>=C2))*np.clip((s-.22)/.22,0,1)*np.sin(2*np.pi*6.2*s)*(d>.45); no[a_]+=vib[a_]
        if u[2]=='ooh': no[a_]=(m-7+7*np.clip(s/d*2.2,0,1)**.7-2.5*np.clip((s/d-.75)/.25,0,1))[a_]
        amp[(T>t0[j]+d+.03)&((T<t0[j+1]-.12) if j+1<len(U) else True)]=1e-3
    no=np.convolve(np.pad(no,5,'edge'),np.ones(11)/11,'valid')+np.convolve(r.normal(0,.14,k),np.ones(12)/12,'same'); amp=np.convolve(np.pad(amp,4,'edge'),np.ones(9)/9,'valid'); F=np.where((f[i]>0)&(f[i+1]>0),440*2**((no-69)/12),0.)
    ev=np.interp(q,np.arange(n),e); g=(np.maximum(ev,.05*e.max())/np.percentile(e,80))**-.35; fr=np.linspace(0,1,S.shape[1])*SR/2; S=S*(g*amp)[:,None]**2*10**(np.interp(fr,(0,300,1500,2600,4500,12000),(-2,0,2,6,6,3))/10)
    y=pyworld.synthesize(F.astype(np.float64),np.ascontiguousarray(S),np.ascontiguousarray(np.clip(A,0,1)),SR,5.); y=y/np.sqrt((y[abs(y)>.1*abs(y).max()]**2).mean())*.12; y[:60]*=np.linspace(0,1,60); y[-300:]*=np.linspace(1,0,300); return y,tx[0]
def split(U):
    """phrases: a new one after every rest"""
    O=[[]]; end=None
    for u in U:
        if end is not None and u[0]-end>.35 or O[-1] and O[-1][-1][2]=='ooh': O.append([])
        O[-1].append(u); end=u[0]+u[1]
    return O
def track(who,parts):
    o=np.zeros(N); T=[]
    for b0,U,up in parts:
        for G in split(U):
            if G[0][2]=='ooh': y,lead=sing(who,G[0][3],G[0][4]+up+REG[who],at(G[0][1])*.95,None,3,.2); s=at(b0+G[0][0])-lead
            else: y,s=singp(who,G,b0,up)
            s+=dict(m=0,k=.01,n=.03,b=0.,r=.018)[who]; i=int(s*SR)
            if i<0: y=y[-i:]; i=0
            y=y[:N-i]; o[i:i+len(y)]+=y; T+=[[round(max(0,at(b0+u[0])-.06),3),round(at(b0+u[0]+u[1]),3),u[2]] for u in G]
    return o,T
J={}; who=sys.argv[2]        # one singer at a time, several at once; then merge
if who=='merge':
    W=json.load(open(H+'/words.json'))
    for w in VOICE: v,T=np.load(f'{H}/../out/part_{w}.npy'),json.load(open(f'{H}/../out/part_{w}.json')); J[w]=v; W[w+'_song']=T; subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-q:a','3',f'{H}/../vo/{w}_song.mp3'],input=(v/abs(v).max()*.85).astype('<f4').tobytes(),check=True)
    np.savez_compressed(H+'/../out/song.npz',**{k:v.astype(np.float32) for k,v in J.items()}); json.dump(W,open(H+'/words.json','w')); print('sung')
else: v,T=track(who,[(V1,VERSE,0),(C1,CHORUS,0),(C2,CHORUS,UP)] if who=='m' else [(C2,CROWD,UP)]); np.save(f'{H}/../out/part_{who}.npy',v); json.dump(T,open(f'{H}/../out/part_{who}.json','w'))
