"""dennis_vo.py ASSETS : Dennis as a lawyer on local TV. Kokoro says the lines in his own stand-in voice (free, on this computer), then each is pushed by shout.push's method: bigger melody, brighter, some vowels held."""
import sys,os,re,json,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); src=open(H+'/shout.py').read(); exec(src[:src.index('L=dict(')])
ST=.5*k.get_voice_style('af_aoede')+.5*k.get_voice_style('af_sky'); R=2**(-3/12)      # models/voices-kokoro.json: Dennis the moth, three semitones down
#  text, speed, lift, melody, held vowels, gap before, push 0..1
L=dict(d1=[('Did you do it?',1.12,2.5,1.6,[(.70,.97,1.25)],0,.8)],
 d2=[('Can they prove it?',1.12,-1.,1.5,[(.45,.75,1.15)],0,.25)],
 d3=[('No evidence?',1.2,3.,1.7,[],0,.8),('I ate it!',1.05,4.5,1.7,[(.25,.55,1.45)],.12,1.)],
 d5=[('Nosy detective?',1.15,3.2,1.7,[(.05,.22,1.2)],0,.85)])
W=json.load(open(H+'/words.json')); G=lambda s:re.sub('[^a-z ]','',s.lower())
for n,S in L.items():
    Pp=[np.zeros(int(.05*SR))]; at=.05; T=[]
    for txt,sp_,li,wi,ho,gap,pu in S:
        v,_=k.create(txt,voice=ST,speed=sp_/R,lang='en-us'); v=np.asarray(v).squeeze(); v=np.interp(np.arange(int(len(v)/R))*R,np.arange(len(v)),v); on=np.where(abs(v)>.012)[0]; v=v[on[0]:on[-1]+1]
        y=push(v,li,wi,ho)
        on=np.where(abs(y)>.03)[0]; y=y[on[0]:on[-1]+1]
        if pu<.5:   # the whisper: mostly breath
            from scipy.signal import butter,sosfilt
            e=np.sqrt(np.convolve(y*y,np.ones(360)/360,'same')); nz=np.random.default_rng(1).normal(size=len(y)); nz=sosfilt(butter(2,[900,7000],'band',fs=SR,output='sos'),nz); y=.80*y+.32*nz*e
        r=int(.012*SR); y[:r]*=np.linspace(0,1,r); y[-r*3:]*=np.linspace(1,0,r*3)
        Pp+=[np.zeros(int(gap*SR)),y]; at+=gap; T.append([round(at,2),round(at+len(y)/SR,2),G(txt)]); at+=len(y)/SR
    y=np.concatenate(Pp+[np.zeros(int(.1*SR))]); y=y/abs(y).max()*.85
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-q:a','2',f'{H}/../vo/{n}.mp3'],input=y.astype('<f4').tobytes(),check=True); W[n]=T; print(n,round(len(y)/SR,2),T)
json.dump(W,open(H+'/words.json','w'))
