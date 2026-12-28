"""strip.py OUT.jpg STEP S01 S02 ...: finished frames of a shot, every STEP frames"""
import sys,glob,os
from PIL import Image,ImageDraw
out,st,*ids=sys.argv[1:]; L=[f for i in ids for f in sorted(glob.glob(f'~/w/out/draft/{i}/0*.png'))[::int(st)]]; c=6; W,H=320,180; im=Image.new('RGB',(c*W,-(-len(L)//c)*H))
for k,f in enumerate(L): q=Image.open(f).convert('RGB').resize((W,H),1); ImageDraw.Draw(q).text((4,3),f[-12:-4],fill=(255,255,0)); im.paste(q,(k%c*W,k//c*H))
im.save(out,quality=86)
