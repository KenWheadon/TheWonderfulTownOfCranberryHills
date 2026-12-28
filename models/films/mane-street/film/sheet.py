import sys,glob
from PIL import Image,ImageDraw
fs=[f for s in sys.argv[2:] for f in sorted(glob.glob(f'~/w/out/{sys.argv[1]}/{s}/*.png'))]; w,h=640,360; c=3
W=Image.new('RGB',(w*c,h*((len(fs)+c-1)//c)))
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB').resize((w,h)); ImageDraw.Draw(im).text((8,8),f[-12:-4],fill=(255,255,0)); W.paste(im,(i%c*w,i//c*h))
W.save('~/w/t/sheet.jpg',quality=88)
