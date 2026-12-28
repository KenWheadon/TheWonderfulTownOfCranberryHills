"""chk.py scene : sharpness pulse and jump numbers per shot, and a strip of the finished clip"""
import cv2,json,sys,numpy as np
S=sys.argv[1];E={n:(a,k) for n,a,k in json.load(open('edit.json'))};c=cv2.VideoCapture(f'out/{S}.mp4');G=[]
while 1:
    o,i=c.read()
    if not o:break
    G.append(cv2.resize(i,(640,360),interpolation=cv2.INTER_AREA) );G[-1]=(G[-1],cv2.Laplacian(cv2.cvtColor(i,6),cv2.CV_32F).std())
b=0;T=[]
for n in json.load(open('scenes.json'))[S]:
    k=E[n][1];q=[g[1] for g in G[b:b+k]];p=np.mean([abs(q[i]-(q[i-1]+q[i+1])/2)/q[i] for i in range(1,k-1) if i%2])*100 if min(q)>0 else -1
    d=[np.abs(G[b+i][0].astype(int)-G[b+i-1][0]).mean() for i in range(1,k)];print(f'{n}: pulse {p:.1f}% motion med {np.median(d):.2f} max {max(d):.1f}@{np.argmax(d)+1}',end=' | ');T+=[(b+int(k*u),n) for u in(.12,.5,.88)];b+=k
print(len(G));R=[cv2.resize(G[f][0],(400,225)) for f,_ in T];c=6
while len(R)%c:R.append(R[-1]*0)
cv2.imwrite(f't/chk_{S}.jpg',np.vstack([np.hstack(R[i:i+c]) for i in range(0,len(R),c)]))
