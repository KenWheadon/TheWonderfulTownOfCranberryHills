"""black, white or jumping pictures in finished shots, and a contact sheet"""
import sys,glob,os,numpy as np; from PIL import Image
S=sys.argv[2:]; W=[]
for s in S:
    F=sorted(glob.glob(f'out/hd/draft/{s}/0*.png')); I=[np.asarray(Image.open(f).convert('L').resize((96,54)),np.float32) for f in F]; m=[i.mean() for i in I]; d=[np.abs(a-b).mean() for a,b in zip(I,I[1:])]; md=np.median(d)+.15
    print(s,len(F),'mean %.0f-%.0f'%(min(m),max(m)),'jumps',[(k+2,round(float(x),1)) for k,x in enumerate(d) if x>max(2.5,6*md)][:10]); W+=[F[int(q*(len(F)-1))] for q in(.05,.3,.5,.7,.97)]
t=[Image.open(f).convert('RGB').resize((400,225)) for f in W]; o=Image.new('RGB',(2000,225*len(S))); [o.paste(x,(400*(i%5),225*(i//5))) for i,x in enumerate(t)]; o.save(sys.argv[1],quality=85)
