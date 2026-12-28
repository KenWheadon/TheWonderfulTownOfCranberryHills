# compare a made frame with the rendered one: ci.py dir frame out.jpg
import sys,os;os.environ.setdefault('SCENE','s10');sys.argv,A=['x','still'],sys.argv[1:]
sys.path.insert(0,'~/w/g6');exec(open('~/w/g6/fx.py').read())
d,f=A[0],int(A[1]);p=f'{d}/{f:05d}.exr';r=tone(load0(p)[0]);m=tone(between(p)[0]);x=np.abs(r.astype(int)-m).max(-1)
sh=lambda a:cv2.Laplacian(cv2.cvtColor(a,cv2.COLOR_RGB2GRAY),cv2.CV_32F).std()
print(f,'diff>24: %.2f%%'%((x>24).mean()*100),'sharp real %.2f made %.2f'%(sh(r),sh(m)));cv2.imwrite(A[2],np.hstack([r,m])[...,::-1])
