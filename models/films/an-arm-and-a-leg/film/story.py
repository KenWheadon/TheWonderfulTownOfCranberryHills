"""story.py: the storyboard sheets, one picture per shot, with what is said and how long it runs."""
import sys,os,textwrap; H=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,H+'/film')
from PIL import Image,ImageDraw,ImageFont
from shots import SHOTS,START,TOTAL
F=lambda s,b=0: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
B=os.environ.get('BOARD',H+'/out/board'); W,PH,G,TX=620,349,26,132; C=4; n=len(SHOTS); R=-(-n//C); TOP=120
S=Image.new('RGB',(C*W+(C+1)*G,TOP+R*(PH+TX+G)+G),(250,247,240)); d=ImageDraw.Draw(S)
d.text((G,26),'AN ARM AND A LEG',font=F(46,1),fill=(20,20,20)); d.text((G+560,44),'Pancake Man, Gold Suit Man, Nelson next door.   %d shots, %d:%02d'%(n,TOTAL//60,TOTAL%60),font=F(24),fill=(90,80,70))
for i,s in enumerate(SHOTS):
    x=G+i%C*(W+G); y=TOP+i//C*(PH+TX+G); f=f"{B}/{s['id']}"; q=sorted(os.listdir(f)); fr=[min(round(s['s']*24),round(t*24)+1) for t in s['board']]; im=Image.open(f"{f}/{fr[-1]:04d}.png").convert('RGB').resize((W,PH),Image.LANCZOS)
    S.paste(im,(x,y)); d.rectangle((x,y,x+W-1,y+PH-1),outline=(30,30,30),width=2); d.text((x,y+PH+6),f"{i+1}. {s['name']}",font=F(20,1),fill=(20,20,20)); t=f"{s['size']}, {s['s']:.1f} s"; d.text((x+W-d.textlength(t,font=F(16)),y+PH+9),t,font=F(16),fill=(120,105,90))
    for k,l in enumerate(textwrap.wrap(s['what'],66)[:4]): d.text((x,y+PH+36+k*22),l,font=F(17),fill=(50,45,40))
S.save(sys.argv[1],quality=88); print(S.size)
