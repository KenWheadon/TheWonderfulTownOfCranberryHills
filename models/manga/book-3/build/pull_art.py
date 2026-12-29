"""pull_art.py DIR [cover] : with "cover" it cuts the cover's figures cv_s, cv_f and cv_w out into ../cover/art/. Without it, it takes welcome and dive, inked, from a render folder (~/w/rough15 or ~/w/art15) into ../print-art/, with the mask that pages.py needs"""
import sys,os,json,numpy as np
from PIL import Image
D=os.path.expanduser(sys.argv[1])+'/'; O=os.path.dirname(os.path.abspath(__file__))+'/../print-art/'; os.makedirs(O,exist_ok=True); 
if 'cover' in sys.argv:
    import cv2
    for q in('s','f','w'):
        im=Image.open(f'{D}cv_{q}.png').convert('RGB'); m=(np.load(f'{D}cv_{q}.npz')['oi'].astype(int)>0).astype(np.uint8)*255; m=cv2.resize(m,im.size,interpolation=cv2.INTER_LINEAR); r=max(1,round(im.width/900)); m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)); a=Image.fromarray(m); im.putalpha(a); im=im.crop(a.getbbox()); im.save(O+'../cover/art/'+dict(s='shrimp',f='finley',w='salandra')[q]+'.png',optimize=True); print(q,im.size)
    sys.exit()
PX=dict(welcome=(2138,2170),dive=(2138,3075))
for q,s in PX.items():
    oi=np.load(D+q+'.npz')['oi'].astype(int); m=np.where(oi>0,128,0).astype(np.uint8)
    # lines are drawn over the edge of a figure, so the mask is a little wider than the figure
    im=Image.open(D+q+'.png').convert('RGB').resize(s,Image.LANCZOS); im.save(O+q+'.png',dpi=(300,300),optimize=True); Image.fromarray(m).resize(s,Image.BILINEAR).point(lambda v:128 if v>40 else 0).save(O+q+'_who.png',optimize=True); print(q)
