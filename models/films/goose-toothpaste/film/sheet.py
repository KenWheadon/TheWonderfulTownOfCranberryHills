import sys;from PIL import Image,ImageDraw
fs=sys.argv[2:];c=2 if len(fs)<5 else 3;w=640 if c==2 else 560;h=w*9//16;im=Image.new('RGB',(c*w,-(-len(fs)//c)*h));d=ImageDraw.Draw(im)
for i,f in enumerate(fs):
    try:im.paste(Image.open(f'~/w/t/{f}.jpg').resize((w,h)),(i%c*w,i//c*h))
    except Exception as e:print(e)
    d.text((i%c*w+6,i//c*h+4),f,fill=(255,255,0))
im.save(sys.argv[1],quality=88)
