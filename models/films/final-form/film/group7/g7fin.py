# g7fin.py s12|s13b : frames in fr/ -> clip, contact sheet, sharpness of odd and even frames
import sys,json,subprocess as sp,os,shutil,cv2,numpy as np
S=sys.argv[1];ED={n:(a,k) for q in 'sob' for n,a,k in json.load(open(f'~/w/g7/edit_{q}.json'))}
O={'s13b':['bath','kid','office','eelw','eelc']}
O['s12']=[n for n,(a,k) in ED.items() if a<1799]
fs=[a+i for n in O[S] for a,k in[ED[n]] for i in range(k)];miss=[f for f in fs if not os.path.exists(f'~/w/fr/{f:05d}.jpg')];assert not miss,(len(miss),miss[:5])
d=f'~/w/lnk_{S}';shutil.rmtree(d,ignore_errors=True);os.makedirs(d)
for i,f in enumerate(fs):os.symlink(f'~/w/fr/{f:05d}.jpg',f'{d}/{i:05d}.jpg')
o=f'~/w/g7/{S}.mp4'
sp.run(['/usr/local/bin/ffmpeg','-v','error','-y','-framerate','24','-i',d+'/%05d.jpg','-vf','scale=in_range=pc:out_range=tv:out_color_matrix=bt709','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',o],check=True)
c=5;T=[]
for n in O[S]:
    a,k=ED[n];im=cv2.resize(cv2.imread(f'~/w/fr/{a+int(k*.55):05d}.jpg'),(480,270),interpolation=3);cv2.putText(im,n,(8,20),0,.55,(255,255,255),1,16);T.append(im)
while len(T)%c:T.append(T[0]*0)
cv2.imwrite(f'~/w/g7/{S}.jpg',np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]),[1,92])
print(S,len(fs),len(fs)/24,os.path.getsize(o)>>20,'MB')
