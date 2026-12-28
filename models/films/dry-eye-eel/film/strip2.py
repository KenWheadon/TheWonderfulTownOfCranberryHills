import sys,os
from PIL import Image
a,b,s=map(int,sys.argv[1:4]);fs=[f'~/w/fr/{i:05d}.jpg' for i in range(a,b,s)];fs=[f for f in fs if os.path.exists(f)];im=Image.new('RGB',(5*384,216*-(-len(fs)//5)))
for i,f in enumerate(fs):im.paste(Image.open(f).resize((384,216)),(i%5*384,i//5*216))
im.save('~/w/t/s4.jpg')
