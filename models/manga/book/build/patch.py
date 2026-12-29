import subprocess,sys
from PIL import Image,ImageDraw,ImageFont
dl,out,fonts=sys.argv[1],sys.argv[2],sys.argv[3]
W,H=2138,3075; K=(9,9,9); Wh=(255,255,255); R=(226,52,38); X0,X1,Y1=150,1988,2925
talk=lambda s: ImageFont.truetype(fonts+'ComicNeue-Bold.ttf',s)
def pages(pdf):
    subprocess.run(['pdftoppm','-r','300','-png',f'{dl}/{pdf}.pdf',f'/tmp/pp_{pdf}'],check=True)
    import glob
    return [Image.open(f).convert('RGB').resize((W,H),Image.LANCZOS) for f in sorted(glob.glob(f'/tmp/pp_{pdf}-*.png'))]
def num(im,n):
    d=ImageDraw.Draw(im); q=(W/2-70,Y1-46,W/2+70,Y1); d.rectangle(q,fill=Wh,outline=K,width=4); d.text((W/2,Y1-23),str(n),font=talk(34),fill=K,anchor='mm')
fr=pages('front'); nb=pages('newback'); ob=pages('back')
# contents: case page numbers and the bottom line
c=fr[0]; d=ImageDraw.Draw(c); cw=(X1-X0-80)//3
import json
nums=json.loads(sys.argv[4]); new=nums['ch']
for i,p in enumerate(new):
    x=X0+(i%3)*(cw+40); y=510+(i//3)*(1010+36); cx=x+cw/2; cy=y+950
    d.rectangle((x+12,cy-34,x+cw-12,cy+36),fill=Wh); d.text((cx,cy),f'PAGE {p}',font=talk(46),fill=K,anchor='mm')
y=510+2*1010+36+36; d.rectangle((X0+12,y+108,X1-12,y+172),fill=Wh)
d.text((1069,y+140),nums['line'],font=talk(38),fill=K,anchor='mm')
names={'contents':fr[0],'splash':fr[1],'res1':ob[0],'res2':ob[1],'author':ob[2],'case1':nb[0],'case2':nb[1],'tally':nb[2],'sfx1':nb[3],'sfx2':nb[4]}
for k,im in names.items():
    if len(sys.argv)>5 and k not in sys.argv[5].split(','): continue
    im.save(f'{out}/{k}.png')
print(sorted(names))
