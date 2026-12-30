"""song.py KOKORO_FOLDER [letters] : everybody who sings in Say It Out Loud. g the goat (the lead), c Cheeto Clown, p Pig Man, n Mr. Noon.
q the mime, y the blind Cyclops and G the goat with a mouth full of nothing are sung too, but only to move their lips: nobody ever hears them. S is the goat's last line, all alone.
Every phrase is spoken in one breath and then bent to the tune (singer.phrase), so the words stay words."""
import sys,os,numpy as np
from beats import *; from singer import *
H=os.path.dirname(os.path.abspath(__file__)); N=int(at(140)*SR)
VOICE=dict(g='bm_george',c='am_adam+am_puck',p='am_eric+am_liam',n='am_fenrir+am_onyx',q='am_liam',y='am_onyx')
def cho(L,**k):
    """the 16 syllables of a chorus as its six phrases"""
    return [(t,L[a:b],k) for t,a,b in(('Say it!',0,2),('Say it!',2,4),('Say it out loud!',4,8),('Say it!',8,10),('Say it!',10,12),('Say it out loud!',12,16)) if len(L)>=b]
def fin(line,top,**k): L=final(line,top); L[-1]=(*L[-1],k) if k else L[-1]; return cho(L)
V1=lambda b:[('I have so much to say.',VERSE(b))]
P=dict(g=cho(chorus(56,LEAD))+cho(chorus(72,LEAD))+fin(LEAD,62,bleat=.55),c=cho(chorus(72,HIGH))+fin(HIGH,67),p=cho(chorus(72,LOW))+fin(LOW,59),n=cho(chorus(72,[x-12 for x in LEAD]))+fin([x-12 for x in LEAD],43),
 q=V1(4)+[('So much to say!',LOUDER)]+cho(chorus(44,LEAD))[:2],y=[('There are words in my heart.',HEART[:6]),('Here comes the good part.',HEART[6:])],G=V1(100))
K=dict(g=dict(vib=.45,speed=1.,sib=3),c=dict(cent=4,late=.012),p=dict(cent=-7,late=.018,speed=1.,sib=3),n=dict(cent=5,late=.024,speed=.7,sib=3))      # speed and sib were chosen by ear of two speech recognisers: said too slowly, Pig Man's "Say it" turns into another word
if __name__=='__main__':
    S=Singers(sys.argv[1],VOICE); os.makedirs(H+'/../out',exist_ok=True)
    for w in sys.argv[2:] or 'gcpnqyGS':
        if w=='S':
            y,t0,T=phrase(S,'g','That is our soup!',[(0,.55,'that','ðˈæt',55),(.62,.5,'is','ˈɪz',55),(1.2,.75,'our','ˈaʊɚ',57),(2.05,3.6,'soup','sˈup',62)],lambda b:.12+b*.62,bleat=.5,vib=.5,late=.7); o=np.zeros(int(3.9*SR)); i=max(0,int(t0*SR)); y=y[max(0,-int(t0*SR)):][:len(o)-i]; o[i:i+len(y)]=y; mp3(f'{H}/../vo/g_soup.mp3',o); words(H,g_soup=T); print('soup',flush=True); continue
        o,T=S.part('c',chorus(72,HIGH)+final(HIGH,67),at,N,**K['c']) if w=='c' else phrases(S,'g' if w=='G' else w,P[w],at,N,**K.get(w,{})); nm='g_quiet' if w=='G' else w+'_song'; mp3(f'{H}/../vo/{nm}.mp3',o); words(H,**{nm:T}); w!='G' and np.save(f'{H}/../out/{w}_song.npy',o.astype(np.float32)); print(w,'sung',flush=True)
