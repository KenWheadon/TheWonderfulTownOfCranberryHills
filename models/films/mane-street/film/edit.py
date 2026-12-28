"""Joins the shots, adds the title and end card, and lays in the sound."""
import bpy,subprocess,sys,os
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
O=os.path.expanduser('~/w/out'); W,H=1280,720; F='/usr/share/fonts/opentype/inter/Inter-%s.otf'
def card(lines,p):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for t,y,n,w in lines: d.text((W/2,y),t,font=ImageFont.truetype(F%w,n),fill=(255,250,240,255),anchor='mm')
    im.save(p)
card([('MANE STREET',596,92,'ExtraBold')],O+'/title.png'); card([('Always return your cart.',345,64,'ExtraBold'),('Car model: “Car Concept”, Khronos glTF Sample Assets, CC BY 4.0.   Horse motion: Mirada, ROME “3 Dreams of Black”, Apache 2.0.',686,15,'Regular')],O+'/end.png')
frames=[]
for s in SHOTS:
    for f in range(1,round(s['s']*24)+1):
        p=f"{O}/draft/{s['id']}/{f:04d}.png"
        if not os.path.exists(p): sys.exit('missing '+p)
        frames.append(p)
n=len(frames); tail=round(3.2*24)
open(O+'/list.txt','w').write(''.join(f"file '{p}'\nduration {1/24:0.6f}\n" for p in frames))
T=n/24
fc=(f"[0:v]fps=24,scale={W}:{H}:flags=lanczos,unsharp=5:5:0.5,tpad=stop_mode=clone:stop_duration={tail/24},trim=duration={T+tail/24:0.4f}[v];"
 f"[1:v]format=rgba,fade=in:st=0.6:d=0.6:alpha=1,fade=out:st=2.9:d=0.6:alpha=1[t];[2:v]format=rgba,fade=in:st={T+.75}:d=0.5:alpha=1[e];"
 f"[v]split[a][b];[b]gblur=14,eq=brightness=-0.16[bl];[bl]format=yuva420p,fade=in:st={T}:d=0.6:alpha=1[bf];[a][bf]overlay=enable='gte(t,{T})'[c];"
 f"[c][t]overlay=enable='lt(t,3.6)'[x];[x][e]overlay=enable='gte(t,{T+.7})',fade=in:d=0.5,fade=out:st={T+tail/24-.6}:d=0.6,format=yuv420p[o]")
dur=T+tail/24
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',O+'/list.txt','-loop','1','-t',str(dur),'-framerate','24','-i',O+'/title.png','-loop','1','-t',str(dur),'-framerate','24','-i',O+'/end.png','-i',O+'/sound.wav','-filter_complex',fc,'-map','[o]','-map','3:a','-c:v','libx264','-crf','17','-preset','slow','-af','volume=-2dB','-c:a','aac','-b:a','224k','-t',str(dur),'-movflags','+faststart',sys.argv[1]],check=True); print(n,dur)
