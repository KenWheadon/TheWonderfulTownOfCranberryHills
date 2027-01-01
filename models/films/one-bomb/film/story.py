"""story.py OUT.jpg : the storyboard, one page, from finished pictures"""
import bpy,sys,os,textwrap; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
D=os.path.expanduser('~/w/out/board/'); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; f=lambda w,s:ImageFont.truetype(I%w,s); C=4; PICK=dict(S03=1,S08=3,S09=3,S15=1,S02=1,S04=1,S05=3,S07=1,S12=3,S16=1,S21=3,S22=1,S23=1,S24=1,S25=1,S26=3,S28=1,S29=2); W,PH=512,288; TH=128; M=24; S=SHOTS; tot=sum(s['s'] for s in S); c=(176,30,24); R=-(-len(S)//C); im=Image.new('RGB',(C*(W+M)+M,104+R*(PH+TH+M)),(244,241,234)); d=ImageDraw.Draw(im); d.text((M,22),'ONE BOMB',font=f('ExtraBold',48),fill=(25,25,28)); d.text((M+275,44),f"A man with one giant bomb left cannot decide what to blow up. He sings about it. {len(S)} shots, about {tot:.0f} seconds.",font=f('Medium',24),fill=(90,88,84))
for i,s in enumerate(S):
    x,y=M+i%C*(W+M),104+i//C*(PH+TH+M); fs=sorted(os.listdir(D+s['id'])); p=Image.open(f"{D}{s['id']}/{fs[min(len(fs)-1,PICK.get(s['id'],0))]}").convert('RGB').resize((W,PH),Image.LANCZOS); im.paste(p,(x,y)); d.rectangle((x,y+PH,x+W-1,y+PH+4),fill=c)
    d.text((x,y+PH+9),f"{int(s['id'][1:])}. {s['name']}",font=f('Bold',20),fill=c); d.text((x+W,y+PH+12),f"{s['s']:.1f} s",font=f('Medium',15),fill=(120,116,110),anchor='ra')
    for j,l in enumerate(textwrap.wrap(s['what'],62)[:5]): d.text((x,y+PH+38+j*19),l,font=f('Regular',16),fill=(60,58,55))
im.save(sys.argv[1],quality=87); print(im.size)
