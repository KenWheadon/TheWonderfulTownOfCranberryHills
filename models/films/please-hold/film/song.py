"""song.py KOKORO_FOLDER [letters] : the hold music of the Cranberry Hills police. o the first officer (the lead), s the second officer (high), t the guard (middle), b the big one (bass), r the burglar, who has one note.
Every phrase is spoken in one breath and then bent to the tune (singer.phrase), so the words stay words."""
import sys,os,numpy as np
from beats import *; from singer import *
H=os.path.dirname(os.path.abspath(__file__)); N=int(at(86)*SR)
VOICE=dict(o='am_eric',s='af_sky+bf_lily',t='am_liam+am_michael',b='am_onyx+bm_lewis',r='am_puck')
TR=lambda c:{46:(65,62),43:(62,58),51:(67,63),53:(65,60)}[c]
def tone(L,m): return [(*q[:4],x) for q,x in zip(L,m)]
def pads(b0,b1,k): return [('ooh.',[OO(b,3.8,TR(CH[int((b-b0)//4)%4])[k])]) for b in range(b0,b1,4)]
def busy(b0,b1):
    o=[]
    for b in range(b0,b1,4): r=CH[int((b//4)%4)]; r=r if r<50 else r-12; u=r+7 if r<44 else r-5; o.append(('busy, busy, busy, busy.',[(b,.6,'bus','bˈɪz',r),(b+T3,.3,'y','i',r),(b+1,.6,'bus','bˈɪz',r),(b+1+T3,.3,'y','i',r),(b+2,.6,'bus','bˈɪz',u),(b+2+T3,.3,'y','i',u),(b+3,.6,'bus','bˈɪz',r),(b+3+T3,.3,'y','i',r)],dict(speed=1.05)))
    return o
H2=lambda b,m=(62,58):('Please hold!',hold(b,m))
some=lambda o,m:("Somebody's coming,",tone(sh(SOME[:-1],o),m)); so=lambda o,m:('so please, please hold!',tone(sh(SOME[-1:]+SOPL,o),m))
PPP=lambda m:('Please, please, please,',[(60,.9,'please','plˈiz',m[0]),(61,.9,'please','plˈiz',m[1]),(62,1.8,'please','plˈiz',m[2])]); TOPN=lambda m,**k:('hold!',[(TOP,7.,'hold','hˈoʊld',m)],k)
P=dict(
 o=[('All of our officers are busy right now.',ALLOF),('Please stay on the line,',STAY[:5]),("we'll get to you somehow.",STAY[5:]),H2(16),H2(20),some(0,(63,63,62,60,58)),so(0,(58,60,60,60)),H2(48),H2(52),some(32,(63,63,62,60,58)),PPP((60,62,63)),TOPN(62)],
 s=pads(0,16,0)+[H2(16,(65,62)),H2(18,(65,62)),H2(20,(62,62)),H2(22,(62,58)),some(0,(67,67,65,63,62)),so(0,(62,65,65,63))]+pads(32,48,0)+[H2(48,(65,62)),H2(50,(65,62)),H2(52,(62,62)),H2(54,(62,58)),some(32,(67,67,65,63,62)),PPP((65,65,67)),TOPN(65)],
 t=pads(0,16,1)+[H2(18,(62,58)),H2(22,(58,55)),some(0,(58,58,58,55,55)),so(0,(55,57,57,57))]+pads(32,48,1)+[H2(50,(62,58)),H2(54,(58,55)),some(32,(58,58,58,55,55)),PPP((57,57,60)),TOPN(58)],
 b=busy(0,16)+[H2(18,(46,46)),H2(22,(43,43))]+busy(24,32)+[H2(50,(46,46)),H2(54,(43,43))]+busy(56,60)+[PPP((41,41,41)),TOPN(46)],
 r=[TOPN(70,vib=.6,late=.5)])
K=dict(o=dict(vib=.35),s=dict(cent=4,late=.010),t=dict(cent=-6,late=.016),b=dict(cent=3,late=.012),r=dict(cent=2))
if __name__=='__main__':
    S=Singers(sys.argv[1],VOICE); os.makedirs(H+'/../out',exist_ok=True)
    for w in sys.argv[2:] or 'ostbr': o,T=phrases(S,w,P[w],at,N,**{'vib':.25,**K[w]}); mp3(f'{H}/../vo/{w}_song.mp3',o); np.save(f'{H}/../out/{w}_song.npy',o.astype(np.float32)); words(H,**{w+'_song':T}); print(w,'sung',flush=True)
