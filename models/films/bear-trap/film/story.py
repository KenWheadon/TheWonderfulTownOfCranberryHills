"""AD=trap [FINAL=1] story.py OUT.jpg : the storyboard of the film, two pictures across so it reads on a phone. FINAL=1 takes the pictures of the finished film"""
import bpy,sys,os,re,textwrap; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,TOTAL,START,AD
import supers
from PIL import Image,ImageDraw,ImageFont
D=os.path.expanduser('~/w/out/')+f'{AD}/{"hd/draft" if os.environ.get("FINAL") else "board"}/'; f=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
HEAD=('BEAR TRAP','Dry Eye Eel breaks into the Gummy Bear Emporium. The guy has set a trap.')
CAP={
 ('S02',0):('He puts one yellow gummy bear on a velvet cushion.',''),('S02',1):('The camera tilts up. There is a cage hanging over it.','GUY: Come and get it.'),
 ('S05',0):('His neck comes out of the wall. And out. The guy has to duck.','SOUND: a long, dry slither.'),('S05',1):('It goes across the whole shop, and stops a little short of the gummy bear.','SOUND: sniff.'),
 ('S06',0):('The head waits where it is. Behind it the rest of him dives through the hole.','SOUND: a thump.'),('S06',1):('He walks up under his own head.','SOUND: sneakers.'),
 ('S07',0):('He eats it.','SOUND: a small gulp.'),('S07',1):('He thinks about it.','DRY EYE EEL: Lemon.'),
 ('S09',0):('The guy jumps up behind the counter.','GUY: I got you!'),('S09',1):('They have both had a good night.','DRY EYE EEL: I got lemon.'),
 ('S11',0):('He puts the key in his last jar of gummy bears.',''),('S11',1):('As deep as his arm goes.','GUY: Nobody gets these.'),
 ('S13',0):('He sits down to keep an eye on him.',"GUY: I'm watching you."),('S13',1):('The head slides out past him, toward the jar. Then it slides back.','GUY: Hey!'),
 ('S20',0):('He sits there, happy, with his eyes shut. Behind him a very long neck goes by.','GUY: Green.'),('S20',1):('It is on its way to the jar. It stops to help.','DRY EYE EEL: Not a flavor.'),
 ('S21',0):('His head is in the jar.','GUY (not in the picture): Lime!'),('S21',1):('One after another, lumps of gummy bear go along his neck.','DRY EYE EEL: Mm hmm.'),
 ('S22',0):('The jar is empty. At the bottom is the key.',''),('S22',1):('He takes it in his teeth.','SOUND: a small clink.'),
 ('S25',0):('His neck comes round in a loop, back to the lock on his own cage.','SOUND: click.'),('S25',1):('The door swings open.','SOUND: squeak.'),
 ('S26',0):('The guy is still tasting. There is nobody in the cage. The rest of Dry Eye Eel has already gone home.','GUY: Pineapple. Grape.'),('S26',1):('Then the head goes too, like a tape measure.','SOUND: a very long zip.'),
 ('S27',0):('The poster drops back, perfectly straight.','SOUND: a very neat flap.'),('S27',1):('He opens his eyes.',''),
 ('S29',0):('He looks into the jar for a while.',''),('S29',1):('Then he shuts his eyes, and starts to smile.','GUY: Cherry.')}
P=[(s,i,t) for s in SHOTS for i,t in enumerate(s['board'])]; C=2; W,PH=768,432; TH=196; M=32; R=(len(P)+C-1)//C; TOP=196
im=Image.new('RGB',(C*(W+M)+M,TOP+R*(PH+TH+M)+70),(247,244,238)); d=ImageDraw.Draw(im); d.text((M,26),HEAD[0],font=f('ExtraBold',58),fill=(178,28,20)); d.text((M,102),HEAD[1],font=f('SemiBold',29),fill=(60,56,52)); d.text((M,144),f"Storyboard. {len(SHOTS)} shots, about {TOTAL:.0f} seconds.",font=f('Medium',27),fill=(80,76,72))
for n,(s,i,t) in enumerate(P):
    x,y=M+n%C*(W+M),TOP+n//C*(PH+TH+M); fp=f"{D}{s['id']}/{min(round(s['s']*24),round(t*24)+1):04d}.png"; p=Image.open(fp).convert('RGB').resize((W,PH),Image.LANCZOS); im.paste(supers.draw(p,s['sup'],t),(x,y)); k=int(s['id'][1:]); many=len(s['board'])>1
    d.text((x,y+PH+14),f"{k}{'abcd'[i] if many else ''}. {s['name']}",font=f('Bold',29),fill=(178,28,20)); d.text((x+W,y+PH+20),f"{START[s['id']]:.1f} to {START[s['id']]+s['s']:.1f} s",font=f('Medium',22),fill=(110,105,100),anchor='ra')
    what,say=CAP.get((s['id'],i),(s['what'],s['say'])); yy=y+PH+54; k=0
    for l in [l for q in re.split(r' (?=(?:GUY|DRY EYE EEL):)',say) for l in textwrap.wrap(q,54,break_long_words=False)] if say else []: d.text((x,yy),l,font=f('SemiBold',25),fill=(28,26,24)); yy+=33; k+=1
    L=textwrap.wrap(what,60); 
    if len(L)>4-k: print('LONG',s['id'],i,len(L),k)
    for l in L: d.text((x,yy),l,font=f('Regular',25),fill=(70,66,62)); yy+=31
im.save(sys.argv[1],quality=90); print(AD,im.size,round(TOTAL,1))
