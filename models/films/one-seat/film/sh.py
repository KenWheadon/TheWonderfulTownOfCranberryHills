import sys;from PIL import Image
o,c,*f=sys.argv[1:];c=int(c);I=[Image.open(f'~/w/t/{x}.jpg').convert('RGB').resize((640,360)) for x in f];r=-(-len(I)//c);S=Image.new('RGB',(640*c,360*r))
for i,m in enumerate(I):S.paste(m,(i%c*640,i//c*360))
S.save(o,quality=88)
