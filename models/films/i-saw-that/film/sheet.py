import sys
from PIL import Image,ImageDraw
c=int(sys.argv[2]); fs=sys.argv[3:]; w,h=640,360; W=Image.new('RGB',(w*c,h*((len(fs)+c-1)//c)))
for i,f in enumerate(fs):
    try: W.paste(Image.open(f).convert('RGB').resize((w,h)),(i%c*w,i//c*h)); ImageDraw.Draw(W).text((i%c*w+6,i//c*h+6),f.split('/')[-2][-4:]+' '+f[-12:-4],fill=(255,255,0))
    except Exception as e: print(f,e)
W.save(sys.argv[1],quality=88)
