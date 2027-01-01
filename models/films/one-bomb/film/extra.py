"""extra.py KOKORO : the building's second line, and the little sung line at the end"""
import sys,os,re; who_=sys.argv; H=os.path.dirname(os.path.abspath(__file__)); src=open(H+'/song.py').read().split("\nJ={}")[0]; exec(src)
from beats import BT
Z=[(0,.8,'i','ˈaɪ',57),(.8,.8,'just','dʒˈʌst',57),(1.6,.8,'have','hˈæv',60),(2.6,.8,'ze','zˈɪ',64),(3.4,.8,'ro','ɹoʊ',62),(4.4,2.4,'bombs','bˈɑːmz',64)]
U=[(a,b,c,d,e-0) for a,b,c,d,e in Z]; y,s=singp('m',U,1,0); y=y*(1+0*y); v=np.concatenate([np.zeros(int(max(0,s)*SR)),y,np.zeros(2400)])
W=json.load(open(H+'/words.json'))
def save(n,v,w): subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-q:a','2',f'{H}/../vo/{n}.mp3'],input=(v/abs(v).max()*.85).astype('<f4').tobytes(),check=True); W[n]=w
save('m5',v,[[round(at(1+u[0])-.05,2),round(at(1+u[0]+u[1]),2),u[2]] for u in U]); print('m5',len(v)/SR)
def bld(n,L,sp,vv,pit):
    ns=vv.split('+'); st=sum(K.get_voice_style(x) for x in ns)/len(ns); r=2**(pit/12); P=[np.zeros(1200)]; w=[]; t=.05
    for i,s in enumerate(L):
        v,_=K.create(s,voice=st,speed=sp/r); v=np.asarray(v,float).squeeze(); v=np.interp(np.arange(int(len(v)/r))*r,np.arange(len(v)),v); on=np.where(abs(v)>.012)[0]; v=v[on[0]:on[-1]+1]; v[:60]*=np.linspace(0,1,60); v[-400:]*=np.linspace(1,0,400); v/=np.sqrt((v[abs(v)>.03]**2).mean()); w.append([round(t,2),round(t+len(v)/SR,2),re.sub('[^a-z ]','',s.lower())]); P+=[v,np.zeros(int(.22*SR))]; t+=len(v)/SR+.22
    v=np.concatenate(P); save(n,np.tanh(v*.5)*2,w); print(n,len(v)/SR)
bld('f2',["I'm very flammable!"],.95,'am_onyx+am_santa',-2)
json.dump(W,open(H+'/words.json','w'))
