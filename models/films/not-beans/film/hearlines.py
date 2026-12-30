"""hearlines.py : the two recognisers listen to every recorded line by itself"""
import sys,glob,os,subprocess,numpy as np
from ears import E,hear
part=int(sys.argv[1]) if len(sys.argv)>1 else 0; L=sorted(glob.glob('../vo/'+os.environ.get('G','*')+'.mp3'))
for f in L[part::int(sys.argv[2]) if len(sys.argv)>2 else 1]:
    v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); print(os.path.basename(f)[:-4],f'{len(v)/16000:.2f}',*(f'| {hear(r,v)}' for r in E.values()),flush=True)
