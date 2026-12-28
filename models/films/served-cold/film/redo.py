# move the pictures where the first phrase of a recut line is spoken aside, so they are rendered again
import sys,os,json; sys.path.insert(0,'film'); import bpy; from shots import SHOTS
W=json.load(open('film/words.json')); N='m3 m4 m6 m7 m8 m10 m11 m12 m13 m14 s3 s4 s7 s17 s18'.split(); tot=0; ids=[]
for s in SHOTS:
    for n,t in s.get('vo',[]):
        if n in N:
            n1=round(s['s']*24); a=max(1,int((t-.10)*24)); b=n1 if n=='m12' else min(n1,int((t+W[n][0][1]+.15)*24)+2); os.makedirs(f"old/v1/{s['id']}",exist_ok=True)
            for f in range(a,b+1): os.rename(f"out/draft/{s['id']}/{f:04d}.png",f"old/v1/{s['id']}/{f:04d}.png")
            tot+=b-a+1; ids.append(s['id']); print(s['id'],n,a,b,end=' | ')
print(tot); open('ids.txt','w').write('\n'.join(ids))
