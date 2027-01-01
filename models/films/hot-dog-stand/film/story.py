import bpy,sys,os,textwrap; sys.path.insert(0,os.path.expanduser('~/w/film'))
from shots import SHOTS,TOTAL,START
from supers import draw
from PIL import Image,ImageDraw,ImageFont
f=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
P=[(s,i,t) for s in SHOTS for i,t in enumerate(s['board'])]
CAP={('S07',0):'The bun sits up. It was Shrimp Detective. The music stops.',('S07',1):'BANG.',('S07',2):'The vendor lands on his own grill. His paper hat lands last.'}
SAY={('S07',0):'SOUND: click.',('S07',1):'SOUND: BANG.',('S07',2):'SOUND: a wet slump.'}
W,PH,TH,M,C,TOP=768,432,170,32,2,150; R=(len(P)+1)//C
im=Image.new('RGB',(C*(W+M)+M,TOP+R*(PH+TH+M)),(247,244,238)); d=ImageDraw.Draw(im); d.text((M,28),"MUSTARD FIXES IT",font=f('ExtraBold',58),fill=(178,28,20)); d.text((M,102),f"Hot dog stand commercial. Storyboard. {len(SHOTS)} shots, {TOTAL:.1f} seconds.",font=f('Medium',27),fill=(80,76,72))
for n,(s,i,t) in enumerate(P):
    x,y=M+n%C*(W+M),TOP+n//C*(PH+TH+M); p=Image.open(os.path.expanduser("~/w")+f"/out/board/{s['id']}/{min(round(s['s']*24),round(t*24)+1):04d}.png").convert('RGB'); im.paste(draw(p,s['sup'],t),(x,y))
    d.text((x,y+PH+12),f"{int(s['id'][1:])}{'abc'[i] if len(s['board'])>1 else ''}. {s['name']}",font=f('Bold',29),fill=(178,28,20)); d.text((x+W,y+PH+18),f"{START[s['id']]:.1f} to {START[s['id']]+s['s']:.1f} s",font=f('Medium',22),fill=(110,105,100),anchor='ra')
    yy=y+PH+52; d.text((x,yy),SAY.get((s['id'],i),s['say']),font=f('SemiBold',24),fill=(28,26,24)); yy+=34
    for l in textwrap.wrap(CAP.get((s['id'],i),s['what']),60)[:3]: d.text((x,yy),l,font=f('Regular',24),fill=(70,66,62)); yy+=29
im.save(os.path.expanduser('~/w/out/storyboard.jpg'),quality=90); print(TOTAL,im.size)
