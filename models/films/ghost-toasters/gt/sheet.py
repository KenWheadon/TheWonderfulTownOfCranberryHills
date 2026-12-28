import bpy,os,sys,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from shots import SHOTS,TOTAL
from PIL import Image,ImageDraw,ImageFont
F=lambda n,w='Regular':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',n); w,h=620,349; C=3; pad=28; rowh=h+150; W=os.path.expanduser('~/w/')
LINE=dict(g1='Yes, hello? My toaster just called me... crusty.',a1='Crusty.',p1='Nice shoes, everybody.',m1='Thanks. I only needed the one.',s1='We are here... about the toaster.',g2='Which one of you is the professional?',c1='Looks normal to me.',a2='WHO... LEFT... MY DOOR OPEN?!',s2='Pig. Pedal.',p3='These are NOT running shoes!',a3='I am ETERNAL! I am... FROST-FREE!',m3="Hey, fellas? It's plugged in.",m4='Rugs, plugs... everything gets pulled.',a4='Nooo... my leftoverrrs...',c2='Get in the bag!',s3='It is done. Nobody... open the bag.',c3='Hmm. Tastes like toast. (burp)',p4='No, no, no! Not the GOOD shoes!')
import json; WD=json.load(open('words.json'))
for k,v in LINE.items():
    if v.startswith('SAY'): LINE[k]=' '.join(x[2] for x in WD.get(k,[])) ; print(k,LINE[k])
SP=dict(p='Pig man: ',g='Granny: ',c='Cheeto Clown: ',s='Sushi Man: ',m='Manhole man: ',a='Appliance: ')
cells=[(s,f) for s in SHOTS for f in sorted(glob.glob(W+f"out/board/{s['id']}/*.png"))]
R=(len(cells)+C-1)//C; im=Image.new('RGB',(pad+C*(w+pad),110+R*rowh),(247,246,242)); d=ImageDraw.Draw(im); d.text((pad,24),'Ghost Toasters',font=F(46,'Bold'),fill=(25,25,25)); d.text((pad,78),f'Storyboard. {len(SHOTS)} shots, {TOTAL:.0f} seconds',font=F(20),fill=(110,110,105)); seen={}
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
im.save(W+'out/ghost-toasters-storyboard.png'); im.resize((im.width//2,im.height//2)).save(W+'t/sb.jpg',quality=88); print(im.size)
