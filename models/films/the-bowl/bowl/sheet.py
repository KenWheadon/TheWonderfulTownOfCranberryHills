import bpy,os,sys,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from shots import SHOTS,TOTAL
from PIL import Image,ImageDraw,ImageFont
F=lambda n,w='Regular':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',n); w,h=620,349; C=3; pad=28; rowh=h+150; W=os.path.expanduser('~/w/')
LINE=dict(n1='Ladies and gentlemen... welcome to THE BOWL!',c1='Look! No hands!',p1='Four legs! ZERO brakes!',g1='It even works SIDEWAYS! So portable!',m1="Rugs are up! I'm up! EVERYTHING is up!",f1='F.B.I.! Nobody move!',f2='You! With the manhole on your head! Pull over!',m2='...What manhole?',a1='I got him! I got him! How much of him IS there?!',m3='Clown! They got my tail! DO something!',c2="Oooh! Who's HUNGRY?!",a2='Not the face! NOT THE FACE!',f3="We're drowning... in... mmm. Nacho.",s1='Hm. Order up.',a3='Sir? My motorcycle is a llama.',f4='Keep driving.',s2='Just a day in the life... Sushi Man.',c3="HEY! That's MY RUG!",c4='Mmm. Needs salsa.')
SP=dict(n='Announcer: ',p='Pig man: ',g='Gamer: ',c='Cheeto Clown: ',m='Manhole man: ',f='FBI lead agent: ',a='FBI Agent One: ',s='Sushi Man: ')
cells=[(s,f) for s in SHOTS for f in sorted(glob.glob(W+f"out/board/{s['id']}/*.png"))]
R=(len(cells)+C-1)//C; im=Image.new('RGB',(pad+C*(w+pad),110+R*rowh),(247,246,242)); d=ImageDraw.Draw(im); d.text((pad,24),'The Bowl',font=F(46,'Bold'),fill=(25,25,25)); d.text((pad,78),f'Storyboard. {len(SHOTS)} shots, {TOTAL:.0f} seconds',font=F(20),fill=(110,110,105)); seen={}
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
im.save(W+'out/bowl-storyboard.png'); im.resize((im.width//2,im.height//2)).save(W+'t/sb.jpg',quality=88); print(im.size)
