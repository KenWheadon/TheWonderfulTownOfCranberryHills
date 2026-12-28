import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image,ImageDraw
from panels import P
a=sys.argv[2:]; H=330; x=y=0; W=2000; im=Image.new('RGB',(W,H*8),(120,120,140)); d=ImageDraw.Draw(im); B=os.path.basename(os.path.dirname(os.path.abspath(__file__)))[4:]; D=os.path.expanduser(f'~/w/rough{B}/' if os.environ.get('SC') else f'~/w/art{B}/')
for p in a:
    if not os.path.exists(D+p+'.png'): continue
    i=Image.open(D+p+'.png').convert('RGB'); i.thumbnail((900,H-6))
    if x+i.width>W: x=0; y+=H
    im.paste(i,(x,y)); d.rectangle((x,y,x+44,y+20),fill=(255,255,0)); d.text((x+4,y+4),p,fill=(0,0,0)); x+=i.width+8
im.crop((0,0,W,y+H)).save(sys.argv[1],quality=85)
