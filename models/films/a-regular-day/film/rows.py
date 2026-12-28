"""rows.py OUT.jpg SHOT... : one row of draft frames per shot"""
import sys,glob,os
from PIL import Image
o,*S=sys.argv[1:]; R=[]
for s in S:
    f=sorted(glob.glob(os.path.expanduser(f'~/w/out/draft/{s}/*.png'))); f=[x for x in f if (int(x[-8:-4])-1)%16==0]; R.append(f)
W=max(map(len,R)); im=Image.new('RGB',(W*240,len(R)*135))
for j,r in enumerate(R):
    for i,x in enumerate(r): im.paste(Image.open(x).convert('RGB').resize((240,135)),(i*240,j*135))
im.save(o)
