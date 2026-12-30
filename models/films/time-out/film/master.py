"""master.py : what every song mix ends with: voices made clear, the words on top, one loudness (-14 LUFS), and a table of how far the words stand above everything else."""
import re, subprocess, sys, numpy as np
from sound import *
bus=lambda:np.zeros((N,2)); X=lambda d:np.arange(int(d*SR))/SR; hz=lambda m:440*2**((np.asarray(m)-69)/12)
def presence(v): f=np.fft.rfftfreq(len(v),1/SR); return np.fft.irfft(np.fft.rfft(v)*10**(np.interp(f,(0,90,140,300,1800,2600,5200,9000,16000),(-40,-14,0,0,1,6,9,6,2))/20),len(v))
def singer(k): from scipy.signal import resample_poly; return resample_poly(np.load(H+f'/../out/{k}_song.npy').astype(float),147,80)      # 24000 to 44100
def squash(v,th=.10,r=.45): e=np.sqrt(np.convolve(v**2,np.ones(900)/900,'same'))+1e-6; return v*np.minimum(1,(th/e)**r)
def each(b,f): return np.stack([f(b[:,k]) for k in(0,1)],1)
def dull(b,f): return each(b,lambda a:filt(a,20,f))
def env(b,w): e=np.abs(b).sum(1); return np.convolve(e,np.ones(w)/w,'same')
def loudness(p): r=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; r=r[r.rindex('Summary'):]; return float(re.search(r'I:\s+(-?[\d.]+)',r)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',r)[1])
def master(path,band,vox,kb=.55,quiet=()):
    """band: the music (N,2). vox: the singers. fx, mu, vo, loud: from sound.py. quiet: (second, second) where there must be nothing at all but what is in vo"""
    sung=np.clip(env(vox,5000)/.10,0,1)[:,None]; talk=np.convolve(np.clip(env(vo,3000)/.03,0,1),np.ones(3500)/3500,'same')[:,None]
    big=band*.88*(1-.50*sung); lo=dull(big,1700); big=lo+(big-lo)*(1-kb*sung); vx=room(vox,.55,.12)*1.10; f=room(fx,.4,.16)*.85*(1-.45*talk); m=room(mu,.3,.1)*.8*(1-.5*talk); v=room(vo,.35,.09)*1.45
    rest=big*(1-.55*talk)+f+m; g=np.ones(N)
    for a,b in quiet: i,j=int(a*SR),int(b*SR); w=int(.05*SR); g[i:j]=0; g[i-w:i]=np.linspace(1,0,w)
    g=g[:,None]; out=(rest+vx)*g+v
    e=np.sqrt(np.convolve((out**2).sum(1),np.ones(2200)/2200,'same'))+1e-6; out*=np.minimum(1,(.32/e))[:,None]**.5; out=np.tanh(out*1.05); out[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))[:,None]; raw=out.astype(np.float32).tobytes(); gain=0.
    for _ in range(6):
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',f'volume={gain}dB,alimiter=limit=0.84:attack=4:release=60:level=false','-ar','48000',path],input=raw,check=True); L,P=loudness(path); print('loudness',L,'peak',P,'gain',round(gain,2))
        if abs(L+14)<.15: break
        gain+=-14-L
    pres=lambda a:each(a,lambda x:filt(x,400,5000)); dB=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-6); vv=pres(vx+v); rr=pres(rest*g)
    for s in SHOTS:
        i,j=int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR); on=np.abs(vv[i:j]).sum(1)>.03; print(s['id'],s['name'],'words over the rest %.0f dB'%(dB(vv[i:j][on])-dB(rr[i:j][on])) if on.sum()>3000 else '')
