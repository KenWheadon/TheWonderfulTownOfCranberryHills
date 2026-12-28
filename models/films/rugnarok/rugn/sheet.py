import bpy,os,sys,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from shots import SHOTS,TOTAL
from PIL import Image,ImageDraw,ImageFont
F=lambda n,w='Regular':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',n); w,h=620,349; C=3; pad=28; rowh=h+150; W=os.path.expanduser('~/w/')
LINE=dict(c41='I... AM... THE RUG MARKET!',c42='Mmm! Crunchy!',c43='Was that... ONE sushi?',c44='RUUUG... PULL!',c45='LET! GO!',c46='No no no no no! My portfolioooooo!',c47='So... are we up?',s41='You are ruining... my regular day.',s42='No. We hold. With diamond hands.',s43='NEVER SELL!',s44='Yes. That is the point.',p41="Need a lift? I've got a spare seat!",p42='Four legs, two seats, and NO plan!',p43="It's too big! We should sell! SELL!",p44='Ooooooh. Shiny.',p45='Hold on tight!',p46="Um. I can't let go.")
SP=dict(p='Pig man: ',s='Sushi Man: ',c='Cheeto Clown: ')
cells=[(s,f) for s in SHOTS for f in sorted(glob.glob(W+f"out/board/{s['id']}/*.png"))]
R=(len(cells)+C-1)//C; im=Image.new('RGB',(pad+C*(w+pad),110+R*rowh),(247,246,242)); d=ImageDraw.Draw(im); d.text((pad,24),'Rugnarok',font=F(46,'Bold'),fill=(25,25,25)); d.text((pad,78),f'Storyboard. {len(SHOTS)} shots, {TOTAL:.0f} seconds',font=F(20),fill=(110,110,105)); seen={}
def wrap(t,f,m):
    o=['']
    for q in t.split():
        if d.textlength(o[-1]+' '+q,font=f)>m: o.append(q)
        else: o[-1]=(o[-1]+' '+q).strip()
    return o
for i,(s,f) in enumerate(cells):
    x=pad+i%C*(w+pad); y=118+i//C*rowh; im.paste(Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS),(x,y)); n=seen.get(s['id'],0); seen[s['id']]=n+1; no=str(int(s['id'][1:]))+('','b','c')[n]; d.text((x,y+h+10),f"{no}. {s['title']}",font=F(21,'SemiBold'),fill=(25,25,25)); m=f"{s['size']}, {s['s']:g} s"; d.text((x+w,y+h+14),m,font=F(15),fill=(120,120,115),anchor='ra'); yy=y+h+40
    if n==0:
        for l in wrap(s['text'],F(16),w): d.text((x,yy),l,font=F(16),fill=(60,60,58)); yy+=21
        for v in s.get('vo',[]):
            if len(v)>2 and v[2]=='cont': continue
            for l in wrap(SP[v[0][0]]+'“'+LINE[v[0]]+'”',F(16,'SemiBold'),w): d.text((x,yy),l,font=F(16,'SemiBold'),fill=(150,40,30)); yy+=21
im.save(W+'out/rugnarok-storyboard.jpg',quality=88); im.resize((im.width//2,im.height//2)).save(W+'t/sb.jpg',quality=88); print(im.size)
