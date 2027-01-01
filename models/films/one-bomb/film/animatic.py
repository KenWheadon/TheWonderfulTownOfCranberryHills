"""animatic.py SOUND.wav OUT.mp4 : the board pictures, each held for as long as its shot lasts, with the rough sound"""
import bpy,sys,os,subprocess; from shots import SHOTS,START; from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__)); D=H+'/../out/ani'; os.makedirs(D,exist_ok=True); F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',20); L=[]; done=0
for i,s in enumerate(SHOTS):
    b=s['board']; e=[(p+q)/2 for p,q in zip(b,b[1:])]+[s['s']]; t0=0
    for k,(t,t1) in enumerate(zip(b,e)):
        f=f"{min(round(t*24)+1,round(s['s']*24)):04d}"; im=Image.open(f"{H}/../out/board/{s['id']}/{f}.png").convert('RGB').resize((960,540),Image.LANCZOS); d=ImageDraw.Draw(im); d.text((14,512),f"{i+1}  {s['name']}   storyboard, rough sound",font=F,fill='white',stroke_width=2,stroke_fill='black'); p=f'{D}/{s["id"]}_{k}.png'; im.save(p)
        n=round((START[s['id']]+t1)*24)-done; done+=n; L.append(f"file '{p}'\nduration {n/24:.6f}\n"); t0=t1
open(D+'/l.txt','w').write(''.join(L)+f"file '{p}'\n"); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',D+'/l.txt','-i',sys.argv[1],'-r','24','-c:v','libx264','-crf','25','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[2]],check=True); print(done/24)
