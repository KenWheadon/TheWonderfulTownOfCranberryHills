"""story.py OUT.jpg : the storyboard sheet, one finished picture from every shot"""
import bpy,sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
os.chdir('~/w'); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; A=ImageFont.truetype(I%'Bold',19); B=ImageFont.truetype(I%'Regular',16); W,h,T=480,270,100; R=(len(SHOTS)+3)//4; o=Image.new('RGB',(4*(W+16)+16,R*(h+T)+70),(250,246,238)); d=ImageDraw.Draw(o); d.text((16,18),'HOLD THE PASTRAMI',font=ImageFont.truetype(I%'ExtraBold',32),fill=(60,14,10))
PICK=dict(S02=3.9,S14=2.3,S15=1.9,S21=1.55,S22=1.1,S05=1.2,S18=1.9,S12=1.4,S20=1.2,S08=1.2,S19=2.0,S03=3.)      # the moment that tells the shot
for i,s in enumerate(SHOTS):
    t=PICK.get(s['id'],s['board'][-1]); x,y=16+i%4*(W+16),70+i//4*(h+T); f=f"{min(round(t*24)+1,round(s['s']*24)):04d}"; q=f"out/title/{s['id']}_{f}.png"; q=q if os.path.exists(q) else f"out/draft/{s['id']}/{f}.png"
    o.paste(Image.open(q).convert('RGB').resize((W,h)),(x,y)); d.text((x,y+h+5),f"{s['id']}  {s['name']}",font=A,fill=(40,20,16)); L=[]; c=''
    for w in s['what'].split():
        if d.textlength(c+' '+w,font=B)>W: L.append(c); c=w
        else: c=(c+' '+w).strip()
    for j,l in enumerate((L+[c])[:3]): d.text((x,y+h+30+19*j),l,font=B,fill=(80,60,54))
o.save(sys.argv[1],quality=88)
