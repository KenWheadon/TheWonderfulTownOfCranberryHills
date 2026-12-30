"""say_ads.py ASSETS : records the lines of this commercial (LINES.json beside it) with Kokoro, pushed like a TV ad by shout.push"""
import sys,os,re,json,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); src=open(H+'/shout.py').read(); exec(src[:src.index('L=dict(')])
J=json.load(open(H+'/lines.json')); G=lambda s:re.sub('[^a-z ]','',s.lower()); W={}
for n,l in J.items():
    vs=l['voice']; st=sum(w*k.get_voice_style(v) for v,w in vs.items()); R=2**(l.get('pitch',0)/12); Pp=[np.zeros(int(.05*SR))]; at=.05; T=[]
    for s in l['say']:
        v,_=k.create(s['text'],voice=st,speed=s.get('speed',1.)/R,lang='en-us'); v=np.asarray(v).squeeze(); v=np.interp(np.arange(int(len(v)/R))*R,np.arange(len(v)),v); on=np.where(abs(v)>.012)[0]; v=v[on[0]:on[-1]+1]
        y=push(v,s['lift'],s.get('wide',1.5),s.get('hold',[])) if 'lift' in s else v/np.sqrt((v[abs(v)>.02*abs(v).max()]**2).mean())*.3
        on=np.where(abs(y)>.02*abs(y).max())[0]; y=y[on[0]:on[-1]+1]; r=int(.012*SR); y[:r]*=np.linspace(0,1,r); y[-r*3:]*=np.linspace(1,0,r*3); gap=s.get('gap',0)
        Pp+=[np.zeros(int(gap*SR)),y]; at+=gap; T.append([round(at,2),round(at+len(y)/SR,2),G(s['text'])]); at+=len(y)/SR
    y=np.concatenate(Pp+[np.zeros(int(.1*SR))]); y=y/abs(y).max()*.85
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-q:a','2',f'{H}/../vo/{n}.mp3'],input=y.astype('<f4').tobytes(),check=True); W[n]=T; print(n,round(len(y)/SR,2),T)
W={**json.load(open(H+'/words.json')),**W}
json.dump(W,open(H+'/words.json','w'))
