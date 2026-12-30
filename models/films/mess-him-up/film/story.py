"""story.py OUT.jpg : the storyboard sheet, one picture from every shot"""
import bpy,sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
os.chdir(os.path.dirname(H)); F=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s); A,B=F('Bold',20),F('Regular',17); W,h,T=480,270,152; R=(len(SHOTS)+3)//4; TOP=108; o=Image.new('RGB',(4*(W+16)+16,TOP+R*(h+T)+4),(250,246,238)); d=ImageDraw.Draw(o); INK,RED=(40,20,30),(160,20,10)
sec=round(sum(s['s'] for s in SHOTS)); d.text((16,14),'MESS HIM UP',font=F('ExtraBold',42),fill=RED); d.text((340,34),f"The Wonderful Town of Cranberry Hills   |   storyboard, {len(SHOTS)} shots, about {sec//60} min {sec%60} s",font=B,fill=INK); d.text((16,68),'A fist fight between a pianist with spaghetti for hands and a very polite frog. The only one who is taking it seriously is a man who happened to walk past.',font=B,fill=(90,66,72))
PICK=dict(S09=0,S11=0,S14=0,S23=1,S25=0,S28=0,S27=1,S06=1,S24=1)
def wrap(t,f,w):
    L=[];c=''
    for q in t.split():
        if d.textlength((c+' '+q).strip(),font=f)>w: L.append(c); c=q
        else: c=(c+' '+q).strip()
    return L+[c]
for i,s in enumerate(SHOTS):
    t=s['board'][min(PICK.get(s['id'],-1),len(s['board'])-1)]; x,y=16+i%4*(W+16),TOP+i//4*(h+T); f=f"{min(round(t*24)+1,round(s['s']*24)):04d}"; im=Image.open(f"out/board/{s['id']}/{f}.png").convert('RGB').resize((W,h),Image.LANCZOS)
    o.paste(im,(x,y)); d.text((x,y+h+6),f"{i+1}  {s['name']}",font=A,fill=INK); d.text((x+W,y+h+9),f"{s['s']:.1f} s",font=B,fill=(140,120,124),anchor='ra'); L=wrap(s['what'],B,W)
    if len(L)>6: print('too long',s['id'],len(L))
    for j,l in enumerate(L[:6]): d.text((x,y+h+32+20*j),l,font=B,fill=(84,62,68))
o.save(sys.argv[1],quality=86); print(o.size)
