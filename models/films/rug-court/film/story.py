"""story.py OUT.png : the storyboard sheet, from finished pictures"""
import bpy,sys,os,textwrap; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
D=os.path.expanduser('~/w/out/board/'); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; f=lambda w,s:ImageFont.truetype(I%w,s); C=3; W,PH=640,360; TH=128; M=28; cells=[(s,t,k) for s in SHOTS for k,t in enumerate(s['board'][:2] if s['id'] in('S14','S16','S20','S21','S24') else s['board'][-1:] if s['id'] in('S22','S25') else s['board'][:1])]
R=(len(cells)+C-1)//C; im=Image.new('RGB',(C*(W+M)+M,120+R*(PH+TH+M)),(244,241,234)); d=ImageDraw.Draw(im); d.text((M,26),'RUG COURT',font=f('ExtraBold',50),fill=(25,25,28)); d.text((M+340,50),f"Storyboard, {len(SHOTS)} shots, {sum(s['s'] for s in SHOTS):.0f} seconds",font=f('Medium',24),fill=(90,88,84))
for i,(s,t,k) in enumerate(cells):
    x,y=M+i%C*(W+M),120+i//C*(PH+TH+M); p=Image.open(f"{D}{s['id']}/{min(round(s['s']*24),round(t*24)+1):04d}.png").convert('RGB').resize((W,PH),Image.LANCZOS); im.paste(p,(x,y)); n=int(s['id'][1:])
    d.text((x,y+PH+8),f"{n}{'ab'[k] if sum(c[0] is s for c in cells)>1 else ''}. {s['name']}",font=f('Bold',22),fill=(25,25,28)); d.text((x+W,y+PH+12),f"{s['s']:.1f} s, {s['size'].lower()}",font=f('Medium',15),fill=(120,116,110),anchor='ra')
    for j,l in enumerate(textwrap.wrap(s['what']+(' He means: "'+s['sub'][0][0]+'"' if 'sub' in s and k==0 else ''),68)[:4]): d.text((x,y+PH+40+j*21),l,font=f('Regular',17),fill=(60,58,55))
im.save(sys.argv[1],quality=88); print(im.size)
