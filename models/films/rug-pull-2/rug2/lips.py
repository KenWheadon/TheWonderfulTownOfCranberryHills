"""Lip movement from a voice recording and its words: loudness decides how far, the letters decide the shape."""
import os,subprocess,numpy as np
VO=os.path.expanduser('~/w/vo/'); SR=16000
# words for each stretch of sound in the recording (split by the silences); '' = a gasp, sob or sigh
TEXT={'c11':[(.11,.31,'e'),(.66,1.9,'no rug'),(2.32,3.3,'no savings'),(3.73,4.36,'just me'),(4.87,5.83,'and my cheetos')],'c12':[(.08,.35,'a'),(.75,1.49,'is that'),(1.88,2.84,'a rug')],'c13':[(.24,.97,'hes a'),(1.17,2.4,'genius')],
'c14':[(.03,.62,'please'),(.68,1.5,'sushi man'),(1.6,2.8,'do we buy the dip')],'c15':[(.08,.62,'a rug'),(.8,2.55,'my very own rug'),(2.69,4.57,'and nobody can ever pull it')],'c17':[(.09,1.21,'they just'),(1.55,2.89,'keep getting pulled')],'c18':[(.19,.6,'hu'),(1.96,3.27,'thats not a cheeto')],
'm11':[(.02,.78,'tatami'),(1.25,1.81,'tatamis up'),(1.94,3.01,'four hundred percent')],'m12':[(.11,2.24,'every rug on this street got pulled'),(2.76,3.71,'but not yours'),(4.26,5.33,'whats your secret pal')],'m13':[(.07,.72,'eee'),(.9,1.34,'it wont'),(1.78,2.19,'it wont'),(2.33,2.94,'pull')],
'm14':[(.64,1.28,'mmm'),(1.62,2.02,'hey'),(2.41,3.35,'thats pretty good'),(3.77,4.44,'a o')],'m15':[(.22,1.03,'so'),(1.49,2.6,'am i up'),(3.08,4.14,'or am i down')],
's11':[(.11,.56,'tatami')],'s12':[(.13,1.1,'i stand'),(1.37,1.91,'on it')],'s13':[(.09,.75,'this'),(1.34,2.19,'is the dip')],'s14':[(.1,.67,'yes'),(1.04,2.06,'a regular day'),(2.5,2.86,'for me'),(3.44,3.98,'sushi man')],
'm1':[(0,.30,'psst'),(.79,.98,'hey'),(1.95,2.92,'you see rugs today')],'c1':[(.21,.9,'dont'),(.95,2.28,'dont say it')],'m2':[(.17,.77,'persian'),(1.46,2.75,'down forty percent')],
'c2':[(0,.77,'forty'),(.98,3.19,'my whole retirement is in persian')],'m3':[(.13,1.0,'and shag'),(1.54,2.07,'shag got'),(2.2,3.36,'pulled at nine ay em')],'c3':[(0,.48,'aa'),(1.01,2.25,'they pulled the shag')],
'm4':[(0,.79,'bath mat'),(1.26,1.69,'pulled'),(2.17,2.68,'door mat'),(3.16,3.52,'pulled'),(4.01,4.59,'welcome mat'),(5.21,6.27,'not so welcome'),(6.79,7.2,'pulled')],
'c4':[(.2,.46,'my'),(.61,1.57,'gaad'),(1.71,2.7,'these rugs'),(2.85,4.94,'they just keep getting pulled')],'m5':[(0,.56,'e'),(1.15,1.75,'they just'),(2.1,2.51,'keep'),(2.85,3.66,'getting pulled')],
'c5':[(1.2,1.72,'cheeto')],'m6':[(.14,.69,'cant'),(.99,2.09,'im watching my waist'),(2.74,3.79,'theres a lot of it')],'m7':[(0,.78,'anyway'),(1.47,2.13,'buy the dip')],
'c6':[(0,.69,'o'),(1.31,1.95,'well'),(2.26,3.77,'at least i still got this one')],'c7':[(0,1.0,'aaaa'),(1.29,2.03,'o')],'m8':[(.22,.98,'pulled'),(1.29,1.54,'e')]}
VIS={'a':('aa',1),'e':('ee',.8),'i':('ee',.9),'y':('ee',.7),'o':('oo',1),'u':('oo',.75),'w':('oo',.9),'m':('mm',1),'b':('mm',1),'p':('mm',1),'f':('ff',1),'v':('ff',1),'t':('ee',.35),'d':('ee',.35),'s':('ee',.4),'n':('ee',.3),'l':('aa',.35),'r':('oo',.45),'g':('aa',.3),'k':('aa',.3),'h':('aa',.4),'c':('ee',.4),'j':('oo',.5),' ':(None,0)}
KEYS=('aa','ee','oo','mm','ff'); _w={}
def wav(n):
    if n not in _w:
        b=subprocess.run(['ffmpeg','-v','error','-i',VO+n+'.mp3','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout; _w[n]=np.frombuffer(b,np.int16).astype(np.float32)/32768
    return _w[n]
def track(n,dt=1/120):
    a=wav(n); N=int(len(a)/SR/dt)+1; e=np.array([np.sqrt(np.mean(a[max(0,int((i*dt-.018)*SR)):int((i*dt+.018)*SR)+1]**2)) for i in range(N)]); e/=np.percentile(e,96)+1e-6; e=np.clip(e,0,1.1)**.6; W=np.zeros((N,5)); t=np.arange(N)*dt
    for s,f,txt in TEXT[n]:
        cost=[(1.7 if c in 'aeiou' else .55 if c==' ' else .8) for c in txt]; T=sum(cost); u=s
        for c,k in zip(txt,cost):
            d=(f-s)*k/T; v,x=VIS.get(c,(None,0)); 
            if v: q=np.clip(1-np.abs(t-(u+d/2))/(d*.85+.025),0,1); q=q*q*(3-2*q); j=KEYS.index(v); W[:,j]=np.maximum(W[:,j],q*x)
            u+=d
    cl=np.maximum(W[:,3],W[:,4])[:,None]; W[:,:3]*=e[:,None]*(1-.9*cl); s=W[:,:3].sum(1,keepdims=True); W[:,:3]/=np.maximum(1,s/1.15)
    k=np.hanning(9); k/=k.sum(); return np.stack([np.convolve(W[:,j],k,'same') for j in range(5)],1),e
_t={}
def mouth(vo,t,who):
    """vo: [(line,start)] ; returns viseme weights at shot time t for speaker 'c' or 'm' and loudness"""
    o=dict.fromkeys(KEYS,0.); L=0.
    for n,s in vo:
        if n[0]!=who: continue
        if n not in _t: _t[n]=track(n)
        W,e=_t[n]; i=int(round((t-s)*120+4))   # the mouth leads the sound by a hair
        if 0<=i<len(W):
            for k,x in zip(KEYS,W[i]): o[k]=max(o[k],float(x))
            L=max(L,float(e[i]))
    return o,L
