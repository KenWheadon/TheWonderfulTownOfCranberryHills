"""clearer.py: a little more P in pastrami, and a breath before it, so a phone can say it"""
import subprocess,numpy as np
SR=44100
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def g(a,K): return a*np.interp(np.arange(len(a))/SR,[k for k,_ in K],[v for _,v in K])
def save(n,a): subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','192k',f'vo/{n}.mp3'],input=(np.clip(a,-1,1)).astype(np.float32).tobytes(),check=True)
R='vo/raw/'
save('s2',g(load(R+'s2.mp3'),[(0,1),(.055,1),(.065,3.2),(.095,3.),(.115,1),(9,1)]))
a=load(R+'s4.mp3'); i=int(.36*SR); a=np.concatenate([a[:i]*np.interp(np.arange(i),[i-1500,i],[1,0]),np.zeros(int(.10*SR)),a[i:]]); save('s4',g(a,[(0,1),(.47,1),(.482,3.2),(.515,2.6),(.54,1.45),(.62,1.5),(1.2,1.6)]))
save('s5',g(load(R+'s5.mp3'),[(0,1),(1.50,1),(1.515,2.6),(1.55,2.2),(1.58,1.15),(9,1.15)]))
