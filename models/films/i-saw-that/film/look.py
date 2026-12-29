"""look.py OUT.jpg IDs... : five moments of each finished draft shot"""
import sys,os; from PIL import Image,ImageDraw
o,*I=sys.argv[1:]; D=os.path.expanduser('/home/claude/w/i-saw-that/out/draft/'); W,H=380,214; im=Image.new('RGB',(W*5,len(I)*(H+12))); d=ImageDraw.Draw(im)
for r,s in enumerate(I):
    f=sorted(os.listdir(D+s))
    for k in range(5): n=f[min(len(f)-1,int((k+.3)/5*len(f)))]; im.paste(Image.open(D+s+'/'+n).convert('RGB').resize((W,H)),(k*W,r*(H+12)+12)); d.text((k*W+3,r*(H+12)),s+' '+n[:4],fill=(255,255,0))
im.save(o,quality=88)
