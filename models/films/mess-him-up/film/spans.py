"""spans.py : where there is voice in every recording, from the loudness"""
import subprocess,glob,os,numpy as np
for f in sorted(glob.glob('vo/*.mp3')):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); h=160; e=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a)-h,h)]); e=np.convolve(e,np.ones(3)/3,'same'); on=e>max(.012,e.max()*.07); S=[]; s=None
    for i,x in enumerate(list(on)+[False]*16):
        if x: s=i if s is None else s; last=i
        elif s is not None and i-last>=12: S.append((round(s/100,2),round(last/100+.01,2))); s=None
    print(os.path.basename(f)[:-4],round(len(a)/16000,2),round(float(e.max()),2),S)
