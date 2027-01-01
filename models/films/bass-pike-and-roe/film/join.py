"""join.py NAME : checks that every picture is there, puts the words on, and makes the movie twice: the full one and a phone copy under 15 MB. Needs fr/ (fx.py) and mix.wav"""
import sys,os,json,subprocess
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
import story
ED=json.load(open('edit.json')); J=[(n,i,a+i) for n,a,k in ED for i in range(k)]; miss=[f for *_,f in J if not os.path.exists(f'fr/{f:05d}.jpg')]
if miss: sys.exit(f'{len(miss)} pictures missing, first {miss[:3]}')
os.makedirs('seq',exist_ok=True)
def one(q): n,i,f=q; story.words(Image.open(f'fr/{f:05d}.jpg').convert('RGB'),n,i/24).convert('RGB').save(f'seq/{f:05d}.png',compress_level=1)
list(ThreadPoolExecutor(4).map(one,J)); N=str(len(J)); v=['-frames:v',N,'-vf','format=yuv420p','-c:v','libx264','-preset','slow']
for o,x in((sys.argv[1]+'.mp4',['-crf','16','-c:a','aac','-b:a','256k']),(sys.argv[1]+'-phone.mp4',['-crf','21','-maxrate','5M','-bufsize','8M','-c:a','aac','-b:a','160k'])):
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i','seq/%05d.png','-i','mix.wav',*v,*x,'-movflags','+faststart','out/'+o],check=True); print(o,subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames,duration:format=size','-of','csv=p=0','out/'+o],capture_output=True,text=True).stdout)
