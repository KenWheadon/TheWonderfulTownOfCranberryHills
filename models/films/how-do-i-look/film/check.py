"""black, frozen or jumping pictures"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,numpy as np; from shots import FILM as SHOTS,IN,OUT; from PIL import Image
for s in SHOTS:
    a0,n=round(IN[s['id']]*24)+1,round(OUT[s['id']]*24); D=[];p=None
    for i in range(a0,n+1):
        f=os.path.expanduser(f"~/w/out/draft/{s['id']}/{i:04d}.png")
        if not os.path.exists(f): D.append((0,i)); p=None; print(s['id'],'missing from',i); break
        a=np.asarray(Image.open(f).convert('L').resize((192,108)),np.float32)
        if a.mean()<20: print(s['id'],i,'dark')
        if p is not None: D.append((float(np.abs(a-p).mean()),i))
        p=a
    v=np.array([d for d,_ in D]); m=np.median(v); print(s['id'],n,'typical %.2f'%m,'biggest',[(i,round(d,1)) for d,i in sorted(D)[-3:]])
