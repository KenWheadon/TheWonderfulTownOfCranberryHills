"""story.py OUT.jpg : the storyboard on one page, from finished stills"""
import bpy,sys,os,textwrap; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,TOTAL
from PIL import Image,ImageDraw,ImageFont
D=os.path.expanduser('~/w/out/draft/'); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; f=lambda w,s:ImageFont.truetype(I%w,s); C=4; W,PH=512,288; TH=108; M=24; S=SHOTS; R=(len(S)+C-1)//C
im=Image.new('RGB',(C*(W+M)+M,116+R*(PH+TH+M)),(244,241,234)); d=ImageDraw.Draw(im); d.text((M,24),'ROOT CAUSE',font=f('ExtraBold',50),fill=(25,25,28)); d.text((M+520,46),f"Part 2. Out of bullets, Shrimp Detective goes to see where they grow. {len(S)} shots, {TOTAL//60:.0f} min {TOTAL%60:.0f} s.",font=f('Medium',24),fill=(90,88,84)); COL=dict(library=(20,120,95),street=(40,80,140),clinic=(30,120,150),theatre=(20,120,95),hall=(20,120,95),ward=(20,120,95),couch=(150,90,30),lab=(120,60,140),pad=(185,80,40),space=(60,60,75),title=(170,30,30),office=(150,90,30),chief=(110,90,20),woods=(20,110,70),hill=(60,70,140),cut=(140,80,30),tunnel=(130,70,30),cave=(170,80,40),city=(180,50,30),dial=(40,40,50))
for i,s in enumerate(S):
    x,y=M+i%C*(W+M),116+i//C*(PH+TH+M); b=s['board']; t=b[1] if len(b)==3 else b[-1]; p=Image.open(f"{D}{s['id']}/{min(round(s['s']*24),round(t*24)+1):04d}.png").convert('RGB').resize((W,PH),Image.LANCZOS); im.paste(p,(x,y)); c=COL[s['set']]; d.rectangle((x,y+PH,x+W-1,y+PH+4),fill=c); d.text((x,y+PH+10),f"{i+1}. {s['name']}",font=f('Bold',20),fill=c); d.text((x+W,y+PH+13),f"{s['s']:.1f} s, {s['size'].lower()}",font=f('Medium',14),fill=(120,116,110),anchor='ra')
    for j,l in enumerate(textwrap.wrap(s['what'],60)[:3]): d.text((x,y+PH+38+j*20),l,font=f('Regular',16),fill=(60,58,55))
im.save(sys.argv[1],quality=86); print(im.size)
