from human import *
import math
import json,soundfile as sf
FPS=24;LN=json.load(open('~/w/tts/lines.json'))
ss=lambda a,b,t:(lambda u:u*u*(3-2*u))(max(0,min(1,(t-a)/(b-a))))
# ---- lip sync: phonemes spread over the recorded line, scaled by its loudness
VIS={'aa_02':'aɑæʌɐɒ','ow_08':'oɔʊə','w_uw_07':'uwʃʒɹɚɜ','ey_eh_uh_04':'eɛ','y_iy_ih_ix_06':'iɪjstzdnlɡkθð'}
def track(k):
    a,sr=sf.read(f'~/w/tts/{k}.wav');n=int(len(a)/sr*FPS)+2;env=np.array([np.sqrt((a[max(0,int((i-.5)/FPS*sr)):int((i+.5)/FPS*sr)+1]**2).mean()) if i/FPS*sr<len(a) else 0 for i in range(n)]);env=np.clip(env/(env.max()*.55),0,1)
    seq=[]
    for c in LN[k]['ph']:
        if c in 'ˈˌ':continue
        if c=='ː':
            if seq:seq[-1][1]+=.7
            continue
        w=2.6 if c in '.,!?' else .25 if c==' ' else 1.5 if c in 'aɑæʌɐɒoɔʊəuɚɜeɛiɪ' else .9
        seq.append([c,w])
    tot=sum(w for _,w in seq);o={v:np.zeros(n) for v in list(VIS)+['mbp']};x=0
    for c,w in seq:
        t0,t1=x/tot*n,(x+w)/tot*n;x+=w
        v='mbp' if c in 'mbpfv' else next((v for v in VIS if c in VIS[v]),None)
        if v:
            cen=(t0+t1)/2;wd=max((t1-t0)*.6,.9);o[v]+=np.exp(-((np.arange(n)-cen)/wd)**2)
    out=[]
    for i in range(n):
        d={v:float(min(1,o[v][i])*(.25+.75*env[i])*.9) for v in VIS};m=float(min(1,o['mbp'][i]))
        d={v:x*(1-.85*m) for v,x in d.items()};d['jawOpen']=.22*float(env[i])*(1-m);d['mouthPressLeft']=d['mouthPressRight']=.35*m;out.append(d)
    return out
TR={k:track(k) for k in LN}
def talk(k,t):
    i=t*FPS;tr=TR[k];return dict(tr[int(i)]) if 0<=i<len(tr)-1 else {}
def blink(t,seed=0,every=3.1):
    u=(t+seed)%every;return max(0,1-abs(u-.1)/.09) if u<.22 else 0
def mix(*ds):
    o={}
    for d in ds:
        for k,v in d.items():
            for q in([k+'Left',k+'Right'] if k in('browDown','eyeBlink','eyeSquint','eyeWide','mouthFrown','mouthPress','cheekSquint','mouthSmile','browOuterUp') else [k]):o[q]=o.get(q,0)+v
    return o
