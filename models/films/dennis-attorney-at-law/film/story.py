"""story.py OUT.png : the storyboard, two pictures across so it reads on a phone"""
import bpy,sys,os,textwrap; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,TOTAL,START
from supers import draw
from PIL import Image,ImageDraw,ImageFont
D=os.path.expanduser('~/w/out/board/'); f=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
CAP={('S08',0):'He looks down at it. It was a good coat.',('S08',1):'Then he looks at us. Dennis goes on chewing.',('S03', 0): 'A ski mask on a stand. Dennis waits politely next to it.', ('S03', 1): 'The same picture one second later. He says nothing.', ('S04', 0): 'The crowbar, held like corn on the cob.', ('S04', 1): 'He holds what is left. He is a little rounder.', ('S05', 0): 'The getaway car, parked in court.', ('S05', 1): 'The camera rushes in low. Dennis stands in what is left of the car, wings out and much rounder.', ('S09', 0): 'He turns round and draws. Dennis still has some coat in his mouth.', ('S09', 1): 'He is spaghetti before he can swallow.', ('S09', 2): 'Meatballs and all. The card hops off its stand and lands on the pile: Dennis is Exhibit D.'}
SAY={('S08',0):'',('S03', 0): '', ('S03', 1): 'SOUND: chomp.', ('S04', 0): '', ('S04', 1): 'SOUND: crunch.', ('S05', 0): '', ('S05', 1): 'DENNIS: No evidence? I ate it!', ('S09', 0): '', ('S09', 1): 'SOUND: BANG.', ('S09', 2): 'SOUND: a wet slump, then a small tap.'}
P=[(s,i,t) for s in SHOTS for i,t in enumerate(s['board'])]; C=2; W,PH=768,432; TH=168; M=32; R=(len(P)+C-1)//C; TOP=150
im=Image.new('RGB',(C*(W+M)+M,TOP+R*(PH+TH+M)),(247,244,238)); d=ImageDraw.Draw(im); d.text((M,30),"DENNIS, ATTORNEY AT LAW",font=f('ExtraBold',58),fill=(178,28,20)); d.text((M,102),f"Storyboard, version 2. Commercial 3 for Shrimp Detective, Volume 1. {len(SHOTS)} shots, {TOTAL:.0f} seconds.",font=f('Medium',27),fill=(80,76,72))
for n,(s,i,t) in enumerate(P):
    x,y=M+n%C*(W+M),TOP+n//C*(PH+TH+M); p=Image.open(f"{D}{s['id']}/{min(round(s['s']*24),round(t*24)+1):04d}.png").convert('RGB').resize((W,PH),Image.LANCZOS); im.paste(draw(p,s['sup'],t),(x,y)); k=int(s['id'][1:]); many=len(s['board'])>1
    d.text((x,y+PH+14),f"{k}{'abcd'[i] if many else ''}. {s['name']}",font=f('Bold',29),fill=(178,28,20)); d.text((x+W,y+PH+20),f"{START[s['id']]:.1f} to {START[s['id']]+s['s']:.1f} s",font=f('Medium',22),fill=(110,105,100),anchor='ra')
    say=SAY.get((s['id'],i),s['say']); yy=y+PH+54
    for l in textwrap.wrap(say,54,break_long_words=False) if say else []: d.text((x,yy),l,font=f('SemiBold',25),fill=(28,26,24)); yy+=34
    for l in textwrap.wrap(CAP.get((s['id'],i),s['what']),58)[:2]: d.text((x,yy),l,font=f('Regular',25),fill=(70,66,62)); yy+=31
im.save(sys.argv[1]); print(im.size,TOTAL)
