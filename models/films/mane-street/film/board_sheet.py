import bpy,glob,textwrap
from PIL import Image,ImageDraw,ImageFont
from shots import SHOTS
F='/usr/share/fonts/opentype/inter/Inter-%s.otf'; f=lambda w,n:ImageFont.truetype(F%w,n)
pick={'S08':0,'S05':1,'S12':1,'S13':0,'S14':1,'S15':0}
cw,ih,ch,g=620,349,505,28; cols=3; rows=5; W=Image.new('RGB',(cols*cw+(cols+1)*g,150+rows*(ch+g)),(247,246,242)); d=ImageDraw.Draw(W)
d.text((g,34),'Mane Street',font=f('ExtraBold',52),fill=(25,30,28)); d.text((g,98),f"Storyboard. {len(SHOTS)} shots, {sum(s['s'] for s in SHOTS):.0f} seconds plus an end card",font=f('Regular',25),fill=(95,100,97))
t=0
for i,s in enumerate(SHOTS):
    x=g+(i%cols)*(cw+g); y=150+(i//cols)*(ch+g)
    fs=sorted(glob.glob(f"~/w/out/board/{s['id']}/*.png")); im=Image.open(fs[min(pick.get(s['id'],0),len(fs)-1)]).convert('RGB').resize((cw,ih),Image.LANCZOS); W.paste(im,(x,y))
    d.text((x,y+ih+14),f"{i+1}. {s['name']}",font=f('SemiBold',25),fill=(25,30,28)); d.text((x+cw,y+ih+18),f"{s['size'].split(',')[0]}, {s['s']:g} s",font=f('Regular',19),fill=(95,100,97),anchor='ra')
    for k,l in enumerate(textwrap.wrap(s['what'],58)): d.text((x,y+ih+52+k*27),l,font=f('Regular',21),fill=(60,65,62))
W.save('~/w/out/mane-street/mane-street-storyboard.png'); print(W.size)
