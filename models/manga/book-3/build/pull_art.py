"""pull_art.py DIR : takes welcome and husband, inked, from a render folder (~/w/rough15 or ~/w/art15) into ../print-art/, with the mask that pages.py needs"""
import sys,os,json,numpy as np
from PIL import Image
D=os.path.expanduser(sys.argv[1])+'/'; O=os.path.dirname(os.path.abspath(__file__))+'/../print-art/'; os.makedirs(O,exist_ok=True); PX=dict(welcome=(2138,2170),husband=(2138,3075))
for q,s in PX.items():
    oi=np.load(D+q+'.npz')['oi'].astype(int); m=np.where(oi>0,128,0).astype(np.uint8)
    # lines are drawn over the edge of a figure, so the mask is a little wider than the figure
    im=Image.open(D+q+'.png').convert('RGB').resize(s,Image.LANCZOS); im.save(O+q+'.png',dpi=(300,300),optimize=True); Image.fromarray(m).resize(s,Image.BILINEAR).point(lambda v:128 if v>40 else 0).save(O+q+'_who.png',optimize=True); print(q)
