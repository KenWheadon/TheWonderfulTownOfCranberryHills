"""black, frozen or jumping pictures"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,numpy as np; from shots import SHOTS; from PIL import Image
for s in SHOTS:
    n=round(s['s']*24); D=[];p=None
    for i in range(1,n+1):
        f=f"{os.path.dirname(os.path.dirname(os.path.abspath(__file__)))}/out/draft/{s['id']}/{i:04d}.png"
        if not os.path.exists(f): D.append((0,i)); p=None; print(s['id'],'missing from',i); break
        a=np.asarray(Image.open(f).convert('L').resize((192,108)),np.float32)
        if a.mean()<20: print(s['id'],i,'dark')
        if p is not None: D.append((float(np.abs(a-p).mean()),i))
        p=a
    v=np.array([d for d,_ in D]); m=np.median(v); print(s['id'],n,'typical %.2f'%m,'biggest',[(i,round(d,1)) for d,i in sorted(D)[-3:]])
