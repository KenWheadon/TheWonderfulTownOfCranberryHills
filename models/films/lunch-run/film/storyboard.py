import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import film as lr
from PIL import Image,ImageDraw,ImageFont
F=lambda n,w:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf'%w,n)
OUT=sys.argv[1]; W=560; H=315; G=26; C=4; P=[]
SAY=dict(p1='SANDWICH! TODAY ONLY!',p2='Woo-hoo-hoo!',p3='BREAD!',p4='BREAD!',p5='MUSTARD!',d1="Where's the meat?",p6='OHHH.',p7="I'm the ham!",p8='HNNNGH!',p10='One sandwich.',p11='TWO me!',v1="I'm vegetarian.")
n=0
for s in lr.SHOTS:
    n+=1
    for i,t in enumerate(s['board']):
        f=min(round(s['s']*24),round(t*24)+1); P.append((f"~/w/out/final/{s['id']}/{f:04d}.png",f'{n}{"abc"[i] if len(s["board"])>1 else ""}',s['title'] if i==0 else '',('"'+' '.join(SAY[v[0]] for v in s['vo'])+'"' if s['vo'] and i==0 else s['text'] if i==0 else '')))
rows=-(-len(P)//C); T=H+74; im=Image.new('RGB',(C*(W+G)+G,130+rows*(T+G)),(250,246,238)); d=ImageDraw.Draw(im); d.text((G,34),'Tandem Pig: Lunch Run',font=F(52,'ExtraBold'),fill=(40,30,26)); d.text((G+640,56),f'{len(lr.SHOTS)} shots, {round(lr.TOTAL)} seconds',font=F(28,'Medium'),fill=(130,110,96))
for k,(p,a,b,c) in enumerate(P):
    x=G+(k%C)*(W+G); y=120+(k//C)*(T+G); m=Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS); im.paste(m,(x,y)); d.text((x,y+H+8),a+('  '+b if b else ''),font=F(22,'Bold'),fill=(40,30,26)); d.text((x,y+H+38),c,font=F(19,'Medium'),fill=(176,58,36) if c.startswith('"') else (110,96,86))
im.save(OUT,quality=88); print(im.size,len(P))
