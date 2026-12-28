# g7auto.py seconds : grade every shot whose frames are all there and that has no graded frames yet
import sys,os,json,time,subprocess as sp
HALF='tear pen last write bite five ask read again filed cry kid eelw eelc bath'.split()
E=[(n,a,k) for q in 'sob' for n,a,k in json.load(open(f'~/w/g7/edit_{q}.json'))];t0=time.time();X=lambda f,e:os.path.exists(f'~/w/{"fr" if e=="jpg" else "ex"}/{f:05d}.{e}')
while 1:
    left=[(n,a,k) for n,a,k in E if not all(X(f,'jpg') for f in range(a,a+k))]
    rd=[n for n,a,k in left if all(X(f,'json') for f in range(a,a+k)) and all(X(f,'exr') for i,f in enumerate(range(a,a+k)) if not(n in HALF and i%2 and i!=k-1))]
    if rd:sp.run(['~/w/v/bin/python','~/w/fx.py',rd[0]],stdout=sp.DEVNULL)
    if not left or time.time()-t0>float(sys.argv[1]):break
    if not rd:time.sleep(8)
print('left',[n for n,*_ in left])
