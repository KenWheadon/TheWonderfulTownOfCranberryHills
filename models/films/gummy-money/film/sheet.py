import sys;from PIL import Image,ImageDraw
n=sys.argv[2:];c=3;w,h=640,360;im=Image.new('RGB',(c*w,-(-len(n)//c)*h))
for i,k in enumerate(n):
    try:a=Image.open(f'~/w/t/{k}.jpg').resize((w,h));ImageDraw.Draw(a).text((6,4),k,fill=(255,255,0));im.paste(a,(i%c*w,i//c*h))
    except Exception as e:print(k,e)
im.save('~/w/t/'+sys.argv[1]+'.jpg',quality=88)
