"""sheet2.py OUT.jpg COLS W picture... : a contact sheet, labelled by folder/number"""
import sys; from PIL import Image,ImageDraw
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); F=sys.argv[4:]; h=round(w*9/16); n=(len(F)+c-1)//c; S=Image.new('RGB',(c*w,n*(h+14)),(20,20,20)); d=ImageDraw.Draw(S)
for i,f in enumerate(F): x,y=i%c*w,i//c*(h+14); S.paste(Image.open(f).convert('RGB').resize((w,h)),(x,y+14)); d.text((x+3,y+1),'/'.join(f.split('/')[-2:]),fill=(255,220,120))
S.save(o,quality=88)
