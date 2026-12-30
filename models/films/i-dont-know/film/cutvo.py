"""cutvo.py MASTER.mp3 : cuts Shrimp Detective's lines out of the one ElevenLabs recording (vo/master), tidies them and writes vo/s_*.mp3 and their times in words.json. The times are in voices.py (CUTS)."""
import sys,json,os,re,subprocess,numpy as np
from voices import CUTS,clean
H=os.path.dirname(os.path.abspath(__file__)); SR=44100; J=json.load(open(H+'/words.json')) if os.path.exists(H+'/words.json') else {}
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float); print('master',len(m)/SR)
e=np.sqrt(np.convolve(m**2,np.ones(882)/882,'same')); th=.018*e.max(); K=list(CUTS); q=np.convolve(m**2,np.ones(3000)/3000,'same'); low=lambda a,b:(int(a*SR)+int(np.argmin(q[int(a*SR):int(b*SR)])))/SR; mid=[0]+[low(CUTS[b][1]-.42,CUTS[b][1]-.02) for b in K[1:]]+[len(m)/SR]      # the quietest place before every line
for i,n in enumerate(K):
    tx=CUTS[n][0]; lo,hi=int(mid[i]*SR),int(mid[i+1]*SR); on=np.where(e[lo:hi]>.07*e[lo:hi].max())[0]; G=np.where(np.diff(on)>int(.16*SR))[0] if '...' not in tx else []; B=np.split(on,np.asarray(G,int)+1); on=max(B,key=len); a=max(lo,lo+on[0]-int(.03*SR)); b=min(hi,lo+on[-1]+int(.09*SR)); x=m[a:b].copy(); k=int(.012*SR); x[:k]*=np.linspace(0,1,k); k=int(.05*SR); x[-k:]*=np.linspace(1,0,k); x*=.85/abs(x).max()
    y=np.sqrt(np.convolve(x**2,np.ones(882)/882,'same')); L=y>.05*y.max(); runs=[]; j=0          # stretches of voice, for the lips
    parts=[p for p in re.split(r'\.\.\. ?',tx) if clean(p)]
    I=np.where(L)[0]; gaps=np.where(np.diff(I)>int(.12*SR))[0]; runs=[(I[p]/SR,I[q]/SR) for p,q in zip(np.r_[0,gaps+1],np.r_[gaps,len(I)-1])]
    if len(runs)!=len(parts): runs=[(I[0]/SR,I[-1]/SR)]; parts=[tx]
    J[n]=[[round(float(p),3),round(float(q),3),clean(w)] for (p,q),w in zip(runs,parts)]; subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','192k',f'{H}/../vo/{n}.mp3'],input=x.astype('<f4').tobytes(),check=True); print(n,round(a/SR,2),round(b/SR,2),'was',CUTS[n][1:],J[n])
json.dump(J,open(H+'/words.json','w'))
