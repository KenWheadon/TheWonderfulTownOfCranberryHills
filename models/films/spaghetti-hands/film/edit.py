import re,os,subprocess
from PIL import Image,ImageDraw,ImageFont
os.chdir(os.path.expanduser('~/w')); n=dict((a,int(b)) for b,a in re.findall(r"@shot\((\d+).*?\)\ndef (s\d\d)",open('shots.py').read()))
G={'s06':1.32,'s07':1.38,'s12':1.12}; W,H=1920,1080
import glob; F=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Bold' in f and 'Sans' in f and 'Mono' not in f and 'Oblique' not in f and 'Italic' not in f]; print(F[:3])
last=Image.new('RGB',(W,H),(18,15,13)); d=ImageDraw.Draw(last); f=ImageFont.truetype(F[0],104); t='SPAGHETTI HANDS'; w=sum(d.textlength(c,font=f)+10 for c in t); x=(W-w)/2
for c in t: d.text((x,H/2-70),c,font=f,fill=(214,58,32)); x+=d.textlength(c,font=f)+10
out='~/w/final.mp4'
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','snd/mix.wav','-vf','unsharp=5:5:0.45,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','20','-preset','medium','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-af','loudnorm=I=-16:TP=-1.5:LRA=14,aresample=48000','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
k=0
for s in sorted(n):
    lut=[min(255,round(255*(i/255)**(1/G.get(s,1)))) for i in range(256)]*3
    for i in range(n[s]): p.stdin.write(Image.open(f'out/{s}_{i:04d}.jpg').convert('RGB').resize((W,H),Image.LANCZOS).point(lut).tobytes()); k+=1
for i in range(60): p.stdin.write(last.tobytes() if i<44 else Image.eval(last,lambda v,i=i:int(v*(60-i)/16)).tobytes()); k+=1
p.stdin.close(); print(p.wait(),k,k/24)
