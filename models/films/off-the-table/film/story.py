"""story.py OUT.jpg : the storyboard, one page, from finished pictures (film.py board, or BOARD=out/preview/)"""
import bpy,sys,os,textwrap; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
D=os.environ.get('BOARD',H+'/../out/board/'); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; f=lambda w,s:ImageFont.truetype(I%w,s); C=5; W,PH=448,252; TH=132; M=24; S=SHOTS; tot=sum(s['s'] for s in S); c=(196,28,34); R=-(-len(S)//C); im=Image.new('RGB',(C*(W+M)+M,104+R*(PH+TH+M)),(244,241,234)); d=ImageDraw.Draw(im); d.text((M,22),'OFF THE TABLE',font=f('ExtraBold',44),fill=(25,25,28)); d.text((M+390,42),f"Storyboard. {len(S)} shots, {tot:.0f} seconds.",font=f('Medium',24),fill=(90,88,84))
PICK=dict(S01=1,S07=1,S09=0,S10=1,S12=1,S14=0,S15=1,S16=0,S17=1,S18=0,S19=1,S22=1,S24=0,S25=1,S26=0,S27=1,S28=1,S29=1,S31=0,S32=0)
for i,s in enumerate(S):
    x,y=M+i%C*(W+M),104+i//C*(PH+TH+M); b=s['board']; p=Image.open(f"{D}{s['id']}/{min(round(s['s']*24),round(b[min(len(b)-1,PICK.get(s['id'],0))]*24)+1):04d}.png").convert('RGB').resize((W,PH),Image.LANCZOS); im.paste(p,(x,y)); d.rectangle((x,y+PH,x+W-1,y+PH+4),fill=c)
    d.text((x,y+PH+9),f"{int(s['id'][1:])}. {s['name']}",font=f('Bold',19),fill=c); d.text((x+W,y+PH+12),f"{s['size']}, {s['s']:.0f} s",font=f('Medium',14),fill=(120,116,110),anchor='ra')
    for j,l in enumerate(textwrap.wrap(s['what'],58)[:5]): d.text((x,y+PH+38+j*18),l,font=f('Regular',15),fill=(60,58,55))
im.save(sys.argv[1],quality=87); print(im.size)
