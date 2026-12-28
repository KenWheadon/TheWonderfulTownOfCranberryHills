"""cut.py FRAMES_DIR SOUND.wav OUT.mp4 [height] : joins the shots, fills skipped frames, adds title and sound"""
import sys,os,glob,subprocess,tempfile
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
import imageio_ffmpeg; FF=imageio_ffmpeg.get_ffmpeg_exe()
D,W,O=sys.argv[1:4]; H=int(sys.argv[4]) if len(sys.argv)>4 else 720; w=H*16//9; T=tempfile.mkdtemp()
def run(*a): subprocess.run([FF,'-v','error','-y',*map(str,a)],check=True)
im=Image.new('RGBA',(w,H)); d=ImageDraw.Draw(im); f=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf',H//11); s='A Regular Day'; x=(w-d.textlength(s,f))/2; y=H*.10
im2=Image.new('RGBA',(w,H)); d2=ImageDraw.Draw(im2); d2.text((x+2,y+2),s,font=f,fill=(20,24,40,150)); d2.text((x,y),s,font=f,fill=(255,252,244,255)); im2.save(T+'/title.png')
L=open(T+'/list','w')
for S in SHOTS:
    n=round(S['s']*24); F=sorted(glob.glob(f"{D}/{S['id']}/*.png")); k=[int(p[-8:-4]) for p in F]; assert k,S['id']; gap=k[1]-k[0]; full=len(k)>=n*.98; o=f"{T}/{S['id']}.mp4"
    if not full: assert all(b-a==gap for a,b in zip(k,k[1:])),(S['id'],'uneven frames')
    q=f"{T}/{S['id']}.txt"; open(q,'w').write(''.join(f"file '{p}'\nduration {(1 if full else gap)/24}\n" for p in F)+f"file '{F[-1]}'\n")
    v=f"fps={24 if full else 24/gap}"+('' if full else ",minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none")+f",scale={w}:{H}:flags=lanczos,tpad=stop_mode=clone:stop=48,trim=end_frame={n},setpts=PTS-STARTPTS"
    if S['id']=='S01': v+=",fade=t=in:d=0.8"
    if S is SHOTS[-1]: v+=f",fade=t=out:st={S['s']-.5}:d=0.5"
    a=['-f','concat','-safe',0,'-i',q]
    if S['id']=='S01': a+=['-loop',1,'-t',S['s'],'-r',24,'-i',T+'/title.png','-filter_complex',f"[0:v]{v}[a];[1:v]format=rgba,fade=t=in:st=0.9:d=0.9:alpha=1,fade=t=out:st=3.6:d=0.8:alpha=1[t];[a][t]overlay=shortest=1,format=yuv420p[v]",'-map','[v]']
    else: a+=['-vf',v+',format=yuv420p']
    run(*a,'-frames:v',n,'-r',24,'-c:v','libx264','-crf',16,'-preset','veryfast',o); L.write(f"file '{o}'\n"); print(S['id'],n,'full' if full else f'every {gap}',flush=True)
L.close(); run('-f','concat','-safe',0,'-i',T+'/list','-i',W,'-c:v','libx264','-crf',19,'-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O); print(O,os.path.getsize(O)//1000,'kB')
