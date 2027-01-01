import sys,subprocess; AR=sys.argv[1:]; sys.argv=['bps.py','x']
exec(open('~/w/bps.py').read()); n,st,w,spp=AR[0],*map(int,AR[1:]); setup(w,w*9//16,spp,1); a,k=[(a,k) for m,a,k,_ in ED if m==n][0]; L=list(range(0,k,st))
for f in L: draw(a+f,f'~/w/sx/{n}_{f:03d}.exr')
open('~/w/sx/'+n+'.py','w').write(f'''import sys,json;sys.argv=['fx.py','none'];exec(open('~/w/fx.py').read().split("if __name__=='__main__'")[0])
P=['~/w/sx/{n}_%03d.exr'%f for f in {L}];Q=[p for p in P for _ in range({st})];run([json.load(open(p[:-4]+'.json')) for p in Q],Q,[p[:-4]+'.jpg' if i%{st}=={st}-1 else None for i,p in enumerate(Q)],30)
from PIL import Image,ImageDraw
C=6;W,H={w},{w*9//16};im=Image.new('RGB',(C*W,-(-len(P)//C)*H))
for i,(p,f) in enumerate(zip(P,{L})):q=Image.open(p[:-4]+'.jpg');ImageDraw.Draw(q).text((6,6),str(f),fill='white');im.paste(q,(i%C*W,i//C*H))
im.save('~/w/sx/{n}.jpg')''')
subprocess.run(['~/w/v/bin/python','~/w/sx/'+n+'.py'])
