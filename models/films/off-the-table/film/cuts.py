"""cuts.py : lines cut out of older recordings, or put together from two of them.  Nothing here is a new recording."""
import subprocess,json,numpy as np,os
W=os.path.expanduser('~/w/'); SR=44100
ld=lambda n:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{W}vo/{n}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
def fade(a,i=.006,o=.02): a=a.copy(); n,m=int(i*SR),int(o*SR); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def cut(n,a,b): x=ld(n); return x[int(a*SR):int(b*SR)]
def join(a,b,x=.014): k=int(x*SR); u=np.linspace(0,1,k); return np.concatenate([a[:-k],a[-k:]*np.cos(u*np.pi/2)+b[:k]*np.sin(u*np.pi/2),b[k:]])
def save(n,a,words): subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-q:a','2',f'{W}vo/{n}.mp3'],input=np.concatenate([a,np.zeros(int(.06*SR))]).astype('<f4').tobytes(),check=True); J=json.load(open(W+'film/words.json')); J[n]=words; json.dump(J,open(W+'film/words.json','w'))
if __name__=='__main__':
    save('m2o',fade(cut('m2',.40,1.06)*2.2),[[.05,.60,'ooh']])
    save('m5a',fade(cut('m5',1.0,4.95)*2.6),[[.05,1.0,'waaah'],[1.2,2.0,'haa'],[2.2,3.7,'waaah']])
    save('m5b',fade(cut('m5',5.9,8.9)*2.6),[[.05,.9,'waaah'],[1.,1.9,'haa'],[2.0,2.9,'waaah']])
    save('zl',fade(join(cut('z4',0,.655),cut('z19',.485,1.0)*1.5)),[[.05,.40,'thats'],[.42,.64,'my'],[.67,1.05,'lamp']])
    save('zh',fade(join(cut('z19',0,.485)*1.5,cut('z4',.655,1.20))),[[.05,.26,'wheres'],[.30,.47,'my'],[.50,.95,'house']])
