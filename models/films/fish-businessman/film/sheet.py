import sys;from PIL import Image,ImageDraw
fs=sys.argv[2:];n=len(fs);c=3 if n>4 else 2;w=640;h=360;im=Image.new('RGB',(c*w,-(-n//c)*h));d=ImageDraw.Draw(im)
for i,f in enumerate(fs):
    p=(i%c*w,i//c*h)
    try:im.paste(Image.open(f'~/w/t/{f}.jpg').resize((w,h)),p)
    except Exception as e:pass
    d.text((p[0]+6,p[1]+4),f,fill=(255,255,0))
im.save(sys.argv[1],quality=88)
