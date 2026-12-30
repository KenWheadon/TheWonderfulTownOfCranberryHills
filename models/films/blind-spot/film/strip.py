import sys,glob;from PIL import Image,ImageDraw
W='~/w/st/';n=sys.argv[2].split(',');c=int(sys.argv[3]) if len(sys.argv)>3 else 8;R=[]
for s in n:
    F=sorted(glob.glob(W+s+'/*.jpg'))
    for i,f in enumerate(F):m=Image.open(f).resize((240,135));ImageDraw.Draw(m).text((3,2),f'{s} {int(f[-8:-4])/24:.1f}',fill=(255,255,0));R.append(m)
o=Image.new('RGB',(240*c,135*((len(R)+c-1)//c)))
for i,m in enumerate(R):o.paste(m,(i%c*240,i//c*135))
o.save(sys.argv[1],quality=80);print(o.size)
