"""hearlines.py [names] : two speech recognisers listen to each line on its own"""
import sys,os,glob,subprocess,numpy as np
from songcheck import E,hear
H=os.path.dirname(os.path.abspath(__file__))
for f in sorted(glob.glob(H+'/../vo/*.mp3')):
    n=os.path.basename(f)[:-4]
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); print(n,*(f'| {hear(r,x)}' for r in E.values()),flush=True)
