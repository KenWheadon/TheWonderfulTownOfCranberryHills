"""story.py : storyboard.jpg from the finished pictures in out/preview, and the shot tables of README.md and SCRIPT.md"""
import os,re,textwrap,sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL; from voices import L
from PIL import Image,ImageDraw,ImageFont
F=lambda w,z:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',z); W,G,C=400,14,5; RH=225+80; rows=(len(SHOTS)+C-1)//C; im=Image.new('RGB',(C*(W+G)+G,60+rows*RH+G),(246,244,238)); d=ImageDraw.Draw(im); d.text((G,18),'IN-FLIGHT MEAL  ·  storyboard, third cut',font=F('Bold',26),fill=(150,14,38))
for i,s in enumerate(SHOTS):
    x=G+i%C*(W+G); y=60+i//C*RH; f=max(1,min(round(s['s']*24),round(s['board'][len(s['board'])//2]*24)+1-s.get('a',0))); im.paste(Image.open(f"{H}/../out/preview/{s['id']}/{f:04d}.png").convert('RGB').resize((W,225)),(x,y)); d.text((x,y+229),f"{s['id']}  {s['name']}  {s['s']:g} s",font=F('Bold',15),fill=(20,20,20)); d.multiline_text((x,y+249),'\n'.join(textwrap.wrap(s['what'],62)[:4]),font=F('Regular',11),fill=(70,70,70),spacing=1)
im.save(H+'/../storyboard.jpg',quality=86)
who={'s':'Sushi Man','a':'The flight attendant','b':'The businessman','c':'The captain','t':'The trucker, asleep'}
t='| Shot | Name | Seconds | What happens |\n|---|---|---|---|\n'+''.join(f"| {s['id']} | {s['name']} | {s['s']:g} | {s['what']} |\n" for s in SHOTS)
p=H+'/../README.md'; r=open(p).read(); r=r[:r.index('| Shot | Name |')]+t; open(p,'w').write(r)
t=''.join(f"**{s['id']} {s['name']}** ({START[s['id']]:.1f} s, {s['s']:g} s). {s['size']}. {s['what']}\n\n"+(''.join(f"- {who[n[0]]}: \"{'Blub.' if n=='s14' else L[n][1]}\"\n" for n,_ in s['vo'])+'\n' if s.get('vo') else '') for s in SHOTS)
p=H+'/../SCRIPT.md'; r=open(p).read(); r=r[:r.index('## Shot by shot')]+'## Shot by shot\n\n'+t.rstrip()+'\n'; open(p,'w').write(r); print(len(SHOTS),'shots',round(TOTAL,1),'s')
