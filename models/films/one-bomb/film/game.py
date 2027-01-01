"""the game on the giant screen: a 2 second loop, 48 pictures"""
import math,os
from PIL import Image,ImageDraw,ImageFont
O=os.path.dirname(os.path.abspath(__file__))+'/gen/game/'; os.makedirs(O,exist_ok=True); W,H,N=240,136,48
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',10)
for f in range(N):
    u=f/N; im=Image.new('RGB',(W,H),(70,170,245)); d=ImageDraw.Draw(im); 
    for y in range(H): d.line((0,y,W,y),fill=(60+y//2,150+y//2,250))
    for i in range(-1,4): x=i*120-u*60*2%120; d.ellipse((x,62,x+130,190),fill=(80,190,150))
    for i in range(-1,5): x=i*80-u*160%80; d.ellipse((x,86,x+90,190),fill=(40,150,90))
    for i in range(-1,4): x=i*96-u*96; d.ellipse((x+10,18,x+44,32),fill='white'); d.ellipse((x+22,11,x+38,30),fill='white')
    s=u*240
    for i in range(-1,33): x=i*16-s%16; d.rectangle((x,112,x+15,135),fill=(150,84,40)); d.rectangle((x,112,x+15,117),fill=(110,220,70)); d.line((x,118,x,135),fill=(110,58,28))
    for bx in(60,180,300,420): 
        x=bx-s; d.rectangle((x,94,x+17,111),fill=(235,150,30),outline=(120,60,10)); d.rectangle((x+5,99,x+12,106),fill=(255,220,90))
    for i in range(12):
        x=20+i*40-s; w=abs(math.cos(u*4*math.pi+i))*5+1
        if i%3!=1: d.ellipse((x-w,56,x+w,68),fill=(255,225,40),outline=(170,110,0))
    ph=(s-0)%120; j=30*math.sin(math.pi*min(1,max(0,(ph+5-0)/62))) if ph<60 else 0; j=max(0,j)+(0); x,y=62,111-j*1.15   # the hero: an orange fox-ish cube with a scarf
    d.rectangle((x-9,y-20,x+9,y-3),fill=(250,95,40),outline=(90,20,10)); d.polygon((x-9,y-20,x-8,y-27,x-2,y-20),fill=(250,95,40)); d.polygon((x+9,y-20,x+8,y-27,x+2,y-20),fill=(250,95,40)); d.rectangle((x+1,y-16,x+3,y-11),fill='black'); d.rectangle((x+6,y-16,x+8,y-11),fill='black'); d.rectangle((x-9,y-8,x+9,y-6),fill=(60,240,230)); d.line((x-9,y-7,x-20,y-9+3*math.sin(u*25)),fill=(60,240,230),width=3)
    l=3*math.sin(u*2*math.pi*8); d.rectangle((x-7+l,y-3,x-2+l,y),fill=(90,20,10)); d.rectangle((x+2-l,y-3,x+7-l,y),fill=(90,20,10))
    d.rectangle((0,0,W,12),fill=(20,20,40)); d.text((4,0),f'COINS {120+f//4}',font=F,fill=(255,225,60)); d.text((150,0),'BATTERY 100%',font=F,fill=(120,255,120))
    im.resize((960,544),0).save(O+f'{f:02d}.png')
