"""story.py WORKSPACE OUT.jpg : the storyboard of one of the three Volume 2 commercials, two pictures across so it reads on a phone"""
import bpy,sys,os,textwrap; WS=os.path.abspath(sys.argv[1]); sys.path.insert(0,WS+'/film')
from shots import SHOTS,TOTAL,START
from supers import draw
from boardtext import TITLE,CAP,SAY
from PIL import Image,ImageDraw,ImageFont
f=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
P=[(s,i,t) for s in SHOTS for i,t in enumerate(s['board'])]; C=2; W,PH=768,432; TH=172; M=32; R=(len(P)+C-1)//C; TOP=150
im=Image.new('RGB',(C*(W+M)+M,TOP+R*(PH+TH+M)),(247,244,238)); d=ImageDraw.Draw(im); d.text((M,30),TITLE,font=f('ExtraBold',58),fill=(178,28,20)); d.text((M,102),f"Storyboard, version 1. Commercial for Shrimp Detective, Volume 2. {len(SHOTS)} shots, {TOTAL:.0f} seconds.",font=f('Medium',27),fill=(80,76,72))
for n,(s,i,t) in enumerate(P):
    x,y=M+n%C*(W+M),TOP+n//C*(PH+TH+M); p=Image.open(f"{WS}/out/board/{s['id']}/{min(round(s['s']*24),round(t*24)+1):04d}.png").convert('RGB').resize((W,PH),Image.LANCZOS); im.paste(draw(p,s.get('sup') or [],t),(x,y)); k=int(s['id'][1:]); many=len(s['board'])>1
    d.text((x,y+PH+14),f"{k}{'abcd'[i] if many else ''}. {s['name']}",font=f('Bold',29),fill=(178,28,20)); d.text((x+W,y+PH+20),f"{START[s['id']]:.1f} to {START[s['id']]+s['s']:.1f} s",font=f('Medium',22),fill=(110,105,100),anchor='ra')
    say=SAY.get((k,i),s['say'] if not i else ''); yy=y+PH+54
    for l in textwrap.wrap(say,54,break_long_words=False) if say else []: d.text((x,yy),l,font=f('SemiBold',25),fill=(28,26,24)); yy+=34
    L=textwrap.wrap(CAP.get((k,i),s['what']),58); assert yy+31*len(L)<=y+PH+TH+M-4,(k,i,len(L))
    for l in L: d.text((x,yy),l,font=f('Regular',25),fill=(70,66,62)); yy+=31
im.save(sys.argv[2],quality=88); print(im.size,round(TOTAL,2),len(SHOTS))
