"""grid.py OUT.jpg [draft|board] S01 S02 ... : contact sheet of rendered stills"""
import sys,glob,os
from PIL import Image,ImageDraw
out,mode,*ids=sys.argv[1:]; L=[(i,f) for i in ids for f in sorted(glob.glob(f'~/w/out/{"t/draft" if mode=="t" else mode}/{i}/0*.png'))]; n=len(L); c=2 if n<=4 else 3 if n<14 else 5; W,H=(700,394) if n<=4 else (512,288) if n<14 else (384,216); im=Image.new('RGB',(c*W,-(-n//c)*H))
for k,(i,f) in enumerate(L): q=Image.open(f).convert('RGB').resize((W,H),1); ImageDraw.Draw(q).text((6,4),i+' '+os.path.basename(f)[:4],fill=(255,255,0)); im.paste(q,(k%c*W,k//c*H))
im.save(out,quality=88)
