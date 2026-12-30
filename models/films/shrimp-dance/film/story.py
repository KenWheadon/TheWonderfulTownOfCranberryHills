"""story.py OUT.jpg : the storyboard sheet, one picture from every shot (finished pictures when there are any, else the board's)"""
import bpy,sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
os.chdir(os.path.dirname(H)); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; F=lambda w,s:ImageFont.truetype(I%w,s); A,B,SB=F('Bold',20),F('Regular',17),F('SemiBold',17); W,h,T=480,270,140; R=(len(SHOTS)+3)//4; TOP=112; o=Image.new('RGB',(4*(W+16)+16,TOP+R*(h+T)+4),(250,246,238)); d=ImageDraw.Draw(o); INK,RED=(40,20,30),(150,8,40)
sec=round(sum(s['s'] for s in SHOTS)); d.text((16,16),'THE SHRIMP DANCE',font=F('ExtraBold',40),fill=RED); d.text((470,34),f"The Wonderful Town of Cranberry Hills   |   storyboard, {len(SHOTS)} shots, about {sec//60} min {sec%60} s   |   it all happens on the beat",font=B,fill=INK); d.text((16,68),'He teaches the whole town a dance at a bus stop. The sign under his poster says NO LOITERING.',font=B,fill=(90,66,72))
PICK={}; INSET=('S21',)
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
    if s.get('sub') and 'title/' not in q:
        e=ImageDraw.Draw(im); L=wrap('['+s['sub'][0][0]+']',SB,W-60)
        for j,l in enumerate(L): e.text((W/2,h-14-22*(len(L)-1-j)),l,font=SB,fill='white',anchor='ms',stroke_width=2,stroke_fill='black')
    if len(s['board'])>1 and s['id'] in INSET:
        t2=s['board'][0]; f2=f"{min(round(t2*24)+1,round(s['s']*24)):04d}"; j2=Image.open(f"out/board/{s['id']}/{f2}.png").convert('RGB').resize((168,95),Image.LANCZOS); im.paste(Image.new('RGB',(174,101),(250,246,238)),(0,0)); im.paste(j2,(0,0))
    o.paste(im,(x,y)); d.text((x,y+h+6),f"{i+1}  {s['name']}",font=A,fill=INK); d.text((x+W,y+h+9),f"{s['s']:.1f} s",font=B,fill=(140,120,124),anchor='ra'); L=wrap(s['what'],B,W)
    if len(L)>6: print('too long',s['id'],len(L))
    for j,l in enumerate(L[:6]): d.text((x,y+h+32+20*j),l,font=B,fill=(84,62,68))
o.save(sys.argv[1],quality=88); print(o.size)
