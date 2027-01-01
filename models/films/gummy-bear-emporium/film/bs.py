"""bs.py AD OUT.jpg [ids]: contact sheet of the stills with their words on"""
import bpy,sys,os,glob; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); os.environ['AD']=sys.argv[1]
from shots import SHOTS
from supers import draw
from PIL import Image,ImageDraw
D=f'~/w/out/{sys.argv[1]}/board/'; L=[]
for s in SHOTS:
    if len(sys.argv)>3 and s['id'] not in sys.argv[3:]: continue
    for p in sorted(glob.glob(D+s['id']+'/0*.png')):
        t=(int(os.path.basename(p)[:4])-1)/24; im=draw(Image.open(p).convert('RGB'),s['sup'],t); ImageDraw.Draw(im).text((8,8),f"{s['id']} {t:.2f}",fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0)); L.append(im)
C=2 if len(L)<9 else 3; w,h=L[0].size; k=640/w; w,h=640,int(h*k); o=Image.new('RGB',(C*w,h*((len(L)+C-1)//C)))
for i,im in enumerate(L): o.paste(im.resize((w,h)),(i%C*w,i//C*h))
o.save(sys.argv[2],quality=86)
