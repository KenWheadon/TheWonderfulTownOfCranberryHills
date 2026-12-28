# pulse.py scene : sharpness of odd against even frames, brightness jumps, biggest frame change, per shot
import sys,json,cv2,numpy as np
S=sys.argv[1]
for n,a,k in json.load(open(f'~/w/{S}/edit.json')):
    I=[cv2.imread(f'~/w/{S}/fr/{f:05d}.jpg',0) for f in range(a,a+k)];s=np.array([cv2.Laplacian(i,cv2.CV_32F).var() for i in I]);r=s[1:-1]/(.5*(s[:-2]+s[2:]));m=np.array([i.mean() for i in I]);d=np.array([cv2.absdiff(x,y).mean() for x,y in zip(I,I[1:])]);p=r[0::2].mean()/r[1::2].mean();print(n,'odd/even',round(p,2),'PULSE' if abs(p-1)>.13 else '','jump',abs(np.diff(m)).max().round(1),'maxdiff',d.max().round(1),'at',int(d.argmax()),'med',np.median(d).round(1))
