"""sheetx.py SHOT.. : contact sheets of every 6th picture"""
import sys,os; from PIL import Image,ImageDraw
F=[]
for s in sys.argv[1:]:
    d=os.path.expanduser(f'~/w/out/draft/{s}/'); L=sorted(x for x in os.listdir(d) if x[:4].isdigit() and len(x)==8)[::int(os.environ.get('STEP',6))]; F+=[(s,d+x) for x in L]
w,h=320,180; n=6; o=Image.new('RGB',(n*w,-(-len(F)//n)*h))
for i,(s,f) in enumerate(F): im=Image.open(f).convert('RGB').resize((w,h)); ImageDraw.Draw(im).text((4,3),s+' '+f[-8:-4],fill='white'); o.paste(im,(i%n*w,i//n*h))
o.save(os.path.expanduser('~/w/t/sheet.png')); print(o.size,len(F))
