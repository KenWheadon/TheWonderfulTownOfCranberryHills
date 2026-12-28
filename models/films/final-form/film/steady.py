# steady.py in.mp4 out.mp4 : evens out sharpness that alternates between rendered and made frames; leaves cuts alone. also brings all clips to one encode
import sys,cv2,subprocess,numpy as np
cv2.setNumThreads(1);i,o=sys.argv[1:3]
def frames():
    c=cv2.VideoCapture(i)
    while 1:
        ok,a=c.read()
        if not ok:return
        yield a
v=np.log(np.array([cv2.Laplacian(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32),cv2.CV_32F).std() for a in frames()])+1e-3);n=len(v);g=np.ones(n)
for k in range(1,n-1):
    if abs(v[k]-v[k-1])<.25 and abs(v[k+1]-v[k])<.25:g[k]=np.exp(.5*((v[k-1]+v[k+1])/2-v[k]))
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1280x720','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','fast','-crf','15','-bf','0','-threads','1','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],stdin=subprocess.PIPE)
for k,a in enumerate(frames()):
    if abs(g[k]-1)>.004:
        f=a.astype(np.float32);b=cv2.GaussianBlur(f,(0,0),.9);a=np.clip(b+(f-b)*g[k]**1.0+.5,0,255).astype(np.uint8)
    p.stdin.write(a.tobytes())
p.stdin.close();p.wait();print(o,n,'frames')
