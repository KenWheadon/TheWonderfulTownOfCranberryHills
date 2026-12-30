"""voice.py: the same polish for every spoken line: less mud, more consonants, even loudness"""
import numpy as np
PTS=dict(n=[(60,-30),(85,-6),(120,0),(220,-1),(320,-3.5),(500,-1),(1000,0),(2000,2),(3200,4.5),(5000,4),(8000,3),(12000,0)],
 d=[(90,-30),(130,-6),(180,0),(280,-2),(400,-2.5),(700,0),(1500,1),(2500,2.5),(3500,3.5),(5000,2.5),(8000,1.5),(12000,0)])
PTS['p']=PTS['n']
def eq(a,sr,pts): f=np.fft.rfftfreq(len(a),1/sr); hz,db=zip(*pts); return np.fft.irfft(np.fft.rfft(a)*10**(np.interp(np.log(np.maximum(f,20)),np.log(hz),db)/20),len(a))
def env(a,sr,att,rel):
    """a level follower, in steps of one millisecond"""
    k=int(sr/1000); n=len(a)//k+1; p=np.pad(a,(0,n*k-len(a))).reshape(n,k); r=np.sqrt((p**2).mean(1)+1e-12); o=np.empty(n); y=0.; ca,cr=np.exp(-1/att),np.exp(-1/rel)
    for i,x in enumerate(r): c=ca if x>y else cr; y=c*y+(1-c)*x; o[i]=y
    return np.interp(np.arange(len(a))/k,np.arange(n)+.5,o)
def level(a): return np.sqrt(np.mean(a[abs(a)>.1*abs(a).max()]**2))
def polish(a,sr,who):
    a=eq(a,sr,PTS[who]); a=a/level(a)*.12; e=env(a,sr,4,70); db=20*np.log10(e/.10+1e-6); g=np.where(db>0,-db*(1-1/3.5),np.where((db<0)&(db>-22),-db*.32,0))     # loud parts down, soft consonants up
    g=np.where(db<=-22,np.interp(db,[-45,-22],[0,22*.32]),g); a=a*10**(g/20); return a/level(a)*.12
