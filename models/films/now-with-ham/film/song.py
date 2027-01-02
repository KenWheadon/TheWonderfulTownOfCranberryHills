"""song.py KOKORO_FOLDER [voice] : Bernard sings NOW WITH HAM. Every line is spoken in one breath and then bent to the tune (singer.phrase), so the words stay words.
Out: vo/b_song.mp3 (starts at beat 0), vo/b_no.mp3 (the last NO, by itself), their times in words.json, and the same as samples in out/."""
import sys,os,numpy as np
from beats import *; from singer import *
H=os.path.dirname(os.path.abspath(__file__)); N=int(at(23)*SR); ARM_=float(os.environ.get('ARM',1.05)); BERNARD='bm_daniel+am_fenrir'
L=[('Chez Bernard!',[(0,.45,'shay','ʃˈeɪ',55),(.5,.48,'ber','bɜɹ',60),(1,.9,'nard','nˈɑɹd',64)]),
   ('Now with ham!',[(2,.45,'now','nˈaʊ',62),(2.5,.45,'with','wɪð',62),(3,.9,'ham','hˈæm',67)],dict(speed=.8)),
   ('Noodles flop!',[(4,.45,'noo','nˈu',64),(4.5,.45,'dles','dᵊlz',62),(5,.62,'flaap','flˈɑp',55)]),
   ('Ham does not!',[(6,.45,'ham','hˈæm',60),(6.5,.45,'does','dˈʌz',62),(7,.8,'naat','nˈɑt',67)],dict(speed=.8)),
   ('Arm or leg!',[(12,.45,'arm','ˈɑɹm',64),(12.5,.45,'or','ɔɹ',65),(13,.8,'leg','lˈɛɡ',67)],dict(speed=ARM_)),
   ('Cold or hot!',[(14,.45,'cold','kˈoʊld',65),(14.5,.45,'or','ɔɹ',67),(15,.8,'haat','hˈɑt',69)],dict(speed=ARM_)),
   ('Ham will never, never',[(16,.45,'ham','hˈæm',64),(16.5,.45,'will','wɪl',65),(17,.45,'ne','nˈɛ',67),(17.5,.45,'ver','vɚ',67),(18,.9,'ne','nˈɛ',69),(19,.8,'ver','vɚ',71)],dict(vib=.5)),
   ('Flop!',[(20,1.5,'flaaap','flˈɑp',72)],dict(vib=.75,late=.15,speed=.7))]
if __name__=='__main__':
    V=sys.argv[2] if sys.argv[2:] else BERNARD; S=Singers(sys.argv[1],dict(b=V)); os.makedirs(H+'/../out',exist_ok=True); tag=V if sys.argv[2:] else ''
    o,T=phrases(S,'b',L,at,N,vib=.5,rate=5.8,late=.16,speed=.9,sib=2.6)
    y,t0,Tn=phrase(S,'b','No!',[(0,1.35,'no','nˈoʊ',75)],lambda b:.06+b,vib=.9,rate=6.2,late=.35,speed=.6,sib=2.); n=np.zeros(int(1.75*SR)); i=int(t0*SR); y=y[max(0,-i):][:len(n)-max(0,i)]; n[max(0,i):max(0,i)+len(y)]=y
    np.save(f'{H}/../out/b_song{tag}.npy',o.astype(np.float32)); np.save(f'{H}/../out/b_no{tag}.npy',n.astype(np.float32))
    if not tag: mp3(f'{H}/../vo/b_song.mp3',o); mp3(f'{H}/../vo/b_no.mp3',n); words(H,b_song=T,b_no=Tn); print(T,Tn)
