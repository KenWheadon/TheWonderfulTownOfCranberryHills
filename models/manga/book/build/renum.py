import numpy as np
from PIL import Image,ImageDraw,ImageFont
import os as _os; BOOKDIR=_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..')); MANGA=_os.path.dirname(BOOKDIR)
M=MANGA
F=ImageFont.truetype(M+'/source/fonts/ComicNeue-Bold.ttf',34)
def renum(im,n):
    """repaint the printed page number at the foot of a page. Returns (image, status)."""
    im=im.convert('RGB'); a=np.asarray(im).astype(int); R=a[2880:2926,990:1150]
    edge=np.concatenate([R[0],R[-1],R[:,0],R[:,-1]]); bg=np.median(edge,0)
    if np.abs(edge-bg).max(1).mean()>12: return im,'busy'
    diff=np.abs(R-bg).max(2)>90; ys,xs=np.nonzero(diff)
    if len(ys)<15: return im,'none'
    dark=bg.mean()<128; fg=(255,255,255) if dark else (9,9,9)
    d=ImageDraw.Draw(im); d.rectangle((990+xs.min()-4,2880+ys.min()-4,990+xs.max()+4,2880+ys.max()+4),fill=tuple(int(v) for v in bg))
    cy=2880+(ys.min()+ys.max())/2; d.text((1069,cy),str(n),font=F,fill=fg,anchor='mm'); return im,'ok'
