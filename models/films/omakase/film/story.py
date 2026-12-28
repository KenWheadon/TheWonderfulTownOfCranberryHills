"""story.py OUT.png : storyboard sheet from the board pictures"""
import sys,glob,os,textwrap
import bpy
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import SHOTS
LEN=lambda s:s.get('use',(1,s['f']))[1]-s.get('use',(1,0))[0]+1
F=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
W,CW,G,M=2220,680,40,50; PH=int(CW*540/960); cells=[]
for i,s in enumerate(SHOTS):
    ps=sorted(glob.glob(os.path.expanduser(f'~/w/look/board/{s["id"]}/*.png')))
    cells.append((i+1,s,ps[-1] if s['id'] in('S07','S08') else ps[0]))
def pic(sid,i): return sorted(glob.glob(os.path.expanduser(f'~/w/look/board/{sid}/*.png')))[i]
cells=[]; txt={}
for i,s in enumerate(SHOTS):
    n=len(s['board'])
    for q in range(n):
        key=f'{i+1}{"ab"[q] if n>1 else ""}'; cells.append((key,s,pic(s['id'],q)))
        if q: txt[key]=(f'{i+1}. A moment later',s['what2'])
CH=PH+190; H=190+CH*((len(cells)+2)//3)+20; im=Image.new('RGB',(W,H),(247,244,238)); d=ImageDraw.Draw(im)
d.text((M,44),'Omakase, version 2',font=F('Bold',64),fill=(28,26,24)); d.text((M,126),'A 15 second short. Nine shots. One sushi chef and the same eight SEALs throughout, each with a number and a helmet colour.',font=F('Regular',28),fill=(96,90,84))
t=0; st=[]
for s in SHOTS: st.append(t); t+=LEN(s)/24
for k,(n,s,p) in enumerate(cells):
    x=M+(k%3)*(CW+G); y=190+(k//3)*CH; im.paste(Image.open(p).convert('RGB').resize((CW,PH),Image.LANCZOS),(x,y)); i=SHOTS.index(s); a,b=txt.get(n,(f'{i+1}. {s["name"]}',s['what']))
    d.text((x,y+PH+14),a,font=F('SemiBold',26),fill=(28,26,24)); d.text((x,y+PH+50),f'{s["size"]}   {st[i]:.1f} to {st[i]+LEN(s)/24:.1f} s',font=F('Regular',19),fill=(170,72,40))
    for j,l in enumerate(textwrap.wrap(b,62)): d.text((x,y+PH+80+j*27),l,font=F('Regular',21),fill=(70,66,62))
im.save(sys.argv[1]); print(im.size)
