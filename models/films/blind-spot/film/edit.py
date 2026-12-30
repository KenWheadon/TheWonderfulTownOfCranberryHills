"""Blind Spot: joins the pictures. edit.py [W] -> cut/%05d.jpg and preview.mp4. The eye's own view gets a round edge; black where he eats it and where the carpet lands."""
import json,os,sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D='~/w/';W=int(sys.argv[1]) if len(sys.argv)>1 else 854;ED=json.load(open(D+'edit.json'))['ed'];os.makedirs(D+'cut',exist_ok=True)
EYE={'shoes','eat','pov1','pov2','pov3','pov4'};TITLE=70
F='/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf'
def edge(w,h):
    y,x=np.mgrid[0:h,0:w];r=np.hypot((x-w/2)/(w*.575),(y-h/2)/(h*.68));v=np.clip((1.02-r)/.16,0,1);v=v*v*(3-2*v);s=1-.28*np.clip(r-.45,0,1)**1.5;return (v*s)[...,None]
def title(w,h):
    im=Image.new('RGB',(w,h),(14,15,17));d=ImageDraw.Draw(im);k=h/720
    d.text((w/2,h*.44),'BLIND SPOT',font=ImageFont.truetype(F%'Bold',int(92*k)),fill=(236,230,216),anchor='mm');d.text((w/2,h*.575),'He has one.',font=ImageFont.truetype(F%'Regular',int(42*k)),fill=(214,52,44),anchor='mm');return im
n=0;E=None;miss=[]
for name,a,k in ED:
    for i in range(k):
        p=f'{D}out/{name}/{i:04d}.jpg'
        if not os.path.exists(p):miss.append((name,i));n+=1;continue
        im=Image.open(p).convert('RGB')
        if name in EYE:
            q=np.asarray(im,dtype=np.float32);h,w=q.shape[:2]
            if E is None or E.shape[:2]!=(h,w):E=edge(w,h)
            q=q*E*np.array([1.02,1.0,.965],dtype=np.float32)
            if name=='eat':q=q*float(np.clip((2.25-i/24)/.10,0,1))
            if name=='pov4' and i>=54:q=q*0                  # the carpet is over the eye
            im=Image.fromarray(np.clip(q,0,255).astype(np.uint8))
        im.save(f'{D}cut/{n:05d}.jpg',quality=95);n+=1
print('pictures',n,'missing',len(miss),miss[:5])
w,h=W,W*9//16//2*2;t=title(w,h)
for i in range(TITLE):Image.eval(t,lambda v,f=min(1,(i+1)/6)*min(1,(TITLE-i)/8):int(v*f)).save(f'{D}cut/{n:05d}.jpg',quality=95);n+=1
if not miss:
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',D+'cut/%05d.jpg','-i',D+'mix.wav','-c:v','libx264','-preset','slow','-crf','24','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',D+'preview.mp4'],check=True)
