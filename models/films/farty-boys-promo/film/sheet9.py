import sys,glob
from PIL import Image,ImageDraw
F=[]
for s in sys.argv[2:]: F+=sorted(glob.glob(f'out/board/{s}/0*.png'))
C=3; o=Image.new('RGB',(640*C,360*((len(F)+C-1)//C)))
for i,f in enumerate(F): im=Image.open(f).convert('RGB').resize((640,360)); ImageDraw.Draw(im).text((6,4),f[10:-4],fill=(255,255,0)); o.paste(im,(640*(i%C),360*(i//C)))
o.save(sys.argv[1],quality=88)
