"""cutvo.py : cuts the long takes in vo/raw into lines, evens them out, writes words.json. Lines: name=(take,start,end,[(word,start,end)...])"""
import json,subprocess,os,sys,numpy as np
W='~/w/'; SR=44100
L=dict(p1=('P3',.02,2.93,[('sandwich',.08,1.75),('today',1.92,2.24),('only',2.36,2.84)]),
 p2=('P1',3.28,4.65,[('woo',3.34,3.72),('hoo',3.74,4.08),('hoo',4.12,4.52)]),
 p3=('P3',5.50,6.31,[('bread',5.56,6.21)]),p4=('P2',5.47,6.27,[('bread',5.53,6.16)]),
 p5=('P1',7.92,9.00,[('mustard',7.98,8.92)]),
 p6=('P1',9.55,10.76,[('ohh',9.61,10.62)]),p7=('P1',10.91,12.38,[('im',10.97,11.22),('the',11.30,11.42),('ham',11.52,12.24)]),
 p8=('P1',12.94,14.10,[('mmnngh',12.99,14.05)]),p9=('P1',14.20,14.85,[('mngh',14.26,14.77)]),
p10=('P2',14.33,15.45,[('one',14.40,14.72),('sandwich',14.80,15.36)]),p11=('P2',15.55,16.55,[('two',15.62,15.92),('me',16.02,16.43)]),
 v1=('V2',3.00,4.24,[('im',.0+3.05,3.27),('vegetarian',3.30,4.10)]),d1=('D1',4.94,6.02,[('wheres',4.99,5.24),('the',5.30,5.40),('meat',5.48,5.86)]))
out={}
if os.path.exists(W+'film/words.json'): out=json.load(open(W+'film/words.json'))
def rd(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
for n,(tk,a,b,w) in L.items():
    p=f'{W}vo/raw/{tk}.mp3'
    if not os.path.exists(p): print(n,'take missing'); continue
    x=rd(p)[int(a*SR):int(b*SR)].copy(); k=int(.012*SR); m=int(.04*SR); x[:k]*=np.linspace(0,1,k); x[-m:]*=np.linspace(1,0,m); r=np.sqrt((x[abs(x)>.02]**2).mean()) if (abs(x)>.02).any() else np.sqrt((x**2).mean())*2; g=.17/r; x=np.tanh(x*g*1.1)/1.1
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-q:a','1',f'{W}vo/{n}.mp3'],input=x.astype(np.float32).tobytes(),check=True); out[n]=[[round(s-a,2),round(e-a,2),t] for t,s,e in w]; print(n,round(b-a,2),'gain %.2f'%g)
json.dump(out,open(W+'film/words.json','w'))
