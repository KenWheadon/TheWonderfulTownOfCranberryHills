"""sheet.py OUT.png [every_seconds] [Sxx ...] : contact sheet of finished draft pictures"""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import bpy; from shots import SHOTS; from PIL import Image,ImageDraw
D=os.path.expanduser('~/w/out2/draft/'); st=float(sys.argv[2]) if len(sys.argv)>2 else 1.; W=sys.argv[3:]; F=[]
for s in SHOTS:
    if W and s['id'] not in W: continue
    n=round(s['s']*24); i=max(1,int(st*12))
    while i<=n: p=f"{D}{s['id']}/{i:04d}.png"; os.path.exists(p) and F.append((s['id'],i,p)); i+=int(st*24)
c=6; w,h=256,144; o=Image.new('RGB',(c*w,-(-len(F)//c)*h))
for k,(s,i,p) in enumerate(F): im=Image.open(p).convert('RGB').resize((w,h)); ImageDraw.Draw(im).text((4,2),f'{s} {i}',fill='white'); o.paste(im,(k%c*w,k//c*h))
o.save(sys.argv[1]); print(len(F),o.size)
