import sys,glob,os
from PIL import Image,ImageDraw
# sheetq.py step shots... : contact sheet of draft pictures
st=int(sys.argv[1]); F=[f for s in sys.argv[2:] for f in sorted(glob.glob(os.path.expanduser(f'~/w/out/draft/{s}/0*.png')))[::st]]; n=6; w,h=320,180; o=Image.new('RGB',(n*w,-(-len(F)//n)*h))
for i,f in enumerate(F):
    im=Image.open(f).convert('RGB').resize((w,h)); ImageDraw.Draw(im).text((4,2),f[-12:-4],fill='white'); o.paste(im,(i%n*w,i//n*h))
o.save('~/w/t/q.png')
