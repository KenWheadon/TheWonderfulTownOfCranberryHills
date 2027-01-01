"""sing.py KOKORO_FOLDER [v s a t b spoken] : records Living Records. v is Vice Principal Void (the voice of Time Out, with the same voice an octave lower under it), s a t b are the four records who sing back.
Every phrase is said in one breath and bent to the tune (singer.phrase, from Say It Out Loud). Writes vo/*.mp3, words.json, and out/*.npy for mix.py."""
import sys,os,re,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../../films/time-out/film')
from singer import *; from voices import under,say,VO_; from score import *
VOICE=dict(v=VO_,s='af_heart',a='af_bella+bf_lily',t='am_liam+am_michael',b='am_onyx+bm_lewis'); N=int((at(END)+4)*SR)
K=dict(v=dict(vib=.42,rate=5.0,late=.30,speed=.82),s=dict(cent=5,late_=.010),a=dict(cent=-4,late_=.016),t=dict(cent=-6,late_=.014),b=dict(cent=3,late_=.008))
if __name__=='__main__':
    want=sys.argv[2:] or [*'vsatb','spoken']; S=Singers(sys.argv[1],VOICE); os.makedirs(H+'/out',exist_ok=True); REC=records()
    for w in want:
        if w=='spoken':
            for n,b,t in SAY:
                y,Tm=say(S.K,[q if i%2==0 else .35 for i,q in enumerate(re.split(r'(\.\.\.) ',t))],VO_,.84,-2,True); mp3(f'{H}/vo/{n}.mp3',y,.85); np.save(f'{H}/out/{n}.npy',y.astype(np.float32)); words(H,**{n:Tm})
            print('spoken'); continue
        k=dict(K[w]); late=k.pop('late_',0.); o=np.zeros(N); T_=[]
        for j,(text,notes,ex) in enumerate(VOID if w=='v' else REC[w]):
            soft=ex.pop('soft',0) if ex else 0; y,t0,tt=phrase(S,w,text,notes,at,**{'seed':j,**k}); i=int((t0+late)*SR); y=y[max(0,-i):]; i=max(0,i); o[i:i+len(y)]+=y*(.8 if soft else 1); T_+=tt
        if w=='v': o=.55*o+.45*under(o)
        mp3(f'{H}/vo/song_{w}.mp3',o); np.save(f'{H}/out/song_{w}.npy',o.astype(np.float32)); words(H,**{'song_'+w:sorted(T_)}); print(w,'sung',flush=True)
