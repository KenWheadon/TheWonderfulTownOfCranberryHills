"""hear.py SOUND.wav : two speech recognisers listen to the finished mix, shot by shot"""
import sys,subprocess,numpy as np, bpy
from songcheck import E,hear
from shots import SHOTS,START
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
ids=sys.argv[2:]
for s in SHOTS:
    if s.get('vo') and (not ids or s['id'] in ids): a,b=START[s['id']]-.1,START[s['id']]+s['s']+.25; x=v[max(0,int(a*16000)):int(b*16000)]; print(s['id'],*(f'| {hear(r,x)}' for r in E.values()),flush=True)
