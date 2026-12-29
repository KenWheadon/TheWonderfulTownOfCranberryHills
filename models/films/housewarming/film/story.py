"""story.py OUT.jpg [board|draft] : the storyboard, one picture per shot, from the board stills (or the middle of each drafted shot)"""
import bpy, sys,glob,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from edit import EDL,TOTAL
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; f=lambda w,s:ImageFont.truetype(I%w,s); W,PH,TH,M,C=384,216,64,16,4
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/out/'; MODE=(sys.argv[2:] or ['board'])[0]
CAP=['Home. "Long shift."','Nothing. "I need furniture."','"Start small. One throw pillow."','Ding-dong.','"Throw pillow."','"Sign here."','"A nightstand."','A bell. A hot dog stand.','"I said a NIGHT stand." "It\'s night."','"Go big. A two-seater."','Ring ring. Pig Man, four legs.','"Two seats... One me."','"One me." "Perfect."','"Ahhh. Home."','Click. Click. "Got a light?"','"Allow me." FWOOSH.','"Oh my God... FIRE!"','The other hose.','Out. The old marks are still there.','"Same time tomorrow?"']
assert len(CAP)==len(EDL)
BY={s['id']:s for s in SHOTS}
def pic(x):
    if MODE=='draft': return f"{R}draft/{x['s']}/{x['f0']+x['n']//2+1:04d}.png"
    s=BY[x['s']]; b=s['board'][-1 if len(s['board'])<3 else 1]; return f"{R}board/{x['s']}/{min(round(s['s']*24),round(b*24)+1):04d}.png"
Rw=-(-len(EDL)//C); im=Image.new('RGB',(C*(W+M)+M,80+Rw*(PH+TH+M)),(244,241,234)); d=ImageDraw.Draw(im)
d.text((M,16),'HOUSEWARMING',font=f('ExtraBold',36),fill=(25,25,28)); d.text((M+500,32),f'{len(EDL)} shots, about {TOTAL+4:.0f} seconds with the end card',font=f('Medium',20),fill=(90,88,84))
for i,x in enumerate(EDL):
    px,py=M+i%C*(W+M),80+i//C*(PH+TH+M)
    im.paste(Image.open(pic(x)).convert('RGB').resize((W,PH),Image.LANCZOS),(px,py)); d.rectangle((px,py+PH,px+W-1,py+PH+4),fill=(176,30,24))
    d.text((px,py+PH+10),f"{i+1}. {CAP[i]}",font=f('Bold',17),fill=(30,28,26)); d.text((px+W,py+PH+36),f"{x['len']:.1f} s",font=f('Medium',14),fill=(120,116,110),anchor='ra')
im.save(sys.argv[1],quality=85); print(im.size)
