"""story.py OUT_PREFIX : the storyboard, two pages, from finished pictures"""
import bpy,sys,os,textwrap; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
D=os.path.expanduser('~/w/look/board/'); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; f=lambda w,s:ImageFont.truetype(I%w,s); C=3; PICK={'S33':1,'S09':0,'S07':0,'S05':0}; W,PH=640,360; TH=128; M=28; n=18; tot=sum(s['s'] for s in SHOTS); c=(186,84,20)
for pg in range(2):
    S=SHOTS[pg*n:pg*n+n]; R=(len(S)+C-1)//C; im=Image.new('RGB',(C*(W+M)+M,120+R*(PH+TH+M)),(244,241,234)); d=ImageDraw.Draw(im); d.text((M,26),'SHORT STACK',font=f('ExtraBold',50),fill=(25,25,28)); d.text((M+390,50),f"Four pancakes who would rather not be breakfast. Storyboard page {pg+1} of 2. {len(SHOTS)} shots, {tot//60:.0f} min {tot%60:.0f} s.",font=f('Medium',24),fill=(90,88,84))
    for i,s in enumerate(S):
        x,y=M+i%C*(W+M),120+i//C*(PH+TH+M); fs=sorted(os.listdir(D+s['id'])); p=Image.open(f"{D}{s['id']}/{fs[min(len(fs)-1,PICK.get(s['id'],len(fs)-1))]}").convert('RGB').resize((W,PH),Image.LANCZOS); im.paste(p,(x,y)); d.rectangle((x,y+PH,x+W-1,y+PH+4),fill=c)
        d.text((x,y+PH+10),f"{int(s['id'][1:])}. {s['name']}",font=f('Bold',22),fill=c); d.text((x+W,y+PH+14),f"{s['s']:.1f} s, {s['size'].lower()}",font=f('Medium',15),fill=(120,116,110),anchor='ra')
        for j,l in enumerate(textwrap.wrap(s['what'],68)[:4]): d.text((x,y+PH+42+j*21),l,font=f('Regular',17),fill=(60,58,55))
    im.save(f'{sys.argv[1]}{pg+1}.jpg',quality=86); print(im.size)
