"""AD=mel|din|sho [FINAL=1] story.py OUT.jpg : the storyboard of one commercial, two pictures across so it reads on a phone. FINAL=1 takes the pictures of the finished film"""
import bpy,sys,os,textwrap; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,TOTAL,START,AD
import supers
from PIL import Image,ImageDraw,ImageFont
D=f'~/w/out/{AD}/{"hd/draft" if os.environ.get("FINAL") else "board"}/'; f=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
HEAD=dict(dco=('DRY CLEAN ONLY','Pig Man wants one tracksuit from Tracksuit Suits. The shop is dry clean only, and so are the customers.'),
 mel=('MELIKOI, ALSO A DETECTIVE','Commercial 1 for Shrimp Detective, Volume 3. Shrimp Detective turns Melikoi into spaghetti.'),
 din=("DOREEN'S DINER",'Commercial 2 for Shrimp Detective, Volume 3. Melikoi turns Shrimp Detective into spaghetti.'),
 trk=('TRACKSUIT SUITS','A commercial for Shrimp Detective, Volume 3. Shrimp Detective turns the Tracksuit Crab into spaghetti.'),
 sho=('SOLE MATES SHOES','Commercial 3 for Shrimp Detective, Volume 3. They both turn the salesman into spaghetti.'))[AD]
CAP=dict(
 dco={('S11',0):('Pig Man is back from the car wash in a shower cap, spotless.','DRY EYE EEL: Clean.'),('S11',1):('One drop leaves his nose. Dry Eye Eel watches it all the way to the floor.','SOUND: plink. DRY EYE EEL: Not dry.'),
  ('S18',0):('Pig Man comes back into the shop along the ceiling rail, on a hanger, in plastic, pressed.','SOUND: squeak, squeak, squeak.'),('S18',1):('He stops. He swings. Nobody says anything.','SOUND: clunk.'),
  ('S21',0):('He points right at us.','TRACKSUIT CRAB: NOW you need a tracksuit!'),('S21',1):('And he zips us into one.','SOUND: zzzip.'),
  ('S22',0):('Pig Man has his tracksuit. He is wearing it, on his hanger, on the rail.',"PIG MAN: I'm a customer."),('S22',1):('Dry Eye Eel has checked.',"DRY EYE EEL: You're on a hanger."),
  ('S25',0):('They talk across him.','GRANNY: How much?'),('S25',1):('Her purse clicks open. Pig Man hears it.','DRY EYE EEL: Nineteen dollars.'),
  ('S28',0):('Pig Man walks out in his new tracksuit, tag and all.','SOUND: footsteps. No squelch.'),('S28',1):('He is carrying himself, by his own hanger.','SOUND: the shop bell.')},
 mel={('S03',0):('A client puts her handbag on his desk.',''),('S03',1):('His eyes light up.','SOUND: zap.'),('S03',2):('The handbag is spaghetti.','SOUND: a wet slump.'),
  ('S05',0):('Another client. Her husband has already walked in behind her.','MELIKOI: Missing husband?'),('S05',1):('ZAP.','SOUND: zap.'),('S05',2):('He points at the pile, very pleased.','MELIKOI: Found him!'),
  ('S06',0):('He leans on his statue of Shrimp Detective.','MELIKOI: Same hat!'),('S06',1):('The pictures on the wall are all of him, too.','MELIKOI: Same coat!'),('S06',2):('He pats the statue.','MELIKOI: Way cooler!'),('S06',3):('The music stops. The statue turns its head. It was never a statue.','SOUND: nothing at all.'),
  ('S07',0):('The gun is already up.',''),('S07',1):('He is spaghetti before he can explain.','SOUND: BANG.'),('S07',2):('His hat lands on top, price tag and all.','SOUND: a wet slump, then a small flop.')},
 din={('S05',0):('The camera races along the counter, past the bee man and Granny, who is asleep.','DOREEN: Slow food.'),('S05',1):('It stops at a customer who has waited so long that he has cobwebs.','DOREEN: Slower service.'),
  ('S06',0):('The menu goes down. It is Shrimp Detective. The music stops.','SHRIMP DETECTIVE: I ordered spaghetti. Yesterday.'),('S06',1):('The gun comes up.',"SHRIMP DETECTIVE: That's a crime."),
  ('S09',0):('The beams go right past Doreen, who does not look up.','SOUND: zap.'),('S09',1):('Shrimp Detective gets his spaghetti.','SOUND: a splat.'),('S09',2):('He lands on a plate. His hat lands on him.','SOUND: a wet slump, then a small flop.')},
 trk={('S01',0):('A whole rail of tracksuits bursts open.','SOUND: crash.'),('S01',1):('Behind it is the Tracksuit Crab.','CRAB: Tracksuit Suits!'),
  ('S02',0):('With him is his business partner. Keep an eye on the middle mannequin.','CRAB: We LOVE tracksuits!'),('S02',1):('Dry Eye Eel does not move at all.','EEL: Dry clean only.'),
  ('S03',0):('He grabs at the camera.','CRAB: And YOU need a tracksuit!'),('S03',1):('He zips us into one, right over the lens.','SOUND: zzzip.'),
  ('S04',0):('He holds up one gummy bear.','CRAB: Come in today, and you might get a gummy bear!'),('S04',1):('Behind him, Dry Eye Eel is hoovering them down.',"CRAB: If we don't eat them first!"),
  ('S06',0):('The music stops. The jar is empty.',''),('S06',1):('He closes his eyes and imagines one.','EEL: Gummy bear.'),
  ('S08',0):('Eyes still shut, he leans in very slowly to bite the bear that is not there.',''),('S08',1):('The mannequin has a gun. It was never a mannequin.','SOUND: nothing at all. BANG.'),('S08',2):('The crab is spaghetti. His tracksuit lands on top.','SOUND: a wet slump, then a flop.'),('S08',3):('Dry Eye Eel has noticed nothing. He is still leaning in.',''),
  ('S10',0):('Eyes still shut, he comes up with a mouthful and slurps it in.','SOUND: slurp.'),('S10',1):('He chews. He thinks about the flavour.','EEL: Crab.')},
 sho={('S01',0):('A wall of shoeboxes bursts open.','SOUND: crash.'),('S01',1):('Behind it is a salesman in tears, hugging one red shoe.','SELLER: Sole Mates Shoes!'),
  ('S05',0):('The two red shoes, tied together with one bow.','SELLER: Tied for life!'),('S05',1):('Then the rest of them falls over, one to each side.','SOUND: two thuds.'),
  ('S06',0):('A game show. Two curtains.','SELLER: And YOUR sole mate... is HIM!'),('S06',1):('One red shoe each. The music stops. They look at the shoes, and then at each other.','SOUND: nothing at all.'),
  ('S07',0):('They both step out. They have never agreed on anything before.',''),('S07',1):('A bullet and two eye beams, at the same moment.','SOUND: BANG and ZAP.'),('S07',2):('A double portion. A heart lands on top.','SOUND: a wet slump, then a small flop.'),
  ('S08',0):('He tells us what this was.','SHRIMP DETECTIVE: Matchmaking is a crime.'),('S08',1):('Melikoi tries his foot.','MELIKOI: They do fit, though.')})[AD]
