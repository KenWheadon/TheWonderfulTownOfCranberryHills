"""storyboard.py OUT.png : lays the board pictures out as a numbered sheet"""
import sys,os,textwrap
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image,ImageDraw,ImageFont
from shots import SHOTS
F=lambda s,b=False:ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf",s)
B=os.path.expanduser('~/w/out/board/'); pics=[]
for n,S in enumerate(SHOTS,1):
    for k,t in enumerate(S['board']): pics.append((f"{n}{'ab'[k] if len(S['board'])>1 else ''}",S,k,f"{B}{S['id']}/{round(t*24)+1:04d}.png"))
C,W,H,G,TX=4,600,338,28,104; R=-(-len(pics)//C); im=Image.new('RGB',(C*W+(C+1)*G,170+R*(H+TX+G)),(247,244,238)); d=ImageDraw.Draw(im); tot=sum(S['s'] for S in SHOTS)
d.text((G,34),'A Regular Day',fill=(30,34,60),font=F(50,True)); d.text((G,104),f'Storyboard. {len(SHOTS)} shots, {tot:.0f} seconds.',fill=(90,90,95),font=F(24))
for i,(no,S,k,p) in enumerate(pics):
    x,y=G+(i%C)*(W+G),170+(i//C)*(H+TX+G)
    if os.path.exists(p): im.paste(Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS),(x,y))
    else: d.rectangle((x,y,x+W,y+H),fill=(200,200,200)); print('missing',p)
    d.text((x,y+H+8),f"{no}  {S['name']}",fill=(170,40,25),font=F(20,True)); m=f"{S['size']}, {S['s']:g} s"; d.text((x+W-d.textlength(m,F(17)),y+H+10),m,fill=(110,110,115),font=F(17))
    for j,l in enumerate(textwrap.wrap(S['what'],62) if k==0 else []): d.text((x,y+H+38+24*j),l,fill=(45,45,50),font=F(18))
im.save(sys.argv[1])
