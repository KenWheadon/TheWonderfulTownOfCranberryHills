import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from design import *
# ---- page 1: title page
im=blank(); d=ImageDraw.Draw(im)
g=ging().crop((0,0,W,520)); im.paste(g,(0,H-520)); d.line((0,H-520,W,H-520),fill=K,width=12)
title(im,'SHRIMP DETECTIVE',W/2,430,250,rot=-3)
d.text((W/2,700),'EVERYTHING IS A CRIME',font=BANG(120),fill=R,anchor='mm')
d.text((W/2,820),'VOLUME 1',font=CB(64),fill=K,anchor='mm')
art(im,'spine-shrimp',W/2,2400,h=1440)
d.text((W/2,2470),'BY KEN WHEADON',font=BANG(96),fill=K,anchor='mm')
# evidence tag to sign at conventions
tag=Image.new('RGBA',(1250,330),(0,0,0,0)); td=ImageDraw.Draw(tag)
td.polygon([(60,0),(1250,0),(1250,330),(60,330),(0,165)],fill=WH,outline=K); td.line([(60,0),(1250,0),(1250,330),(60,330),(0,165),(60,0)],fill=K,width=10)
td.ellipse((70,140,110,180),outline=K,width=8)
td.text((160,52),'EVIDENCE',font=BANG(78),fill=R); td.text((560,66),'THIS COPY WAS HANDLED BY:',font=CB(42),fill=K)
td.line((160,262,1200,262),fill=K,width=5)
tag=tag.resize((1080,285),Image.LANCZOS).rotate(-4,resample=Image.BICUBIC,expand=True); im.paste(tag,(int(W/2-tag.width/2),2610),tag)
im.save(OUT+'title.png')

# ---- page 2: copyright and credits
im=blank(); d=ImageDraw.Draw(im)
art(im,'stool',W/2,1200,h=520)
d.text((W/2,1270),'The stool was innocent.',font=CI(38),fill=K,anchor='mm')
y=1420
d.text((300,y),'SHRIMP DETECTIVE: EVERYTHING IS A CRIME',font=BANG(64),fill=K); y+=90
d.text((300,y),'Volume 1. First edition.',font=CB(40),fill=K); y+=90
T=[('© 2026 Ken Wheadon. All rights reserved.',CB(40)),
   ('The Wonderful Town of Cranberry Hills, Shrimp Detective, and all characters, names and designs in this book are trademarks of Ken Wheadon.',CB(36)),
   ('No part of this book may be copied, stored or shared in any form without written permission from the author, except for short quotes in a review.',CB(36)),
   ('This is a work of fiction. Any resemblance to real shrimp is a crime.',CI(36)),
   ('',None),
   ('Motion capture data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217.',CB(32)),
   ('Human models: MakeHuman community (CC0). Scenery and props: Poly Haven (CC0). Lettering: Comic Neue, Bangers, Dela Gothic One and Yuji Boku (SIL Open Font License).',CB(32)),
   ('Brand names in the jokes belong to their owners, who have not endorsed this book.',CB(32))]
for t,fn in T:
    if not t: y+=40; continue
    y=para(im,t,300,y,1540,fn)+26
d.line((300,y+30,1840,y+30),fill=R,width=8)
im.save(OUT+'copyright.png')
