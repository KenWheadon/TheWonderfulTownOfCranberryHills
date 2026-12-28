"""story.py OUT.jpg : the storyboard of the final cut, one picture per cut, from the finished pictures"""
import sys,glob,os,textwrap; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from edit import EDL,TOTAL
from PIL import Image,ImageDraw,ImageFont
I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; f=lambda w,s:ImageFont.truetype(I%w,s); W,PH,TH,M,C=384,216,64,16,4
CAP=['"Tonight, I read a lovely book."','"By candlelight."','"We are out of matchbooks."','"And it\'s so dark in here."','Title. "Do you have a matchbook?"','"I have a lighter."','WHOOMPH.','Smoking. "No ambiance."','"It\'s a blowtorch, dear."','FWOOSH. Toad flies.','"So close."','"We\'ll light ANYTHING on fire!"','The whole crew goes off.','Kevin is on fire.','"Thanks, Chief!"','"For the ambiance."','"Those are dangerous."','"Hotel."','The bowl. A choir.','"Matchbooks."','"Matchbooks are for guests."','Fat Rat grabs one.','"They took the ambiance."','CHASE.','Police and clerk.','Fire department, helping.','Past the snail.','One match. Silence.','"Ambiance."','"Nobody paid for the hotel."']
assert len(CAP)==len(EDL)
R=-(-len(EDL)//C); im=Image.new('RGB',(C*(W+M)+M,80+R*(PH+TH+M)),(244,241,234)); d=ImageDraw.Draw(im)
d.text((M,16),'MOOD LIGHTING',font=f('ExtraBold',36),fill=(25,25,28)); d.text((M+500,32),f'{len(EDL)} shots, about {TOTAL+3:.0f} seconds',font=f('Medium',20),fill=(90,88,84))
for i,x in enumerate(EDL):
    px,py=M+i%C*(W+M),80+i//C*(PH+TH+M)
    p=os.path.expanduser(f"~/w/out/draft/{x['s']}/{x['f0']+x['n']//2+1:04d}.png")
    im.paste(Image.open(p).convert('RGB').resize((W,PH),Image.LANCZOS),(px,py)); c=(176,30,24); d.rectangle((px,py+PH,px+W-1,py+PH+4),fill=c)
    d.text((px,py+PH+10),f"{i+1}. {CAP[i]}",font=f('Bold',17),fill=(30,28,26)); d.text((px+W,py+PH+36),f"{x['len']:.1f} s",font=f('Medium',14),fill=(120,116,110),anchor='ra')
im.save(sys.argv[1],quality=85); print(im.size)
