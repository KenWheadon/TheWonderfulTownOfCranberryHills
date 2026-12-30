"""join.py [draft|test] : the pictures of the cut, with the title and the end card -> out/seq. test is the quick 640x360 preview"""
import os,sys,shutil
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from edit import EDL
MODE=(sys.argv[1:] or ['draft'])[0]; R=os.path.dirname(H)+'/out/'; I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; W,H_=(960,540) if MODE=='draft' else (640,360); k_=W/960
NAME='HOUSEWARMING'
def frame(job):
    k,x,i=job; t=(x['f0']+i)/24
    im=Image.open(f"{R}{MODE}/{x['s']}/{x['f0']+i+1:04d}.png").convert('RGB').resize((W,H_),Image.LANCZOS)
    if 'title' in x and x['title'][0]<=t<x['title'][1]:
        d=ImageDraw.Draw(im); s=1+.5*max(0,1-(t-x['title'][0])/.15); d.text((W/2,H_-92*k_),NAME,font=ImageFont.truetype(I%'ExtraBold',round(96*s*k_)),anchor='mm',fill=(255,226,170),stroke_width=round(7*k_),stroke_fill=(150,30,14))
    im.save(f'{R}seq/{k:05d}.png',compress_level=1)
def card():
    """the end card: the title, who is in it, and the motion capture credit"""
    e=Image.new('RGB',(W,H_),(14,10,9)); d=ImageDraw.Draw(e)
    d.text((W/2,H_/2-30*k_),NAME,font=ImageFont.truetype(I%'ExtraBold',round(82*k_)),anchor='mm',fill=(255,226,170))
    d.text((W/2,H_/2+38*k_),'starring the Fire Chief, Pig Man, the hot dog vendor and the delivery man',font=ImageFont.truetype(I%'Medium',round(22*k_)),anchor='mm',fill=(220,205,185))
    d.text((W/2,H_-42*k_),'Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.',font=ImageFont.truetype(I%'Medium',round(17*k_)),anchor='mm',fill=(150,140,130))
    return e
if __name__=='__main__':
    miss=[f"{x['s']} {j}" for x in EDL for j in (x['f0']+1,x['f0']+x['n']) if not os.path.exists(f"{R}{MODE}/{x['s']}/{j:04d}.png")]
    if miss: print('missing',miss); sys.exit(1)
    shutil.rmtree(R+'seq',ignore_errors=True); os.makedirs(R+'seq'); J=[]; k=0
    for x in EDL:
        for i in range(x['n']): J.append((k,x,i)); k+=1
    with Pool(3) as p: p.map(frame,J,chunksize=8)
    e=card()
    for i in range(96): e.save(f'{R}seq/{k:05d}.png',compress_level=1); k+=1
    print(k,'pictures',k/24,'s')
