"""join.py : the pictures of the final cut: cut, punch in, shake, flash, title, end card -> out/seq2"""
import os,sys,math,random,shutil,glob
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'~/w/film')
from edit import EDL
R='~/w/out/'; I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; W,H=960,540
LIFT=dict(S01=.80,S02=.85,S03=.80,S04=.82,S18=.9,S19=.88)
def frame(job):
    k,x,i=job; t=(x['f0']+i)/24; u=i/max(1,x['n']-1)
    im=Image.open(f"{R}draft/{x['s']}/{x['f0']+i+1:04d}.png").convert('RGB')
    if x['s'] in LIFT: g=LIFT[x['s']]; im=im.point([round(255*(v/255)**g) for v in range(256)]*3)
    z0,z1=x.get('zoom',(1,1)); z=z0+(z1-z0)*u; dx=dy=0.; fl=0.
    for h in x.get('hit',[]):
        d=t-h
        if 0<=d<.45: a=(1-d/.45)**2; rnd=random.Random(k*7919+i); z*=1+.10*a; dx=rnd.uniform(-22,22)*a; dy=rnd.uniform(-16,16)*a; fl=max(fl,.65*max(0,1-d/.11))
    if z!=1 or dx or dy:
        cw,ch=W/z,H/z; cx=min(max(x.get('fx',.5)*W,cw/2),W-cw/2)+dx; cy=min(max(x.get('fy',.5)*H,ch/2),H-ch/2)+dy
        cx=min(max(cx,cw/2),W-cw/2); cy=min(max(cy,ch/2),H-ch/2); im=im.resize((W,H),Image.BICUBIC,box=(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2))
    if fl: im=Image.blend(im,Image.new('RGB',(W,H),(255,236,200)),fl)
    if 'title' in x and x['title'][0]<=t<x['title'][1]:
        d=ImageDraw.Draw(im); s=1+.5*max(0,1-(t-x['title'][0])/.15); d.text((W/2,H-92),'MOOD LIGHTING',font=ImageFont.truetype(I%'ExtraBold',round(96*s)),anchor='mm',fill=(255,240,206),stroke_width=7,stroke_fill=(122,18,60))
    im.save(f'{R}seq2/{k:05d}.png',compress_level=1)
if __name__=='__main__':
    miss=[f"{x['s']} {j}" for x in EDL for j in (x['f0']+1,x['f0']+x['n']) if not os.path.exists(f"{R}draft/{x['s']}/{j:04d}.png")]
    if miss: print('missing',miss); sys.exit(1)
    shutil.rmtree(R+'seq2',ignore_errors=True); os.makedirs(R+'seq2'); J=[]; k=0
    for x in EDL:
        for i in range(x['n']): J.append((k,x,i)); k+=1
    with Pool(3) as p: p.map(frame,J,chunksize=8)
    end=Image.new('RGB',(W,H)); d=ImageDraw.Draw(end); d.text((W/2,H/2),'MOOD LIGHTING',font=ImageFont.truetype(I%'ExtraBold',76),anchor='mm',fill=(255,240,206)); d.text((W/2,H-42),'Motion data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217.',font=ImageFont.truetype(I%'Medium',19),anchor='mm',fill=(170,160,150))
    for i in range(72): end.save(f'{R}seq2/{k:05d}.png',compress_level=1); k+=1
    print(k,'pictures',k/24,'s')
