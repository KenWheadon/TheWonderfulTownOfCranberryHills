"""make.py OUT.mp4 : the timed rough storyboard: drawn panels, lines underneath, rough voices and sounds."""
import sys,os,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from board import B
W_=os.path.expanduser('~/w/'); SR=44100; FPS=24; W,H,FT=1280,720,120
run=lambda c,**k:subprocess.run(c,check=True,capture_output=True,**k).stdout
load=lambda p:np.frombuffer(run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).astype(float)
def fade(a,i=.004,o=.08): a=a.copy(); n,m=int(i*SR),min(int(o*SR),len(a)//2); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
font=lambda s,n='ComicNeue-Bold.ttf':ImageFont.truetype(W_+'fonts/'+n,s)
sh=[]; t0=0; vo=[]; fx=[]; NAME=dict(s='SHRIMP DETECTIVE',n='SHRIMP DETECTIVE, narrating',j='JUDGE',p='PROSECUTOR',k='OFFICER',l='OFFICER',b='BAILIFF',w='EYE WITNESS')
for id,tail,L,SF,mv in B:
    t=0; subs=[]
    for n,who,txt,gap in L:
        a=load(W_+f'bw/vo/{n}.mp3'); a=a/np.sqrt((a[abs(a)>.03]**2).mean()); t+=gap; vo.append((t0+t,a)); txt=txt+'...' if n=='j12' else '...'+txt if n=='j13' else txt; subs.append((t,NAME[who]+':  '+txt)); t+=len(a)/SR
    for f,s,d,at,g in SF: fx.append((t0+(t+float(at[2:]) if isinstance(at,str) else at),f,s,d,g))
    n=round((t+tail)*FPS); sh.append((id,n,subs,mv)); t0+=n/FPS
N=int(t0*SR)+SR//2; V=np.zeros(N); X=np.zeros(N)
def put(b,a,t,g): i=int(t*SR); a=a[:N-i]; b[i:i+len(a)]+=a*g
for t,a in vo: put(V,fade(a),t,.17)
S={}
def sf(n):
    if n not in S: a=load(W_+f'sfx/{n}.mp3'); S[n]=a/abs(a).max()
    return S[n]
for t,f,s,d,g in fx:
    if f=='BANG': put(X,fade(sf('revolver')[:SR],.001,.5),t,.75*g); continue
    if f=='splat': put(X,fade(sf('splurt')),t,.45*g); put(X,fade(sf('spag')),t+.12,.40*g); continue
    put(X,fade(sf(f)[int(s*SR):int((s+d)*SR)]),t,.45*g)
rm=sf('room'); rm=np.tile(rm[:int(20*SR)],int(N/SR/20)+1)[:N]; M=V+X+rm*.012
run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=2,loudnorm=I=-15:TP=-3:LRA=9','-ar','48000','/tmp/bw.wav'],input=M.astype('<f4').tobytes())
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H+FT}','-r',str(FPS),'-i','-','-i','/tmp/bw.wav','-c:v','libx264','-preset','veryfast','-crf','28','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart','-shortest',sys.argv[1]],stdin=subprocess.PIPE)
clock=0
for k,(id,n,subs,mv) in enumerate(sh):
    im=Image.open(W_+f'rough12/{id}.png').convert('RGB')
    if id=='0a':
        im=Image.open(W_+'roughpages12/00.png').convert('RGB')
    s=max(W/im.width,H/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS); rx,ry=im.width-W,im.height-H; mv=mv or (.42,.42); a=np.asarray(im)
    last=None
    for i in range(n):
        u=i/max(1,n-1); u=min(1,max(0,(u-.1)/.8)) if mv[0]!=mv[1] else 0; u=u*u*(3-2*u); y=round(ry*(mv[0]+(mv[1]-mv[0])*u)); x=rx//2; c=[q for q in subs if q[0]-.05<=i/FPS]; c=c[-1][1] if c else ''
        if (y,c)!=last:
            F=Image.new('RGB',(W,H+FT),(22,22,24)); F.paste(im.crop((x,y,x+W,y+H)),(0,0)); d=ImageDraw.Draw(F); fs=34
            while d.textlength(c,font=font(fs))>W-190: fs-=1
            d.text((28,H+FT/2),c,font=font(fs),fill=(255,255,255),anchor='lm'); d.text((W-24,H+38),f'Shot {k+1}',font=font(24),fill=(170,170,175),anchor='rm'); d.text((W-24,H+80),f'{n/FPS:.1f} s',font=font(24),fill=(170,170,175),anchor='rm'); buf=F.tobytes(); last=(y,c)
        p.stdin.write(buf)
    print(k+1,id,round(clock,1),round(n/FPS,2)); clock+=n/FPS
p.stdin.close(); p.wait(); print('TOTAL',clock)
