"""story.py OUT_PREFIX : the storyboard, three pages, from finished pictures"""
import bpy,sys,os,textwrap; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
D=os.path.expanduser('~/w/out/board/'); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; f=lambda w,s:ImageFont.truetype(I%w,s); C=3; W,PH=640,360; TH=128; M=28; n=24; tot=sum(s['s'] for s in SHOTS)
COL=dict(court=(150,40,34),bank=(20,110,78),street=(60,90,140),card=(60,60,60)); LAB=dict(court='A',bank='B',street='B',card='')
for pg in range(3):
    S=SHOTS[pg*n:pg*n+n]; R=(len(S)+C-1)//C; im=Image.new('RGB',(C*(W+M)+M,120+R*(PH+TH+M)),(244,241,234)); d=ImageDraw.Draw(im); d.text((M,26),'NO STANDING',font=f('ExtraBold',50),fill=(25,25,28)); d.text((M+430,50),f"Storyboard page {pg+1} of 3. {len(SHOTS)} shots, {tot//60:.0f} min {tot%60:.0f} s. A: Parking Court. B: the bank.",font=f('Medium',24),fill=(90,88,84))
    for i,s in enumerate(S):
        x,y=M+i%C*(W+M),120+i//C*(PH+TH+M); t=s['board'][-1]; p=Image.open(f"{D}{s['id']}/{min(round(s['s']*24),round(t*24)+1):04d}.png").convert('RGB').resize((W,PH),Image.LANCZOS); im.paste(p,(x,y)); c=COL[s['set']]; d.rectangle((x,y+PH,x+W-1,y+PH+4),fill=c)
        d.text((x,y+PH+10),f"{int(s['id'][1:])}. {s['name']}",font=f('Bold',22),fill=c); d.text((x+W,y+PH+14),f"{LAB[s['set']]}  {s['s']:.1f} s, {s['size'].lower()}",font=f('Medium',15),fill=(120,116,110),anchor='ra')
        for j,l in enumerate(textwrap.wrap(s['what'],68)[:4]): d.text((x,y+PH+42+j*21),l,font=f('Regular',17),fill=(60,58,55))
    im.save(f'{sys.argv[1]}{pg+1}.jpg',quality=88); print(im.size)
