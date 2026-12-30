"""strips.py OUT.jpg S01 S02 ... : the test pictures of each shot, in order, to judge the movement"""
import sys,os,glob; from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__)); W,h,C=256,144,8; rows=[]
for s in sys.argv[2:]:
    L=sorted(glob.glob(f'{H}/../out/{os.environ.get("SRC","test")}/{s}/0*.png')); st=int(os.environ.get('STEP',1)); L=L[::st]
    for i in range(0,len(L),C): rows.append((s,L[i:i+C]))
o=Image.new('RGB',(W*C,(h+2)*len(rows)))
for r,(s,L) in enumerate(rows):
    for c,p in enumerate(L): im=Image.open(p).convert('RGB').resize((W,h)); ImageDraw.Draw(im).text((4,2),s+' '+os.path.basename(p)[:4],fill='yellow',stroke_width=1,stroke_fill='black'); o.paste(im,(c*W,r*(h+2)))
o.save(sys.argv[1],quality=85); print(o.size)
