"""storyboard.py OUT.jpg : one still of every shot (from `film.py board`) with its number, its time and its line, on one sheet"""
import bpy,sys,glob,os,textwrap
from PIL import Image,ImageDraw,ImageFont
from shots import SHOTS
H=os.path.dirname(os.path.abspath(__file__)); C,W,T=5,480,62; h=W*9//16; n=len(SHOTS); R=-(-n//C)
I=Image.new('RGB',(C*(W+12)+12,R*(h+T+12)+92),(24,20,34)); d=ImageDraw.Draw(I)
def font(s,b=True):
    for f in ('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf',):
        try: return ImageFont.truetype(f,s)
        except OSError: return ImageFont.load_default(s)
d.text((16,22),'LIVING RECORDS : the storyboard, %d shots, 2:27'%n,font=font(38),fill=(255,214,120))
for i,s in enumerate(SHOTS):
    x=12+(i%C)*(W+12); y=92+(i//C)*(h+T+12); F=sorted(glob.glob(f"{H}/../out/board/{s['id']}/*.png")); m=Image.open(F[len(F)//2]).convert('RGB').resize((W,h),3); I.paste(m,(x,y))
    t=s['first']/24; d.text((x+2,y+h+5),f"{s['id'][1:]}  {int(t)//60}:{int(t)%60:02d}",font=font(17),fill=(255,214,120)); l=s['line'] or s.get('title') or s.get('name') or ''
    d.text((x+2,y+h+29),l,font=font(18 if len(l)<42 else 16,False),fill='white')
I.save(sys.argv[1],quality=86)
