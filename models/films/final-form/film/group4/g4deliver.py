"""g4deliver.py SCENE: grade every frame, encode, line times, contact sheet, sound, then copy to the shared clips folder under a temporary name and rename"""
import sys,os,json,subprocess,shutil,glob
from PIL import Image,ImageDraw
S=sys.argv[1];O=f'~/w/g4/{S}';C='~/w/share/clips';E=json.load(open(O+'/edit.json'));N=sum(e[2] for e in E);A={n:a/24 for n,a,k in E}
LINES=dict(b2=[('b2_01','run',1.2),('b2_02','end',.8)],s13a=[('s13_01','give',.75),('s13_02','give',2.45)],
 s6=[('s6_01','news',1.35),('s6_02','ask',.55),('s6_03','ask',2.45)],
 s5=[('s5_01','lid',4.15),('s5_02','pud1',.95),('s5_03','eel2',.75),('s5_04','pud2',.65),('s5_05','red',1.6),('s5_06','two',.85),('s5_07','two',2.65),('s5_08','two',4.95),('s5_09','doors',.3)])[S]
ok=lambda f:os.path.exists(f'{O}/ex/{f:05d}.exr');cut={x for n,a,k in E for x in(a,a+k-1)}
miss=[f for f in range(N) if not ok(f) and (f in cut or not(ok(f-1) and ok(f+1)))];assert not miss,(len(miss),miss[:5])
r=lambda *a:subprocess.run(a,check=True)
if '--nograde' not in sys.argv:r('~/w/v/bin/python','g4grade.py',S,'film')
r('~/w/v/bin/python','g4sfx.py',S)
r('ffmpeg','-y','-loglevel','error','-framerate','24','-i',O+'/fr/%05d.jpg','-vf','scale=out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','14','-preset','medium','-frames:v',str(N),f'{O}/{S}.mp4')
json.dump({'lines':[[k,round(A[s]+o,3)] for k,s,o in LINES]},open(f'{O}/{S}.json','w'))
w,h=480,270;c=3;im=Image.new('RGB',(c*w,-(-len(E)//c)*h));d=ImageDraw.Draw(im)
for i,(n,a,k) in enumerate(E):p=(i%c*w,i//c*h);im.paste(Image.open(f'{O}/fr/{a+k//2:05d}.jpg').resize((w,h)),p);d.text((p[0]+5,p[1]+4),f'{n} {a/24:.1f}s',fill=(255,255,0))
im.save(f'{O}/{S}.jpg',quality=88)
if '--copy' in sys.argv:
    os.makedirs(C,exist_ok=True)
    for f in(f'{S}_sfx.wav',f'{S}.json',f'{S}.jpg',f'{S}.mp4'):shutil.copyfile(f'{O}/{f}',f'{C}/.tmp_g4_{f}');os.replace(f'{C}/.tmp_g4_{f}',f'{C}/{f}')
    os.makedirs('~/w/share/src/group4',exist_ok=True)
    for f in glob.glob('~/w/g4*.py')+glob.glob('~/w/g4*.sh')+['~/w/kartworld.py','~/w/env.py','~/w/car.py']:shutil.copyfile(f,'~/w/share/src/group4/'+os.path.basename(f))
print(subprocess.run(['ffprobe','-v','error','-show_entries','stream=width,height,nb_frames,pix_fmt,duration','-of','csv=p=0',f'{O}/{S}.mp4'],capture_output=True,text=True).stdout,open(f'{O}/{S}.json').read())
