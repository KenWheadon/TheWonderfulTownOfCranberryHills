import bpy,os,sys,glob
sys.path.insert(0,'~/w/rug3'); from shots import SHOTS,TOTAL
import grade as G
from PIL import Image,ImageDraw,ImageFont
F=lambda n,w='Regular':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',n); w,h=620,349; C=3; pad=28; rowh=h+150
LINE=dict(c21='I was a Cheeto... for a WEEK.',m21="I was a rug. We don't talk about it.",m22='Listen. Every rug that ever got pulled... comes from ONE thread.',m23='The Omega Thread.',c22='The OMEGA Thread?!',m24="It's down here. Bring snacks.",c23='How long... ARE you?',m25="We don't talk about that, either.",m26="It's behind that door. You just gotta solve it.",c24="Ooh. I'm gonna need more Cheetos.",c25='Okay. Carry the rug... divide by cheese...',c26='No, no, no! I almost HAD it!',m27="That's nine hundred bags. What've you got?",c27="It's not ENOUGH!",c28='I got... nothing.',m28="There it is. Whatever you do... don't pull it.",c29='Pull what? This?',m29='You pulled it.',c30='OHHH! ZERO! The answer is ZERO!')
SP={'c':'Clown: ','m':'Manhole man: ','s':'Sushi Man: '}
cells=[(s,f) for s in SHOTS for f in sorted(glob.glob(f"~/w/out3/board/{s['id']}/*.png"))]
R=(len(cells)+C-1)//C; im=Image.new('RGB',(pad+C*(w+pad),110+R*rowh),(247,246,242)); d=ImageDraw.Draw(im); d.text((pad,24),'Rug Pull 3: The Omega Thread',font=F(46,'Bold'),fill=(25,25,25)); d.text((pad,78),f'Storyboard. 18 shots, {TOTAL:.0f} seconds',font=F(20),fill=(110,110,105)); seen={}
def wrap(t,f,m):
    o=['']
    for q in t.split():
        if d.textlength(o[-1]+' '+q,font=f)>m: o.append(q)
        else: o[-1]=(o[-1]+' '+q).strip()
    return o
for i,(s,f) in enumerate(cells):
    x=pad+i%C*(w+pad); y=118+i//C*rowh; im.paste(G.grade(Image.open(f).convert('RGB'),s,(int(f[-8:-4])-1)/24).resize((w,h),Image.LANCZOS),(x,y)); n=seen.get(s['id'],0); seen[s['id']]=n+1; no=str(int(s['id'][1:]))+('','b','c')[n]; d.text((x,y+h+10),f"{no}. {s['name']}",font=F(21,'SemiBold'),fill=(25,25,25)); m=f"{s['size']}, {s['s']:g} s"; d.text((x+w,y+h+14),m,font=F(15),fill=(120,120,115),anchor='ra'); yy=y+h+40
    if n==0:
        for l in wrap(s['what'],F(16),w): d.text((x,yy),l,font=F(16),fill=(60,60,58)); yy+=21
        for v,_ in s.get('vo',[]):
            for l in wrap(SP[v[0]]+'“'+LINE[v]+'”',F(16,'SemiBold'),w): d.text((x,yy),l,font=F(16,'SemiBold'),fill=(150,40,30)); yy+=21
im.save('~/w/out3/rug-pull-3-storyboard.png'); im.resize((im.width//2,im.height//2)).save('~/w/t/sb.jpg',quality=85); print(im.size)
