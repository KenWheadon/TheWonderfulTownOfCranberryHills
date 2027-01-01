"""sheet27.py OUT.png COLUMNS PAGE.. : lettered rough pages side by side, for checking"""
import sys,os
from PIL import Image
D=os.path.expanduser('~/w/roughpages27/'); n=int(sys.argv[2]); P=[p for p in sys.argv[3:] if os.path.exists(D+p+'.png')]; w=2160//n; h=round(w*3075/2138); o=Image.new('RGB',(w*n,h*((len(P)+n-1)//n)),(121,121,121))
for i,p in enumerate(P): o.paste(Image.open(D+p+'.png').convert('RGB').resize((w-8,h-8),Image.LANCZOS),(i%n*w+4,i//n*h+4))
o.save(sys.argv[1])
