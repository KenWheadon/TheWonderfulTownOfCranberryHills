"""fin.py scene : flames and grading over the finished frames, then clip, line times and contact sheet in out/"""
import sys,os,json,subprocess,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor
S=sys.argv[1];os.makedirs('~/w/out',exist_ok=True);ED={n:(a,k) for n,a,k in json.load(open('~/w/edit.json'))};SH=json.load(open('~/w/scenes.json'))[S]
OFF=dict(s3_01=('yes',.95),s3_02=('l2',.6),s3_03=('l3',.55),s3_04=('l4',.75),s4_01=('sh1',.7),s4_02=('ck1',.5),s4_03=('ld1',.5),s4_04=('ck2',.5),s4_05=('ask',1.2),s4_06=('line',.4),s4_07=('line',2.1),s4_08=('line',3.75),s4_09=('ck3',.8),s4_10=('ck4',.4),s4_11=('what',.5),s4_12=('none',.6),s7_05=('enough',.5))
base=ED[SH[0]][0];N=sum(ED[n][1] for n in SH)
FU=open('full.txt').read().split(',');miss=[f for n in SH for f in range(ED[n][0],sum(ED[n])) if not os.path.exists(f'ex/{f:05d}.'+('json' if (f-ED[n][0])%2 and f!=sum(ED[n])-1 and n not in FU else 'exr'))]
if miss:sys.exit(f'{len(miss)} frames missing, first {miss[0]}')
def go(n):
    a,k=ED[n]
    if not all(os.path.exists(f'fr/{f:05d}.jpg') for f in range(a,a+k)):r=subprocess.run(['v/bin/python','fx.py',n],capture_output=True,text=True);print(r.stdout.strip(),r.stderr[-400:],flush=True)
with ThreadPoolExecutor(int(sys.argv[2]) if len(sys.argv)>2 else 4) as P:list(P.map(go,SH))
rng=np.random.default_rng(4);ns=[cv2.resize(cv2.GaussianBlur(rng.random((h,w)).astype(np.float32),(0,0),1),(2560,1440),interpolation=cv2.INTER_CUBIC) for h,w in((9,16),(22,40),(56,100))];nz=sum(q*(n-n.min())/(n.max()-n.min()) for q,n in zip((.55,.3,.15),ns));nz=(nz-nz.min())/(nz.max()-nz.min())
def wipe(im,t):     # his smoke closes over the picture and becomes the steam of the next scene
    u=np.clip((t-1.5)/1.9,0,1)
    if u<=0:return im
    ox,oy=int(300-t*50),int(120+t*150);Y,X=np.mgrid[0:720,0:1280].astype(np.float32);R=lambda x,y,m:cv2.remap(nz,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);a=R(X+ox,Y+oy,0);b=R(2559-(X+ox*.5),Y+oy*1.6,0);y=np.linspace(0,1,720)[:,None];m=.6*a+.4*b;A=np.clip((m+.35*y-1.05+1.75*u)/.38,0,1);A=(A*A*(3-2*A))[...,None].astype(np.float32);c=(np.array([172,182,188],np.float32)*(.80+.28*b[...,None]));return np.clip(im*(1-A)+c*A,0,255).astype(np.uint8)
out=f'out/{S}.mp4';p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','24','-i','-','-c:v','libx264','-crf','14','-preset','medium','-x264-params','bframes=0','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
for i in range(N):
    im=cv2.imread(f'fr/{base+i:05d}.jpg')
    if S=='s4' and base+i>=ED['wipe'][0]:im=wipe(im,(base+i-ED['wipe'][0])/24)
    if S in('s3','s7b') and i>=N-8:im[:]=0
    p.stdin.write(im[...,::-1].tobytes())
p.stdin.close();p.wait()
json.dump(dict(lines=[[l,round((ED[n][0]-base)/24+o,3)] for l,(n,o) in OFF.items() if n in SH]),open(f'out/{S}.json','w'))
c=4;w,h=480,270;sh=np.zeros((-(-len(SH)//c)*h,c*w,3),np.uint8)
for i,n in enumerate(SH):a,k=ED[n];sh[i//c*h:i//c*h+h,i%c*w:i%c*w+w]=cv2.resize(cv2.imread(f'fr/{a+int(k*.6):05d}.jpg'),(w,h),interpolation=cv2.INTER_AREA)
cv2.imwrite(f'out/{S}.jpg',sh,[cv2.IMWRITE_JPEG_QUALITY,88]);print(S,N,N/24,'done')
