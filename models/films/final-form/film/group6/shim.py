# odd against even sharpness in a finished clip : shim.py clip start seconds
import cv2,sys,numpy as np
c=cv2.VideoCapture(sys.argv[1])
for a in sys.argv[2:]:
    c.set(1,int(float(a)*24));L=[]
    for _ in range(24):L.append(cv2.Laplacian(cv2.cvtColor(c.read()[1],7),5).std())
    L=np.array(L);print(a,'even %.2f odd %.2f'%(L[0::2].mean(),L[1::2].mean()))
