"""the end card of DRY CLEAN ONLY: card.py OUTDIR SECONDS : blue tracksuit cloth, three stripes, the title, and the tag"""
import sys,os
from PIL import Image,ImageDraw,ImageFont
def font(n,s): return ImageFont.truetype('~/w/film/LuckiestGuy-Regular.ttf' if n=='Luckiest' else f'/usr/share/fonts/opentype/inter/{n}.otf',s)
LU=1
def card(t,W=1280,H=720):
    k=2; im=Image.new('RGB',(W*k,H*k),(10,44,140)); d=ImageDraw.Draw(im)
    for x in(60,104,148): d.rectangle((x*k,0,(x+24)*k,H*k),fill=(238,235,226)); d.rectangle(((W-x-24)*k,0,(W-x)*k,H*k),fill=(238,235,226))
    cx=W*k//2
    d.text((cx,250*k),'DRY CLEAN ONLY',font=font('Luckiest' if LU else 'Inter-Black',104*k if LU else 92*k),fill=(246,214,120),anchor='mm')
    d.text((cx,352*k),'starring Pig Man',font=font('Inter-SemiBold',44*k),fill=(255,255,255),anchor='mm')
    for i,l in enumerate(('Motion data from mocap.cs.cmu.edu. The database was','created with funding from NSF EIA-0196217.')): d.text((cx,(628+i*26)*k),l,font=font('Inter-Medium',18*k),fill=(190,204,236),anchor='mm')
    return im.resize((W,H),Image.LANCZOS)
if __name__=='__main__':
    o,s=sys.argv[1],float(sys.argv[2]); os.makedirs(o,exist_ok=True); im=card(0)
    for i in range(1,round(s*24)+1): im.save(f'{o}/{i:04d}.png',compress_level=1)
