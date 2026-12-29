"""card.py : the end card, a No Standing sign in the dark, drawn once and then moved. Writes out/draft/S72 and the storyboard still"""
import bpy,os,sys,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont,ImageFilter
s=SHOTS[-1]; W,H=768,432; I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; f=lambda w,z:ImageFont.truetype(I%w,z); K=3
def sign():
    w,h=190*K,258*K; im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); R=(196,24,32); d.rounded_rectangle((0,0,w-1,h-1),16*K,fill=(240,238,230)); d.rounded_rectangle((5*K,5*K,w-5*K,h-5*K),12*K,outline=R,width=4*K); c=w/2
    d.text((c,56*K),'NO',font=f('ExtraBold',62*K),fill=R,anchor='mm'); d.text((c,107*K),'STANDING',font=f('ExtraBold',28*K),fill=R,anchor='mm'); d.rectangle((22*K,134*K,w-22*K,137*K),fill=R); d.text((c,157*K),'INCLUDING THE COURT',font=f('Bold',13*K),fill=R,anchor='mm'); d.text((c,205*K),'←  →',font=f('ExtraBold',42*K),fill=R,anchor='mm')
    for y in(14,h/K-14): d.ellipse((c-4*K,y*K-4*K,c+4*K,y*K+4*K),fill=(120,120,118))
    return im
SG=sign(); BG=Image.new('RGB',(W,H),(9,10,14)); g=Image.new('L',(W//4,H//4),0); ImageDraw.Draw(g).ellipse((W/8-62,-30,W/8+62,92),fill=80); BG.paste(Image.new('RGB',(W,H),(66,60,50)),(0,0),g.filter(ImageFilter.GaussianBlur(16)).resize((W,H))); d=ImageDraw.Draw(BG); d.rectangle((W/2-5,20,W/2+5,352),fill=(58,60,62))
for i,t in enumerate(('Motion capture data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217.','No juror was harmed. One was towed.')): d.text((W/2,378+i*20),t,font=f('Regular' if i==0 else 'Medium',13),fill=(150,146,138),anchor='mm')
BONK=5.32
def pic(t):
    a=0 if t<BONK else 11*math.exp(-(t-BONK)*2.2)*math.sin((t-BONK)*19); q=SG.rotate(a,Image.BICUBIC,center=(SG.width/2,14*K),expand=False) if 0 else None
    pad=Image.new('RGBA',(300*K,300*K),(0,0,0,0)); pad.paste(SG,(55*K,20*K)); pad=pad.rotate(a,Image.BICUBIC,center=(150*K,34*K)).resize((300,300),Image.LANCZOS); im=BG.copy(); im.paste(pad,(W//2-150,22),pad); k=min(1,t/.35,max(0,(s['s']-t)/.4)); return Image.blend(Image.new('RGB',(W,H)),im,k)
n=round(s['s']*24); o=os.path.expanduser('/home/claude/w/i-saw-that/out/draft/S72'); b=os.path.expanduser('/home/claude/w/i-saw-that/out/board/S72'); [os.makedirs(x,exist_ok=True) for x in(o,b)]
for i in range(n): pic(i/24).save(f'{o}/{i+1:04d}.png',compress_level=1)
pic(3.).save(f"{b}/{min(n,round(s['board'][-1]*24)+1):04d}.png")
