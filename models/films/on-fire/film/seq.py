import sys;from PIL import Image
a,st,n=map(int,sys.argv[1:4]);im=Image.new('RGB',(4*480,-(-n//4)*270))
for i in range(n):im.paste(Image.open(f'~/w/fr/{a+i*st:05d}.jpg').resize((480,270)),(i%4*480,i//4*270))
im.save('~/w/q.jpg',quality=88)
