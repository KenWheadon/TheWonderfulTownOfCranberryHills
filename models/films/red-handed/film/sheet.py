"""sheet.py OUT.jpg KIND SHOT... : contact sheet of the pictures in out/KIND"""
import sys,os,glob; from PIL import Image,ImageDraw
o,k,*ids=sys.argv[1:]; H=os.path.dirname(os.path.abspath(__file__)); L=[(i,p) for i in ids for p in sorted(glob.glob(f'{H}/../out/{k}/{i}/[0-9]*.png'))]; C=int(os.environ.get('C',3)); W=int(os.environ.get('W',640)); h=W*9//16; R=(len(L)+C-1)//C; s=Image.new('RGB',(C*W,R*h))
for n,(i,p) in enumerate(L): im=Image.open(p).convert('RGB').resize((W,h)); d=ImageDraw.Draw(im); d.rectangle((0,0,92,16),fill='black'); d.text((3,2),f'{i} {(int(os.path.basename(p)[:4])-1)/24:.2f}',fill='white'); s.paste(im,(n%C*W,n//C*h))
s.save(o,quality=85); print(len(L))
