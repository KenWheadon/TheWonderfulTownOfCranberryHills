"""Finishing on the rendered picture: a soft glow for the underground shots, and the sky going dark."""
import numpy as np
from PIL import Image,ImageFilter
from motion import curve
def grade(im,shot,t):
    if 'dim' in shot:
        k=curve(shot['dim'],t)
        if k<.999: a=np.asarray(im,np.float32); w,h=im.size; y,x=np.mgrid[0:h,0:w]; v=1-(1-k)*(.55+.75*(((x/w-.5)/.62)**2+((y/h-.55)/.62)**2)); im=Image.fromarray(np.clip(a*np.clip(v,.06,1)[...,None]*[1-.10*(1-k),1-.03*(1-k),1+.10*(1-k)],0,255).astype(np.uint8))
    if shot.get('set')!='chamber' : return im
    w,h=im.size; q=im.resize((w//4,h//4),Image.BILINEAR); a=np.asarray(q,np.float32); m=np.clip((a.max(-1)-205)/45,0,1)[...,None]; b=Image.fromarray((a*m).astype(np.uint8)); g=sum(np.asarray(b.filter(ImageFilter.GaussianBlur(r*w/768)),np.float32)*k for r,k in((2,.45),(7,.55))); g=Image.fromarray(np.clip(g*[1.,.62,.28] if shot['id'] not in('S14',) else g*[1.,.75,.4],0,255).astype(np.uint8)).resize((w,h),Image.BICUBIC); A,B=np.asarray(im,np.float32),np.asarray(g,np.float32); return Image.fromarray(np.clip(255-(255-A)*(255-B)/255,0,255).astype(np.uint8))
