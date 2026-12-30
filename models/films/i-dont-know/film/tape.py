"""tape.py : what a shot with mono='03:12:07' looks like: the station's own camera, in black and white, with the time on it"""
from PIL import Image,ImageDraw,ImageFont,ImageOps; import numpy as np
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',22)
def tape(im,s,t):
    if not s.get('mono'): return im
    W,H=im.size; a=np.asarray(im.convert('L'),float)/255; a=np.clip((a-.06)*1.12,0,1)**.95; r=np.random.default_rng(int(t*24)); a+=r.normal(0,.035,a.shape); a[::3]*=.86; y,x=np.mgrid[-1:1:H*1j,-1:1:W*1j]; a*=1-.30*(x*x+y*y)/2; b=(t*.23+.2)%1.3*H; k=np.exp(-((np.arange(H)-b)/14)**2)[:,None]; a+=.10*k
    if t<.17: a=np.roll(a,int(26*np.sin(t*60)),1); a+=r.normal(0,.12,a.shape)
    o=Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).convert('RGB'); h,m,c=map(int,s['mono'].split(':')); c+=int(t); d=ImageDraw.Draw(o); [d.text(p,q,font=F,fill='white',anchor=n,stroke_width=2,stroke_fill='black') for p,q,n in(((24,20),'CAM 2','la'),((W-24,20),f'{h:02d}:{m:02d}:{c:02d}','ra'))]; return o
