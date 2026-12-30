"""story.py OUT.jpg : the storyboard sheet, one picture from every shot (finished pictures when there are any, else the board's)"""
import bpy,sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
os.chdir(os.path.dirname(H)); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; F=lambda w,s:ImageFont.truetype(I%w,s); A,B,SB=F('Bold',20),F('Regular',17),F('SemiBold',17); W,h,T=480,270,120; R=(len(SHOTS)+3)//4; TOP=104; o=Image.new('RGB',(4*(W+16)+16,TOP+R*(h+T)+4),(250,246,238)); d=ImageDraw.Draw(o); INK,RED=(40,20,30),(150,8,40)
sec=round(sum(s['s'] for s in SHOTS)); d.text((16,16),"ARM'S LENGTH",font=F('ExtraBold',40),fill=RED); d.text((330,34),f"The Wonderful Town of Cranberry Hills   |   storyboard, {len(SHOTS)} shots, about {sec//60} min {sec%60} s   |   with Business Meh and Todd",font=B,fill=INK); d.text((16,68),'For Business Meh, anything an arm away is too far. He would like to return the thing that fixes this.',font=B,fill=(90,66,72))
PICK={}
def wrap(t,f,w):
    L=[];c=''
    for q in t.split():
        if d.textlength((c+' '+q).strip(),font=f)>w: L.append(c); c=q
        else: c=(c+' '+q).strip()
    return L+[c]
for i,s in enumerate(SHOTS):
    t=PICK.get(s['id'],s['board'][-1]); x,y=16+i%4*(W+16),TOP+i//4*(h+T); f=f"{min(round(t*24)+1,round(s['s']*24)):04d}"; q=f"out/title/{s['id']}_{f}.png"
    for q in(q,f"out/draft/{s['id']}/{f}.png",f"out/board/{s['id']}/{f}.png"):
        if os.path.exists(q): break
    im=Image.open(q).convert('RGB').resize((W,h),Image.LANCZOS)
    if s.get('cap') and 'title/' not in q:
        e=ImageDraw.Draw(im); [e.text((W/2,h-14-24*j),c[0],font=SB,fill=(255,226,90),anchor='ms',stroke_width=2,stroke_fill='black') for j,c in enumerate(s['cap'])]
    o.paste(im,(x,y)); d.text((x,y+h+6),f"{i+1}  {s['name']}",font=A,fill=INK); d.text((x+W,y+h+9),f"{s['s']:.1f} s",font=B,fill=(140,120,124),anchor='ra'); L=wrap(s['what'],B,W)
    if len(L)>5: print('too long',s['id'],len(L))
    for j,l in enumerate(L[:5]): d.text((x,y+h+32+20*j),l,font=B,fill=(84,62,68))
o.save(sys.argv[1],quality=88); print(o.size)
