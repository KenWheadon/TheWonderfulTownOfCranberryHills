"""storypdf.py OUT.pdf : the storyboard to read on a phone, two shots a page, large text"""
import bpy,sys,os,re,textwrap; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
PICK=eval(re.search(r'PICK=(dict\(.*?\))',open(H+'/story.py').read()).group(1)); f=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s); D=H+'/../out/board/'; W,PH,M=1080,563,40; c=(176,30,24); P=[]; n=2
for k in range(0,len(SHOTS),n):
    im=Image.new('RGB',(W,1920),(244,241,234)); d=ImageDraw.Draw(im); y=36
    if k==0: d.text((M,y),'ONE BOMB',font=f('ExtraBold',60),fill=(25,25,28)); d.text((M+345,y+26),f'{len(SHOTS)} shots, about {sum(s["s"] for s in SHOTS):.0f} seconds',font=f('Medium',32),fill=(90,88,84))
    y=130
    for s in SHOTS[k:k+n]:
        fs=sorted(os.listdir(D+s['id'])); p=Image.open(f"{D}{s['id']}/{fs[min(len(fs)-1,PICK.get(s['id'],0))]}").convert('RGB').resize((W-2*M,PH),Image.LANCZOS); im.paste(p,(M,y)); d.text((M,y+PH+14),f"{int(s['id'][1:])}. {s['name']}",font=f('Bold',42),fill=c); d.text((W-M,y+PH+24),f"{s['s']:.1f} s",font=f('Medium',30),fill=(120,116,110),anchor='ra')
        L=textwrap.wrap(s['what'],52); assert len(L)<6,s['id']
        for j,l in enumerate(L): d.text((M,y+PH+74+j*46),l,font=f('Regular',36),fill=(45,43,40))
        y+=890
    P.append(im)
P[0].save(sys.argv[1],save_all=True,append_images=P[1:],resolution=150,quality=85); P[4].save(H+'/../t/p5.png'); print(len(P))
