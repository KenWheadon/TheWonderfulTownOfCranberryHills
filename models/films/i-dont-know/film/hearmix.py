"""hearmix.py [FILE] a-b ... : two speech recognisers listen to the finished sound (out/mix.wav, or a film) between these beats of the song, or between seconds with an s in front"""
import sys,os,subprocess,numpy as np; L=sys.argv[1:]; H=os.path.dirname(os.path.abspath(__file__)); F=L.pop(0) if L and os.path.exists(L[0]) else H+'/../out/mix.wav'
from songcheck import E,hear,at
import bpy; from shots import SONG0
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F,'-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
for q in L:
    a,b=map(float,q.strip('s').split('-')); a,b=(a,b) if q[0]=='s' else (SONG0+at(a)-.1,SONG0+at(b)); print(q,'|',' | '.join(hear(r,v[int(a*16000):int(b*16000)]) for r in E.values()),flush=True)
