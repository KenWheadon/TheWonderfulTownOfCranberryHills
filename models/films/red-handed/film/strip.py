"""strip.py OUT.jpg COLS KIND SHOT... : the moving test as a sheet, every picture in order"""
import sys,os; from PIL import Image,ImageDraw
o,c,k=sys.argv[1],int(sys.argv[2]),sys.argv[3]; L=[]
for s in sys.argv[4:]:
    d=f'../out/{k}/{s}'; L+=[(s,f[:4],f'{d}/{f}') for f in sorted(os.listdir(d)) if f[0]!='t']
w=1800//c; h=w*9//16; I=Image.new('RGB',(c*w,-(-len(L)//c)*h)); D=ImageDraw.Draw(I)
for i,(s,n,p) in enumerate(L):
    x,y=i%c*w,i//c*h; I.paste(Image.open(p).convert('RGB').resize((w,h)),(x,y)); D.rectangle((x,y,x+62,y+11),fill=0); D.text((x+2,y),f'{s} {(int(n)-1)/24:.2f}',fill='white')
I.save(o,quality=85); print(len(L),I.size)
