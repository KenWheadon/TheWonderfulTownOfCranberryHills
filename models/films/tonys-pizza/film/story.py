"""story.py OUT.png : the storyboard, two pictures across so it reads on a phone"""
import bpy,sys,os,textwrap; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,TOTAL,START
from supers import draw
from PIL import Image,ImageDraw,ImageFont
D=os.path.expanduser('~/w/out/board/'); f=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
CAP={('S03',0):'He leans over it and spits.',('S03',1):'It lands next to the pepperoni.',('S06',0):'He points back at his own menu.',('S06',1):'Shrimp Detective pokes in from the side. The cook looks at him.',('S06',2):'He is spaghetti before he can say anything.',('S06',3):'He lands on his own counter, meatballs and all. His hat lands on top.'}
SAY={('S03',0):'SOUND: ptoo.',('S03',1):'',('S06',0):'COOK: No substitutions.',('S06',1):'',('S06',2):'SOUND: BANG.',('S06',3):'SOUND: a wet slump.'}
P=[(s,i,t) for s in SHOTS for i,t in enumerate(s['board'])]; C=2; W,PH=768,432; TH=168; M=32; R=(len(P)+C-1)//C; TOP=150
im=Image.new('RGB',(C*(W+M)+M,TOP+R*(PH+TH+M)),(247,244,238)); d=ImageDraw.Draw(im); d.text((M,30),"TONY'S PIZZA",font=f('ExtraBold',58),fill=(178,28,20)); d.text((M,102),f"Storyboard. Commercial 1 for Shrimp Detective, Volume 1. {len(SHOTS)} shots, {TOTAL:.0f} seconds.",font=f('Medium',27),fill=(80,76,72))
for n,(s,i,t) in enumerate(P):
    x,y=M+n%C*(W+M),TOP+n//C*(PH+TH+M); p=Image.open(f"{D}{s['id']}/{min(round(s['s']*24),round(t*24)+1):04d}.png").convert('RGB').resize((W,PH),Image.LANCZOS); im.paste(draw(p,s['sup'],t),(x,y)); k=int(s['id'][1:]); many=len(s['board'])>1
    d.text((x,y+PH+14),f"{k}{'abcd'[i] if many else ''}. {s['name']}",font=f('Bold',29),fill=(178,28,20)); d.text((x+W,y+PH+20),f"{START[s['id']]:.1f} to {START[s['id']]+s['s']:.1f} s",font=f('Medium',22),fill=(110,105,100),anchor='ra')
    say=SAY.get((s['id'],i),s['say']); yy=y+PH+54
    if say: d.text((x,yy),say,font=f('SemiBold',25),fill=(28,26,24)); yy+=34
    for l in textwrap.wrap(CAP.get((s['id'],i),s['what']),58)[:2]: d.text((x,yy),l,font=f('Regular',25),fill=(70,66,62)); yy+=31
im.save(sys.argv[1]); print(im.size,TOTAL)
