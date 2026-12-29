"""story.py OUT.png : the storyboard, two pictures across so it reads on a phone"""
import bpy,sys,os,textwrap; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,TOTAL,START
from supers import draw
from PIL import Image,ImageDraw,ImageFont
D=os.path.expanduser('~/w/out/board/'); f=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
CAP={('S02',0):'Loud suit, big grin, and a hairpiece that fools nobody. Both hands shoot out at the lens.',('S02',1):'He grabs the air and yanks it to his chest, like the end of a rug.',
('S04',0):'Pig Man waits. The salesman has the end of the rug in both hands.',('S04',1):'YANK. The rug shoots out and Pig Man goes up feet first, right across the shop sign.',
('S05',0):'One long rug, three customers in a line: Granny, the gym guy and Pig Man.',('S05',1):'He pulls once and all three go up at the same time.',
('S06',0):'He stands in the middle of his own rug and points at the fine print on his sign.',('S06',1):'Shrimp Detective pokes in from the side. The salesman looks at him.',('S06',2):'He is spaghetti before he can say anything.',('S06',3):'Meatballs and all, on a Persian. Then his hairpiece lands on top: his own rug.'}
SAY={('S02',0):'SALESMAN: Every rug...',('S02',1):'SALESMAN: ...pulled by hand!',('S04',0):'',('S04',1):'SOUND: a whip crack.  SALESMAN: We do the rest!',('S05',0):'SALESMAN: Group rates!',('S05',1):'SOUND: three screams.',('S06',0):'SALESMAN: All sales final!',('S06',1):'',('S06',2):'SOUND: BANG.',('S06',3):'SOUND: a wet slump, then a small flop.'}
P=[(s,i,t) for s in SHOTS for i,t in enumerate(s['board'])]; C=2; W,PH=768,432; TH=168; M=32; R=(len(P)+C-1)//C; TOP=150
im=Image.new('RGB',(C*(W+M)+M,TOP+R*(PH+TH+M)),(247,244,238)); d=ImageDraw.Draw(im); d.text((M,30),"RUG EXCHANGE",font=f('ExtraBold',58),fill=(178,28,20)); d.text((M,102),f"Storyboard. Commercial 2 for Shrimp Detective, Volume 1. {len(SHOTS)} shots, {TOTAL:.0f} seconds.",font=f('Medium',27),fill=(80,76,72))
for n,(s,i,t) in enumerate(P):
    x,y=M+n%C*(W+M),TOP+n//C*(PH+TH+M); p=Image.open(f"{D}{s['id']}/{min(round(s['s']*24),round(t*24)+1):04d}.png").convert('RGB').resize((W,PH),Image.LANCZOS); im.paste(draw(p,s['sup'],t),(x,y)); k=int(s['id'][1:]); many=len(s['board'])>1
    d.text((x,y+PH+14),f"{k}{'abcd'[i] if many else ''}. {s['name']}",font=f('Bold',29),fill=(178,28,20)); d.text((x+W,y+PH+20),f"{START[s['id']]:.1f} to {START[s['id']]+s['s']:.1f} s",font=f('Medium',22),fill=(110,105,100),anchor='ra')
    say=SAY.get((s['id'],i),s['say']); yy=y+PH+54
    if say: d.text((x,yy),say,font=f('SemiBold',25),fill=(28,26,24)); yy+=34
    for l in textwrap.wrap(CAP.get((s['id'],i),s['what']),58)[:2]: d.text((x,yy),l,font=f('Regular',25),fill=(70,66,62)); yy+=31
im.save(sys.argv[1]); print(im.size,TOTAL)
