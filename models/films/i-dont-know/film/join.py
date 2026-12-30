"""join.py OUT.mp4 : checks that every picture is there, makes the tape look like tape, writes the credits on the last card, and makes the film with its sound (out/mix.wav). SRC=out/draft, BR=2600 (kbit/s), ANY=1 for a rough cut that holds the last picture there is"""
import bpy,sys,os,shutil,subprocess,glob; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); os.chdir(H+'/..')
from shots import SHOTS; import card as C; from tape import tape
from PIL import Image,ImageDraw,ImageFont
SRC=os.environ.get('SRC','out/draft'); ANY=os.environ.get('ANY'); BR=int(os.environ.get('BR',2600)); OUT=sys.argv[1]; L=[];bad=0; shutil.rmtree('out/title',ignore_errors=True); os.makedirs('out/title'); FT=lambda w,z:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf'%w,z)
def over(p,q,dr): im=Image.open(p).convert('RGBA').resize((960,540)); o=Image.new('RGBA',im.size,(0,0,0,0)); dr(ImageDraw.Draw(o)); Image.alpha_composite(im,o).convert('RGB').save(q,compress_level=1); return q
for s in SHOTS:
    n=round(s['s']*24); f=[f"{SRC}/{s['id']}/{i:04d}.png" for i in range(1,n+1)]; m=[x for x in f if not os.path.exists(x)]
    if m and ANY:
        have=[x for x in f if os.path.exists(x)] or sorted(glob.glob(f"out/board/{s['id']}/*.png")); g=[]; last=have[0]
        for x in f: last=x if os.path.exists(x) else last; g.append(last)
        f=g
    elif m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    for i in range(n):
        t=i/24; q=f"out/title/{s['id']}_{i+1:04d}.png"
        if s.get('mono'): tape(Image.open(f[i]).convert('RGB').resize((960,540)),s,t).save(q,compress_level=1); f[i]=q
        for x,a,b in s.get('sub',[]):
            if a<=t<b: al=min(1,(t-a)/.12+.05,(b-t)/.12+.01); f[i]=over(f[i],q,lambda d:d.text((480,496),f'[{x}]',font=FT('SemiBold',36),anchor='mm',fill=(255,255,255,int(255*al)),stroke_width=5,stroke_fill=(10,8,10,int(240*al))))
        if s['size']=='Card':
            a=lambda t0:int(255*min(1,max(0,t-t0)/.2))
            def dr(d):
                C.title(d,FT,a(0.05))
                for y,x,w,z,t0 in C.LINES: d.text((480,y),x,font=FT(w,z),anchor='mm',fill=(255,240,214,a(t0)),stroke_width=4 if z>14 else 3,stroke_fill=(*C.EDGE,a(t0)))
            f[i]=over(f[i],q,dr)
    L+=f
print(len(L),'pictures',len(L)/24,'s')
if bad: sys.exit(1)
shutil.rmtree('out/seq',ignore_errors=True); os.makedirs('out/seq'); [os.symlink(os.path.abspath(x),f'out/seq/{i:05d}.png') for i,x in enumerate(L)]
V=['-framerate','24','-i','out/seq/%05d.png']; X=['-frames:v',str(len(L)),'-vf','format=yuv420p','-c:v','libx264','-preset',os.environ.get('PRE','slow'),'-profile:v','high','-b:v',f'{BR}k','-maxrate',f'{BR*3}k','-bufsize',f'{BR*4}k','-passlogfile','out/pass']; ff=['ffmpeg','-v','error','-y']
subprocess.run(ff+V+X+['-pass','1','-an','-f','null','/dev/null'],check=True); subprocess.run(ff+V+['-i','out/mix.wav']+X+['-pass','2','-c:a','aac','-b:a','160k','-movflags','+faststart',OUT],check=True)
print(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames,duration:format=size','-of','csv=p=0',OUT],capture_output=True,text=True).stdout)
