"""bonus.py BOOKPAGE [OUT.png] : a stand-in for a bonus page that is not drawn yet: "BONUS PAGE WAITING" and a little Shrimp. Needs the panel 'bonus' of chapter 1 (comic.py bonus; ink.py bonus)"""
import os,sys
os.environ['SC']='1'
import numpy as np,cv2
import trim,page as G
from PIL import Image
def little(h):
    """Shrimp alone, cut out, h pixels tall"""
    im=Image.open(G.D+'bonus.png').convert('RGB'); m=np.asarray(Image.open(G.D+'bonus_a.png').convert('L').resize(im.size)); m=(m>127).astype(np.uint8); n,lb,st,_=cv2.connectedComponentsWithStats(m); k=np.isin(lb,[i for i in range(1,n) if st[i,4]>st[1:,4].max()*.0004]); yy,xx=np.where(k); x,y,w,hh=xx.min(),yy.min(),xx.max()-xx.min(),yy.max()-yy.min(); M=Image.fromarray((k*255).astype(np.uint8)); b=(x,y,x+w,y+hh); return [q.crop(b).resize((round(w*h/hh),h),Image.LANCZOS) for q in(im,M)]
def make(n,out):
    W,H,S=G.PW,G.PH,G.S; sh=Image.new('RGB',(W*S,H*S),G.PAPER); C=G.Pg(sh); C.rec=[]; cx=W/2
    im,m=little(1020*S); fy=2080; C.d.ellipse([(cx-330)*S,(fy-95)*S,(cx+330)*S,(fy+35)*S],fill=G.INK); sh.paste(im,(int(cx*S-im.width/2),int(fy*S-im.height)),m)
    C.sfx((cx,640),'BONUS PAGE',330,rot=-3,fill=G.RED,seed=5,jit=.05); C.sfx((cx,930),'WAITING',230,rot=-3,fill=G.PAPER,seed=3,jit=.05)
    C.caption((cx-430,2330),'SOMETHING GOES HERE.\nSUSPICIOUS.',size=64,dark=True)
    C.loose=True; C.text(trim.NUM,str(n),'talk',34,G.INK)
    sh.resize((W,H),Image.LANCZOS).save(out,compress_level=1,dpi=(300,300))
if __name__=='__main__': n=int(sys.argv[1]); make(n,sys.argv[2] if len(sys.argv)>2 else G.O+f'bonus-{n}.png')
