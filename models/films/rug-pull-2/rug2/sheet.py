import bpy,os,sys,glob
sys.path.insert(0,'~/w/rug2'); from shots import SHOTS,TOTAL
from PIL import Image,ImageDraw,ImageFont
F=lambda n,w='Regular':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',n); w,h=620,349; C=3; pad=28; rowh=h+150
LINE=dict(c11='No rug. No savings. Just me... and my Cheetos.',c12='Is that... a RUG?!',s11='Tatami.',m11="TATAMI?! Tatami's up four hundred percent!",m12="Every rug on this street got pulled. But not yours. What's your secret, pal?",s12='I stand... on it.',c13="He's a GENIUS.",m13="Nnngh! It won't... it won't PULL!",c14='Please, Sushi Man! Do we buy the dip?!',s13='This... is the dip.',m14="Mmm. Hey. That's pretty good. Uh oh.",m15='So... am I up, or am I down?',c15='A rug! My very own rug! And nobody can ever PULL it!',c7='WAAAH!',s14='Yes. A regular day... for me. Sushi Man.',m8='Pulled.',c17='They just... keep getting pulled.',c18="Huh. That's not a Cheeto.")
SP={'c':'Clown: ','m':'Manhole man: ','s':'Sushi Man: '}
cells=[(s,f) for s in SHOTS for f in sorted(glob.glob(f"~/w/out2/board/{s['id']}/*.png")) if not(s['id']=='S14' and f.endswith('0071.png')) and not (s['id']=='S18' and f.endswith('0145.png')) and not (s['id']=='S07' and f.endswith('0019.png')) and not(s['id']=='S04' and f.endswith('0014.png'))]
R=(len(cells)+C-1)//C; im=Image.new('RGB',(pad+C*(w+pad),110+R*rowh),(247,246,242)); d=ImageDraw.Draw(im); d.text((pad,24),'Rug Pull 2: The Dip',font=F(46,'Bold'),fill=(25,25,25)); d.text((pad,78),f'Storyboard. 19 shots, {TOTAL:.0f} seconds',font=F(20),fill=(110,110,105)); seen={}
def wrap(t,f,m):
    o=['']
    for q in t.split():
        if d.textlength(o[-1]+' '+q,font=f)>m: o.append(q)
        else: o[-1]=(o[-1]+' '+q).strip()
    return o
for i,(s,f) in enumerate(cells):
    x=pad+i%C*(w+pad); y=118+i//C*rowh; im.paste(Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS),(x,y)); n=seen.get(s['id'],0); seen[s['id']]=n+1; no=str(int(s['id'][1:]))+('','b','c')[n]; d.text((x,y+h+10),f"{no}. {s['name']}",font=F(21,'SemiBold'),fill=(25,25,25)); m=f"{s['size']}, {s['s']:g} s"; d.text((x+w,y+h+14),m,font=F(15),fill=(120,120,115),anchor='ra'); yy=y+h+40
    if n==0:
        for l in wrap(s['what'],F(16),w): d.text((x,yy),l,font=F(16),fill=(60,60,58)); yy+=21
        for v,_ in s.get('vo',[]):
            for l in wrap(SP[v[0]]+'“'+LINE[v]+'”',F(16,'SemiBold'),w): d.text((x,yy),l,font=F(16,'SemiBold'),fill=(150,40,30)); yy+=21
im.save('~/w/out2/rug-pull-2-storyboard.png'); im.resize((im.width//2,im.height//2)).save('~/w/t/sb.jpg',quality=85); print(im.size)
