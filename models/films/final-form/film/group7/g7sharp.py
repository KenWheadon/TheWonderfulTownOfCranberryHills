# shots : sharpness (std of the Laplacian) of real against made frames after grading
import sys,cv2,json
ED={n:(a,k) for q in 'sob' for n,a,k in json.load(open(f'~/w/g7/edit_{q}.json'))}
for n in sys.argv[1:]:
    a,k=ED[n];v=[cv2.Laplacian(cv2.imread(f'~/w/fr/{a+i:05d}.jpg',0),cv2.CV_32F).std() for i in range(20,min(k,44))];print(n,round(sum(v[::2])/len(v[::2]),2),round(sum(v[1::2])/len(v[1::2]),2))
