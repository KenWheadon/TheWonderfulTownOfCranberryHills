# msheet.py scene out n shot... : n frames spread over each shot, one row per shot
import sys,json,cv2,numpy as np
S,O,n,*Q=sys.argv[1:];n=int(n);ED={a:(b,c) for a,b,c in json.load(open(f'~/w/{S}/edit.json'))}
cv2.imwrite(O,np.vstack([np.hstack([cv2.resize(cv2.imread(f'~/w/{S}/fr/{int(ED[q][0]+(ED[q][1]-1)*(i+.5)/n):05d}.jpg'),(320,180),interpolation=cv2.INTER_AREA) for i in range(n)]) for q in Q]))