P=[(s,i,t) for s in SHOTS for i,t in enumerate(s['board'])]; C=2; W,PH=768,432; TH=196; M=32; R=(len(P)+C-1)//C; TOP=196
im=Image.new('RGB',(C*(W+M)+M,TOP+R*(PH+TH+M)+70),(247,244,238)); d=ImageDraw.Draw(im); d.text((M,26),HEAD[0],font=f('ExtraBold',58),fill=(178,28,20)); d.text((M,102),HEAD[1],font=f('SemiBold',29),fill=(60,56,52)); d.text((M,144),f"Storyboard. {len(SHOTS)} shots, about {TOTAL:.0f} seconds.",font=f('Medium',27),fill=(80,76,72))
for n,(s,i,t) in enumerate(P):
    x,y=M+n%C*(W+M),TOP+n//C*(PH+TH+M); fp=f"{D}{s['id']}/{min(round(s['s']*24),round(t*24)+1):04d}.png"; p=Image.open(fp).convert('RGB').resize((W,PH),Image.LANCZOS); im.paste(supers.draw(p,s['sup'],t),(x,y)); k=int(s['id'][1:]); many=len(s['board'])>1
    d.text((x,y+PH+14),f"{k}{'abcd'[i] if many else ''}. {s['name']}",font=f('Bold',29),fill=(178,28,20)); d.text((x+W,y+PH+20),f"{START[s['id']]:.1f} to {START[s['id']]+s['s']:.1f} s",font=f('Medium',22),fill=(110,105,100),anchor='ra')
    what,say=CAP.get((s['id'],i),(s['what'],s['say'])); yy=y+PH+54; k=0
    for l in textwrap.wrap(say,54,break_long_words=False) if say else []: d.text((x,yy),l,font=f('SemiBold',25),fill=(28,26,24)); yy+=33; k+=1
    L=textwrap.wrap(what,60); 
    if len(L)>4-k: print('LONG',s['id'],i,len(L),k)
    for l in L: d.text((x,yy),l,font=f('Regular',25),fill=(70,66,62)); yy+=31
im=im.crop((0,0,im.width,im.height-60))
im.save(sys.argv[1],quality=90); print(AD,im.size,round(TOTAL,1))
