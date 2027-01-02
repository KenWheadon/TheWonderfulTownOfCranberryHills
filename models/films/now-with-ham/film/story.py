"""story.py OUT.jpg : the storyboard page, two pictures across so that it reads on a phone. FINAL=1 takes the pictures of the finished film"""
import bpy,sys,os,textwrap; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,TOTAL,START
import supers,card as C
from PIL import Image,ImageDraw,ImageFont
D=H+('/../out/draft/' if os.environ.get('FINAL') else '/../out/board/'); f=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
CAP={('S01',0):('Dark. A spotlight slams on. Bernard owns the place, and he takes this very seriously.','BERNARD, singing: Chez Bernard!'),('S01',1):('Gold Suit Man pops out from behind him. One guest is waiting in the dark at the back.','BERNARD, singing: Now with HAM!'),
 ('S05',0):('The big dance number. They kick.','BERNARD, singing: Arm or leg!'),('S05',1):('On the second kick his leg flies off at the camera. He does not mind at all.','BERNARD, singing: Cold or hot!'),
 ('S07',0):('He dips the leg across the nearest table and holds the big last note.','BERNARD, singing: FLOOOP!'),('S07',1):('The spotlight slides over to see who got the leg. The music stops dead.','SOUND: nothing at all.'),
 ('S08',0):('He looks at the shoe on his plate. The camera stands still for the first time.','SHRIMP DETECTIVE: No spaghetti.'),('S08',1):('The gun comes up. Click. Half a second of silence.',"SHRIMP DETECTIVE: That's a crime."),
 ('S09',0):('He shoots the ham, not the man.','SOUND: BANG.'),('S09',1):("The leg is spaghetti again, in the owner's arms. The shoe lands on top.",'SOUND: a long, wet flop.')}
P=[(s,i,t) for s in SHOTS for i,t in enumerate(s['board'])]; K=2; W,PH=768,432; TH=196; M=32; R=(len(P)+K-1)//K; TOP=196; im=Image.new('RGB',(K*(W+M)+M,TOP+R*(PH+TH+M)+24),(247,244,238)); d=ImageDraw.Draw(im)
d.text((M,26),C.TITLE.upper(),font=f('ExtraBold',58),fill=(178,28,20)); d.text((M,102),C.SUB+'.',font=f('SemiBold',29),fill=(60,56,52)); d.text((M,144),f"Storyboard. {len(SHOTS)} shots, about {TOTAL:.0f} seconds. Shots 1 to 7 are one song, and every cut is on the beat.",font=f('Medium',27),fill=(80,76,72))
for n,(s,i,t) in enumerate(P):
    x,y=M+n%K*(W+M),TOP+n//K*(PH+TH+M); p=Image.open(f"{D}{s['id']}/{min(round(s['s']*24),round(t*24)+1):04d}.png").convert('RGB').resize((W,PH),Image.LANCZOS); im.paste(supers.draw(p,s['sup'],t),(x,y)); k=int(s['id'][1:]); many=len(s['board'])>1
    d.text((x,y+PH+14),f"{k}{'abcd'[i] if many else ''}. {s['name']}",font=f('Bold',29),fill=(178,28,20)); d.text((x+W,y+PH+20),f"{START[s['id']]:.1f} to {START[s['id']]+s['s']:.1f} s",font=f('Medium',22),fill=(110,105,100),anchor='ra'); what,say=CAP.get((s['id'],i),(s['what'],s['say'])); yy=y+PH+54; q=0
    for l in textwrap.wrap(say,54,break_long_words=False) if say else []: d.text((x,yy),l,font=f('SemiBold',25),fill=(28,26,24)); yy+=33; q+=1
    L=textwrap.wrap(what,60)
    if len(L)>4-q: print('LONG',s['id'],i,len(L),q)
    for l in L: d.text((x,yy),l,font=f('Regular',25),fill=(70,66,62)); yy+=31
im.save(sys.argv[1],quality=90); print(im.size,round(TOTAL,2)); [print(s['id'],round(START[s['id']],2)) for s in SHOTS]
