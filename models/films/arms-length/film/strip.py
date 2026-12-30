import sys,glob,os
from PIL import Image,ImageDraw
W=int(sys.argv[2]); cols=int(sys.argv[3]); H=W*9//16; L=[]
for a in sys.argv[4:]:
    s,*r=a.split(':'); st,en,k=(list(map(int,r))+[1,999,1][len(r):]) if r else (1,999,1)
    f=sorted(glob.glob(f'out/draft/{s}/[0-9]*.png')); L+=[(s,x) for x in f if st<=int(os.path.basename(x)[:4])<=en][::k]
R=(len(L)+cols-1)//cols; o=Image.new('RGB',(W*cols,H*R)); d=ImageDraw.Draw(o)
for i,(s,x) in enumerate(L): o.paste(Image.open(x).convert('RGB').resize((W,H)),(i%cols*W,i//cols*H)); d.text((i%cols*W+3,i//cols*H+2),s+' '+os.path.basename(x)[1:4],fill=(255,255,0))
o.save(sys.argv[1],quality=88); print(len(L),o.size)
