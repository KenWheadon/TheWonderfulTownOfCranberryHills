"""contact sheet: sheet3.py OUT cols files..."""
import sys; from PIL import Image,ImageDraw
o,c,F=sys.argv[1],int(sys.argv[2]),sys.argv[3:]; w=1800//c; h=w*9//16; S=Image.new('RGB',(w*c,h*(-(-len(F)//c))))
for i,f in enumerate(F): S.paste(Image.open(f).convert('RGB').resize((w,h)),(w*(i%c),h*(i//c))); ImageDraw.Draw(S).text((w*(i%c)+6,h*(i//c)+4),'/'.join(f.split('/')[-2:]),fill=(255,255,0))
S.save(o,quality=88)
