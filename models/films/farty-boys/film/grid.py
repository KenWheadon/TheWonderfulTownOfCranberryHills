"""grid.py OUT.jpg COLS files... : test pictures side by side"""
import sys
from PIL import Image,ImageDraw
o,c,*f=sys.argv[1:]; c=int(c); L=[Image.open(x).convert('RGB') for x in f]; W,H=L[0].size; k=min(1,1900/(c*W)); W,H=int(W*k),int(H*k); im=Image.new('RGB',(c*W,-(-len(L)//c)*(H+14))); d=ImageDraw.Draw(im)
for i,(x,n) in enumerate(zip(L,f)): p=(i%c*W,i//c*(H+14)); im.paste(x.resize((W,H)),(p[0],p[1]+14)); d.text((p[0]+3,p[1]+1),'/'.join(n.split('/')[-2:]),fill=(255,255,0))
im.save(o,quality=88)
