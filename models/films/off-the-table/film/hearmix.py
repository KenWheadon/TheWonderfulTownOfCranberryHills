"""hearmix.py MIX [phone] : two recognisers listen to every line inside the finished mix, plain or as a phone's small speaker in a noisy room, and to everything between the lines"""
import bpy,sys,re,numpy as np,subprocess
from voices import L,OLD,W,ears,said,load16
from shots import SHOTS,START
m=load16(sys.argv[1]); ph='phone' in sys.argv; n_=lambda s:re.sub('[^a-z ]','',s.lower().replace('mister','mr')).split()
if ph: X=np.fft.rfft(m); q=np.fft.rfftfreq(len(m),1/16000); m=np.fft.irfft(X*(q>350)*(q<6500),len(m)); m=m+np.random.default_rng(1).normal(size=len(m))*.012
R=ears(1); T_={k:v[1] for k,v in L.items()}|OLD|dict(pe='Business is',pg='good'); last=0.
def go(a,b): return ' || '.join(said(r,m[int(max(0,a)*16000):int(b*16000)]) for r in R.values())
for s in SHOTS:
    for n,t in s.get('vo',[]):
        if n[:2]=='m5': continue          # crying
        g=START[s['id']]+t; d=len(load16(f'{W}vo/{n}.mp3'))/16000
        if not ph and g-last>.7: print('   between %.1f %.1f |'%(last,g),go(last+.05,g-.05),flush=True)
        h=go(g-.12,g+d+.12); last=g+d; print('ok ' if all(n_(x)==n_(T_[n]) for x in h.split(' || ')) else '?? ',s['id'],n,'|',T_[n],'|',h,flush=True)
if not ph: print('   end |',go(last+.1,len(m)/16000))
