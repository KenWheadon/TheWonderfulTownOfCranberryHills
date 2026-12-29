import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from design import *
import qrcode
P=dict(teaser=257,thanks=259,note=261)
# ---- teaser: black page, Shrimp with an empty gun
im=blank(K); d=ImageDraw.Draw(im)
sc=dots((W,H),step=22,r=4,col=(60,60,60)); im.paste(sc,(0,0),sc)
d.text((W/2,330),'NEXT TIME IN CRANBERRY HILLS',font=BANG(96),fill=R,anchor='mm')
y=470
for t in ['Four hundred noise complaints.','Six shots. Reload. There are always more in the pocket.','Until there aren\'t.']:
    d.text((W/2,y),t,font=CB(58),fill=WH,anchor='mm'); y+=95
a=Image.open(ART+'shrimp.png').convert('RGBA'); a=a.crop(a.getbbox()); s_=min(1500/a.height,1700/a.width); a=a.resize((int(a.width*s_),int(a.height*s_)),Image.LANCZOS)
im.paste(a,(int(W/2-a.width/2),2330-a.height),a)      # fits between the top lines (to y 700) and the box
# the click
sfx=Image.new('RGBA',(900,400),(0,0,0,0)); sd=ImageDraw.Draw(sfx); sd.text((450,200),'カチッ',font=DELA(230),fill=WH,anchor='mm',stroke_width=14,stroke_fill=K)
sfx=sfx.rotate(12,resample=Image.BICUBIC,expand=True); im.paste(sfx,(1200,900),sfx)
d.text((1710,1370),'click',font=CI(54),fill=WH,anchor='mm')
box(im,(260,2370,1878,2610),fill=WH,w=12)
para(im,"What does a detective do when he can't shoot the problem?",300,2410,1538,BANG(84),fill=K,lead=1.1,align='center')
d.text((W/2,2690),'SHRIMP DETECTIVE WILL RETURN.',font=BANG(110),fill=R,anchor='mm')
d.text((W/2,2790),'Volume 2: Noise Complaint and Root Cause',font=CB(44),fill=WH,anchor='mm')      # clear of the page number box (y 2879)
num(im,P['teaser']); im.save(OUT+'teaser.png')

# ---- thank you, with the films' playlist
im=ging(); d=ImageDraw.Draw(im)
title(im,'CASE CLOSED.',W/2,330,230,rot=-3)
box(im,(220,620,1918,1620))
para(im,"Thank you for reading.",300,700,1538,BANG(110),fill=R,lead=1.0,align='center')
para(im,"Every case in this book started as a short animated film, and the films are free to watch. Scan the code and act natural.",320,880,1498,CB(64),lead=1.3,align='center')
q=qrcode.QRCode(border=2,box_size=20,error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data('https://youtube.com/playlist?list=PLNmQumVO6xuE'); q.make(fit=True)
qi=q.make_image(fill_color='black',back_color='white').convert('RGB'); qi=qi.resize((720,720),Image.NEAREST)
box(im,(W//2-400,1720,W//2+400,2520),w=12); im.paste(qi,(W//2-360,1760))
d.text((W/2,2600),'THE FILMS: YOUTUBE PLAYLIST',font=BANG(70),fill=K,anchor='mm',stroke_width=10,stroke_fill=WH)
art(im,'plate-hydrant',1700,2860,w=520); art(im,'plate-clown',440,2860,w=520)
num(im,P['thanks']); im.save(OUT+'thanks.png')

# ---- author's note
im=ging(); d=ImageDraw.Draw(im)
title(im,"AUTHOR'S NOTE",W/2,300,220,rot=-2)
box(im,(220,560,1918,2600))
txt=["This book started with a simple question. What if a detective solved every crime, and none of them were crimes?",
"Shrimp doesn't look for clues. He looks at a fire hydrant, decides it's up to something, and makes dinner. I like him because he is never in doubt and never right.",
"These six stories began as short animated films. Every panel you just read is a new photograph taken inside one of those 3D scenes, then turned into ink. If a street looks familiar from one chapter to the next, that's because it really is the same street. Shrimp has shot most of it.",
"Thank you for reading. You're free to go. For now."]
y=650
for t in txt: y=para(im,t,320,y,1498,CB(60),lead=1.36)+50
d.text((1780,y+30),'Ken',font=BANG(130),fill=R,anchor='rm')
art(im,'hydrant',1760,2560,h=520)
num(im,P['note']); im.save(OUT+'note.png')
