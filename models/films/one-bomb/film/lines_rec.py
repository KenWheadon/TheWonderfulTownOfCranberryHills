"""lines_rec.py KOKORO_FOLDER : cuts the ElevenLabs takes in raw/ into lines (by loudness) and records the new characters with Kokoro. Writes vo/*.mp3 and words.json"""
import sys,os,json,re,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); W=json.load(open(H+'/words.json')); SR=24000
def save(n,v,words): subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-q:a','2',f'{H}/../vo/{n}.mp3'],input=(v/abs(v).max()*.85).astype('<f4').tobytes(),check=True); W[n]=words; print(n,round(len(v)/SR,2),words)
# take, [(line name, from, to, [words of each sentence])]
CUT=dict(t=[('t1',0,2.4,["we're open"]),('t2',2.4,4.6,["we're open"]),('t3',4.6,7.2,['sir','we sell bombs']),('t4',7.2,9.4,['would you like a bag']),('t5',9.4,11,["we're closed"])],n=[('n1',0,1.6,['do my hip']),('n2',1.6,4.4,['ooh','that got it'])],
 k=[('k1',0,2.6,['blow up my bakery']),('k2',2.6,5.4,['i want it finished']),('k3',5.4,8,['pick my bakery'])],o=[('o1',0,3,['pick me','i have a meeting at three'])],r=[('r1',0,3.,['chief','he could blow up the fire']),('r2',3.,7,['that is how fire works chief'])],c=[('c1',0,3,["that's not how fire works kevin"])],b=[('b1',2.6,4,['well',"it's lit"])],e=[('e1',0,2.6,['i exploded in the spring']),('e2',2.6,4.5,['highly recommend'])])
def runs(v,gap=.16):
    n=int(.01*SR); e=np.array([np.sqrt((v[i:i+n]**2).mean()) for i in range(0,len(v)-n,n)]); on=e>.035*np.percentile(e,98); R=[]
    for i in np.where(on)[0]:
        if R and i-R[-1][1]<=gap*100: R[-1][1]=i
        else: R.append([i,i])
    return [(a*.01,(b+1)*.01) for a,b in R if b-a>=5]
for t,L in CUT.items():
    v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/../raw/{t}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    for n,a,b,ws in L:
        R=[(x,y) for x,y in runs(v) if x>=a-.02 and (x+y)/2<b]; print(n,'sound',[(round(x,2),round(y,2)) for x,y in R]); x0,x1=max(0,R[0][0]-.05),R[-1][1]+.10; s=v[int(x0*SR):int(x1*SR)].copy(); s[:200]*=np.linspace(0,1,200); s[-900:]*=np.linspace(1,0,900)
        if len(ws)==1 or len(R)<2: tm=[[round(R[0][0]-x0,2),round(R[-1][1]-x0,2),' '.join(ws)]]
        else: tm=[[round(R[0][0]-x0,2),round(R[0][1]-x0,2),ws[0]],[round(R[1][0]-x0,2),round(R[-1][1]-x0,2),' '.join(ws[1:])]]
        save(n,s,[[p,q,re.sub('[^a-z ]','',z)] for p,q,z in tm])
import pyworld; from kokoro_onnx import Kokoro
K=Kokoro(sys.argv[1]+'/kokoro-v1.0.onnx',sys.argv[1]+'/voices-v1.0.bin')
MAN=dict(voice='am_liam+am_adam',speed=.95,lift=2.,wide=1.25); BLD=dict(voice='am_onyx+am_santa',speed=.82,pitch=-2,lift=0,wide=1.3)
KL=dict(m1=(MAN,'I have one bomb left.',dict(speed=.8,lift=0)),m2=(MAN,"It's already on fire.",{}),m3=(MAN,'You have... more bombs?',dict(speed=.85,lift=3)),m4=(MAN,'One bomb, please!|Hold this.',dict(lift=4)),f1=(BLD,'Coward!',{}),f2=(BLD,'Pick me!|Pick me!',{}),f3=(BLD,'Over here!|Over here!',{}))
for n,(c,text,o) in KL.items():
    c={**c,**o}; ns=c['voice'].split('+'); st=sum(K.get_voice_style(x) for x in ns)/len(ns); r=2**(c.get('pitch',0)/12); P=[np.zeros(int(.05*SR))]; tm=[]; at=.05
    for i,s in enumerate(text.split('|')):
        v,_=K.create(s,voice=st,speed=min(max(c['speed']/r,.5),2.)); v=np.asarray(v,float).squeeze(); v=np.interp(np.arange(int(len(v)/r))*r,np.arange(len(v)),v); f,t=pyworld.harvest(v,SR); on=f>0; m=np.exp(np.log(f[on]).mean()); g=np.where(on,m*(np.where(on,f,m)/m)**c['wide']*2**(c['lift']/12),0.); v=pyworld.synthesize(g,pyworld.cheaptrick(v,f,t,SR),pyworld.d4c(v,f,t,SR),SR)
        on=np.where(abs(v)>.012)[0]; v=v[on[0]:on[-1]+1]; v[:100]*=np.linspace(0,1,100); v[-400:]*=np.linspace(1,0,400); v/=np.sqrt((v[abs(v)>.03]**2).mean()); g=.22*(i>0); P+=[np.zeros(int(g*SR)),v]; at+=g; tm.append([round(at,2),round(at+len(v)/SR,2),re.sub('[^a-z ]','',s.lower()).strip()]); at+=len(v)/SR
    v=np.concatenate(P+[np.zeros(int(.1*SR))]); v=np.tanh(v*.5)/.5 if n[0]=='f' else v; save(n,v,tm)
json.dump(W,open(H+'/words.json','w'))
