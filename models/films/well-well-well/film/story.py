"""storyboard sheet(s)"""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import bpy; from shots import SHOTS,TOTAL; from PIL import Image,ImageDraw,ImageFont
I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; ft=lambda w,s:ImageFont.truetype(I%w,s)
N=dict(S01=('No water. Tandem Pig has been in this dry bathtub for nine days.','PIG: Come on... come ON! NINE DAYS! No water! I am turning into JERKY!'),S02=('The clown wipes a chip on Pig and tastes it.','CLOWN: Mmm. Is that... hickory?  PIG: FOLLOW! THAT! PIPE!'),S03=('A high-speed chase after something that is not moving.',"PIG: FASTER! It's getting AWAY!  CLOWN: It's a pipe."),S04=('Pig interrogates the pipe. The pipe burps orange dust.',"PIG: WHO is clogging you?! TALK!  CLOWN: He's not gonna crack."),S05=('At the well, seen from the bottom.',"PIG: Something's down there. I'm going IN!"),S06=('In he goes. He fits perfectly, like a cork.',"PIG (muffled): I'm in! I'M IN!"),S07=('Inside: the camera rolls until he is upright.','PIG: Something HUGE is blocking ALL the light!'),S08=('The clown studies the clog closely.',"CLOWN: Ohhh. I see it. It's ENORMOUS. Pink. Round. Got a little tail."),S09=('Pig is appalled.','PIG: That is SICK! HIT IT!'),S10=('BONG.',''),S11=('Pig is under attack.',"PIG: It hit ME! It's fighting BACK! HIT IT HARDER!"),S12=('The plunger. It stretches. POP.',"CLOWN: It's wearing shoes!  PIG: SHOES?!  CLOWN: FOUR of 'em!"),S13=('Pig does the maths.','PIG: It ate... TWO GUYS!'),S14=('The clown charges with the plunger as a lance.',''),S15=('Ding ding.','PIG: Is that... my bike?  CRASH'),S16=('The ground rumbles. The well blows.','CLOWN: Uh oh.'),S17=('It rains chip bags. The real clog was his snack stash.',"CLOWN: Oh! THAT'S where I put those."),S18=('Pig lands. He has to know.','PIG: DID YOU SEE IT?! WHAT WAS IT?!  CLOWN: Big. Pink. Kinda looked like your mother.'),S19=('','PIG: ...Mom?'),S20=('He dives back in. The water stops. Cut to black.','PIG (muffled): MOOOM!'))
c,w,h,g,tx=3,440,248,16,112; F=[]
for s in SHOTS:
    for j,t in enumerate(s['board'][:3]): F.append((s,j,os.path.expanduser(f"~/w/out/board/{s['id']}/{min(round(s['s']*24),round(t*24)+1):04d}.png")))
R=-(-len(F)//c); o=Image.new('RGB',(c*(w+g)+g,90+R*(h+tx)),(24,22,26)); d=ImageDraw.Draw(o); d.text((g,22),'WELL, WELL, WELL',font=ft('Black',38),fill=(255,206,60)); d.text((o.width-g,40),f'Storyboard, {len(SHOTS)} shots, {TOTAL:.0f} seconds',font=ft('Medium',18),anchor='rm',fill=(200,196,190))
def wrap(t,f,W):
    L=[];l=''
    for x in t.split(' '):
        if d.textlength(l+' '+x,font=f)>W: L.append(l); l=x
        else: l=(l+' '+x).strip()
    return L+[l]
for k,(s,j,p) in enumerate(F):
    x,y=g+k%c*(w+g),90+k//c*(h+tx); o.paste(Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS),(x,y)); d.rectangle((x,y,x+44,y+22),fill=(24,22,26)); d.text((x+7,y+3),str(int(s['id'][1:])),font=ft('Bold',15),fill=(255,206,60)); y+=h+7
    if j==0:
        for q in wrap(N[s['id']][0],ft('Bold',14),w)[:2]: d.text((x,y),q,font=ft('Bold',14),fill=(240,236,230)); y+=18
        for q in wrap(N[s['id']][1],ft('Regular',14),w)[:3]: d.text((x,y),q,font=ft('Regular',14),fill=(190,186,180)); y+=18
os.makedirs('~/w/out/well/',exist_ok=True); o.save(sys.argv[1],quality=88); print(o.size)
