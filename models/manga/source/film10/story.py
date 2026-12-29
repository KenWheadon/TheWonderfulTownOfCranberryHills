"""story.py OUT1.jpg OUT2.jpg : the storyboard on two pages, from finished stills"""
import bpy,sys,os,textwrap,glob; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,TOTAL
from PIL import Image,ImageDraw,ImageFont
D=os.path.expanduser('~/w/out/board/'); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; f=lambda w,s:ImageFont.truetype(I%w,s); C=3; W,PH=640,360; TH=138; M=28; CUT=18
COL=dict(office=(150,90,30),street=(40,80,140),title=(170,30,30)); PK=(205,20,105)
for p,(a,b) in enumerate(((0,CUT),(CUT,len(SHOTS)))):
    S=SHOTS[a:b]; R=(len(S)+C-1)//C; im=Image.new('RGB',(C*(W+M)+M,130+R*(PH+TH+M)),(244,241,234)); d=ImageDraw.Draw(im); d.text((M,26),'CRIME OF FASHION',font=f('ExtraBold',56),fill=(25,25,28))
    d.text((C*(W+M),56),f"Shrimp Detective vs the Fashion Police. {len(SHOTS)} shots, about {TOTAL//60:.0f} min {round(TOTAL%60/5)*5} s. Page {p+1} of 2: {('the case and the trap','the Fashion Police')[p]}.",font=f('Medium',25),fill=(90,88,84),anchor='ra')
    for i,s in enumerate(S):
        x,y=M+i%C*(W+M),130+i//C*(PH+TH+M); g=sorted(glob.glob(D+s['id']+'/*.png')); q=Image.open(g[len(g)//2]).convert('RGB').resize((W,PH),Image.LANCZOS); im.paste(q,(x,y)); c=PK if a+i+1>=19 and s['set']!='title' else COL[s['set']]
        d.rectangle((x,y+PH,x+W-1,y+PH+4),fill=c); d.text((x,y+PH+12),f"{a+i+1}. {s['name']}",font=f('Bold',25),fill=c); d.text((x+W,y+PH+17),f"{s['s']:.1f} s, {s['size'].lower()}",font=f('Medium',17),fill=(120,116,110),anchor='ra'); L=textwrap.wrap(s['what'],63); assert len(L)<=4,(s['id'],len(L))
        for j,l in enumerate(L): d.text((x,y+PH+46+j*25),l,font=f('Regular',20),fill=(60,58,55))
    im.save(sys.argv[1+p],quality=86); print(im.size)
