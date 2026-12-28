"""story.py OUT.jpg : the storyboard, one page, from finished pictures"""
import bpy,sys,os,textwrap; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
D='~/w/out/board/'; I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; f=lambda w,s:ImageFont.truetype(I%w,s); C=4; PICK=dict(S04=1,S08=1,S12=0,S17=1,S19=0,S22=1,S24=0,S26=1,S31=1,S35=1,S38=1,S36=0); W,PH=512,288; TH=134; M=24; S=SHOTS; tot=sum(s['s'] for s in S); c=(150,38,28); R=-(-len(S)//C); im=Image.new('RGB',(C*(W+M)+M,104+R*(PH+TH+M)),(244,239,228)); d=ImageDraw.Draw(im); d.text((M,22),'LUNCH ENDS AT TWO',font=f('ExtraBold',44),fill=(25,25,28)); d.text((M+530,42),f"Storyboard. {len(S)} shots, {int(tot//60)} min {tot%60:.0f} s.",font=f('Medium',24),fill=(90,88,84))
for i,s in enumerate(S):
    x,y=M+i%C*(W+M),104+i//C*(PH+TH+M); fs=sorted(os.listdir(D+s['id'])); p=Image.open(f"{D}{s['id']}/{fs[min(len(fs)-1,PICK.get(s['id'],0))]}").convert('RGB').resize((W,PH),Image.LANCZOS); im.paste(p,(x,y)); d.rectangle((x,y+PH,x+W-1,y+PH+4),fill=c)
    d.text((x,y+PH+9),f"{i+1}. {s['name']}",font=f('Bold',20),fill=c); d.text((x,y+PH+34),f"{s['size'].capitalize()}, {s['s']:.0f} s",font=f('Medium',14),fill=(120,116,110))
    L=textwrap.wrap(s['what'],64)
    if len(L)>4: print('long',s['id'],len(L))
    for j,l in enumerate(L[:4]): d.text((x,y+PH+55+j*19),l,font=f('Regular',16),fill=(60,58,55))
im.save(sys.argv[1],quality=86); print(im.size)
