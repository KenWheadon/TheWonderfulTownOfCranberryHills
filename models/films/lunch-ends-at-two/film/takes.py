"""takes.py: records the final takes, polishes them, and makes the cuckoo. Writes vo/NAME.mp3, each as long as words.json says, so the lips still fit"""
import os,sys,numpy as np,soundfile as sf,scipy.signal as ss; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import record as R, voice as V
from hear import SAY
SR=44100; SAYIT=dict(n4="Then I'll have the soup!",n5='Nobody move!',n6='I said, nobody move!')
def save(n,a):
    import subprocess; subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-q:a','1',f'{H}/../vo/{n}.mp3'],input=np.asarray(a,'<f4').tobytes(),check=True)
def pipe(notes,air=.05,seed=5):
    """a cuckoo clock: two little organ pipes and a puff of air. No voice, so no words. notes = (start, length, Hz, loudness)"""
    r=np.random.default_rng(seed); n=int((max(a+d for a,d,*_ in notes)+.35)*SR); o=np.zeros(n)
    for a,d,f,g in notes:
        t=np.arange(int(d*SR))/SR; e=np.minimum(1,t/.022)*np.minimum(1,(d-t)/.055).clip(0); p=2*np.pi*f*np.cumsum(1-.012*np.exp(-t*60))/SR; b,c=ss.butter(2,[f*.8/(SR/2),f*2.4/(SR/2)],'band'); w=ss.lfilter(b,c,r.normal(size=len(t)))
        x=e*(np.sin(p)+.07*np.sin(2*p)+.05*np.sin(3*p)+air*w*(1+3*np.exp(-t*45))); i=int(a*SR); o[i:i+len(x)]+=g*x
    ir=r.normal(size=int(.35*SR))*np.exp(-np.arange(int(.35*SR))/SR*16); b,c=ss.butter(2,3500/(SR/2)); ir=ss.lfilter(b,c,ir); ir/=np.sqrt((ir**2).sum()); return o+.12*np.convolve(o,ir)[:n]
if __name__=='__main__':
    D=H+'/../vo/'; os.makedirs(D,exist_ok=True)
    HI,LO=988.,784.                                    # a falling third, like a real clock
    B=dict(c1=pipe([(.02,.15,HI,1.),(.18,.24,LO,1.),(.61,.15,HI,1.),(.77,.26,LO,1.)]),c2=pipe([(.05,.24,HI*.94,1.),(.31,.40,LO*.94,1.),(.93,.24,HI*.94,.9),(1.19,.42,LO*.94,.9)]),c3=pipe([(.03,.15,HI*.84,1.),(.19,.36,LO*.82,1.)],air=.09))
    for n,a in B.items(): save(n,a/np.abs(a).max()*.5)
    C=R.TRUCKER
    for n in [k for k in SAY if k[0]!='c']:
        a=R.line(n,R.VOICE[n[0]] or C['voice'],-1. if n[0]!='p' else 1.,SAYIT.get(n)); a=V.polish(a,24000,n[0]); a=ss.resample_poly(a,147,80); save(n,a/max(1,np.abs(a).max()/.95))
