# shimmer.py clip... : per second, how far each frame's sharpness sits from the mean of its two neighbours, odd against even frames
import sys,cv2,numpy as np
for f in sys.argv[1:]:
    c=cv2.VideoCapture(f);v=[];m=[];p=None
    while 1:
        ok,a=c.read()
        if not ok:break
        g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32);v.append(cv2.Laplacian(g,cv2.CV_32F).std());s=g[::4,::4];m.append(0 if p is None else abs(s-p).mean());p=s
    v=np.log(np.array(v)+1e-3);d=v[1:-1]-(v[:-2]+v[2:])/2;sg=np.where(np.arange(1,len(v)-1)%2,1,-1);r=[(k,100*np.median(d[k*24:k*24+24]*sg[k*24:k*24+24])) for k in range(len(d)//24)]
    print(f.split('/')[-1],'secs with pulse >4%:',[(k,round(x)) for k,x in r if abs(x)>4],'median %.1f%%'%np.median([abs(x) for _,x in r]))
