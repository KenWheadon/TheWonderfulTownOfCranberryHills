# g7jump.py clip : flags frames whose change from the last is far above their neighbours' (cuts expected at shot starts)
import sys,cv2,numpy as np,json
c=cv2.VideoCapture(f'~/w/g7/{sys.argv[1]}.mp4');p=None;D=[]
while 1:
    ok,f=c.read()
    if not ok:break
    g=cv2.resize(f,(160,90),interpolation=3).astype(np.float32);D.append(0 if p is None else abs(g-p).mean());p=g
D=np.array(D);print(len(D),'cuts/jumps',[i for i in range(1,len(D)) if D[i]>3*np.median(D[max(0,i-8):i+9])+1.5],'still',int((D[1:]==0).sum()))
