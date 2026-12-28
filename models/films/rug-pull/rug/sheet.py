import bpy,os,sys,glob
sys.path.insert(0,'~/w/rug'); from shots import SHOTS,TOTAL
from PIL import Image,ImageDraw,ImageFont
F=lambda n,w='Regular':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',n); w,h=620,349; C=3; pad=28; rowh=h+150
LINE={'m1':'Psst. Hey. You see rugs today?','c1':"Don't. Don't say it.",'m2':'Persian. Down forty percent.','c2':'FORTY?! My whole retirement is in Persian!','m3':'And Shag? Shag got pulled at nine a.m.','c3':'They pulled the SHAG?!','m4':'Bath mat? Pulled. Doormat? Pulled. Welcome mat? Not so welcome. Pulled.','c4':'My GOD. These rugs! They just keep getting PULLED!','m5':'They just... keep... getting pulled.','c5':'Cheeto?','m6':"Can't. I'm watching my waist. There's a LOT of it.",'m7':'Anyway. Buy the dip.','c6':'Well... at least I still got THIS one.','c7':'WAAAH!','m8':'Pulled.'}
pick={'S02':1,'S06':0,'S08':1,'S09':2,'S12':0,'S13':1,'S14':1,'S15':0}; cells=[]
for s in SHOTS:
    fs=sorted(glob.glob(f"~/w/out/board/{s['id']}/*.png")); cells.append((s,fs[pick.get(s['id'],0)]))
    if s['id']=='S14': cells.append((s,fs[2]))
    if s['id']=='S12': cells.append((s,fs[2]))
    if s['id']=='S09': cells.insert(-1,(s,fs[0]))
R=(len(cells)+C-1)//C; im=Image.new('RGB',(pad+C*(w+pad),110+R*rowh),(247,246,242)); d=ImageDraw.Draw(im); d.text((pad,24),'Rug Pull',font=F(46,'Bold'),fill=(25,25,25)); d.text((pad,78),f'Storyboard. 15 shots, {TOTAL:.0f} seconds',font=F(20),fill=(110,110,105)); seen={}
def wrap(t,f,m):
    o=['']
    for q in t.split():
        if d.textlength(o[-1]+' '+q,font=f)>m: o.append(q)
        else: o[-1]=(o[-1]+' '+q).strip()
    return o
for i,(s,f) in enumerate(cells):
    x=pad+i%C*(w+pad); y=118+i//C*rowh; im.paste(Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS),(x,y)); n=seen.get(s['id'],0); seen[s['id']]=n+1; no=str(int(s['id'][1:]))+(('','b','c')[n]); d.text((x,y+h+10),f"{no}. {s['name']}",font=F(21,'SemiBold'),fill=(25,25,25)); m=f"{s['size']}, {s['s']:g} s"; d.text((x+w,y+h+14),m,font=F(15),fill=(120,120,115),anchor='ra'); yy=y+h+40
    if n==0:
        for l in wrap(s['what'],F(16),w): d.text((x,yy),l,font=F(16),fill=(60,60,58)); yy+=21
        for v,_ in s.get('vo',[]):
            for l in wrap(('Clown: ' if v[0]=='c' else 'Manhole man: ')+'“'+LINE[v]+'”',F(16,'SemiBold'),w): d.text((x,yy),l,font=F(16,'SemiBold'),fill=(150,40,30)); yy+=21
im.save('~/w/out/rug-pull-storyboard.png'); im.resize((im.width//2,im.height//2)).save('~/w/t/sb.jpg',quality=85); print(im.size)
