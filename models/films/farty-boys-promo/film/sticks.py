"""sticks.py out.png clip[:t0:t1] ... : stick-figure strips, 14 poses each, with times in seconds"""
import sys,numpy as np
from PIL import Image,ImageDraw
from mocap import clip
rows=sys.argv[2:]; N=14; W,H=112,128; im=Image.new('RGB',(N*W,len(rows)*H),'white'); d=ImageDraw.Draw(im)
for r,a in enumerate(rows):
    a=a.split(':'); c=clip(a[0]); t0=float(a[1]) if len(a)>1 else 0; t1=float(a[2]) if len(a)>2 else c.len
    for k in range(N):
        t=t0+(t1-t0)*k/(N-1); p=c.P[min(c.n-1,int(t/c.dt))]; q=p-p[0]*[1,1,0]; v=np.array([[.8,.6,0],[0,0,1]]); s=52
        xy=np.stack([k*W+W/2+(q@v[0])*s, r*H+H-14-(q[:,2]-c.floor)*s],1)
        for j,n in enumerate(c.names):
            if c.par[j]>=0: d.line([tuple(xy[c.par[j]]),tuple(xy[j])],fill='#c22' if 'Left' in n else '#22c' if 'Right' in n else 'black',width=2)
        h=xy[c.i['Head']]; d.ellipse([h[0]-5,h[1]-9,h[0]+5,h[1]+1],outline='black'); d.text((k*W+2,r*H+H-12),f'{t:.2f}',fill='#555')
    d.text((2,r*H+1),a[0],fill='red')
im.save(sys.argv[1])
