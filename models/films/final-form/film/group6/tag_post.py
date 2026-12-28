"""credits, sound, json and assembly of the tag"""
import sys,json,subprocess,os,glob;sys.path.insert(0,'~/w/g6')
from sfx import *
from PIL import Image,ImageDraw,ImageFont
W='~/w/sm/';O='~/w/g6/out/';ED={n:(a/24,k/24) for n,a,k in json.load(open(W+'edit.json'))};PIC=602;TOT=840
if 'credits' in sys.argv or 'all' in sys.argv:
    F=lambda z,b=True:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),z)
    L=[('t','FINAL FORM'),('',''),('Mr. Finley','Still Mr. Finley'),('Dry Eye Eel','Slightly damp'),('Tracksuit Crab','Gummies'),('The rest of the crabs','Fending for themselves'),('Sewer Man','The queue'),('The clerk','Pantry'),('The notary','Real fingers'),('The news anchor','Not at liberty to say'),('The gnomes','Full'),('',''),('s','No beans appear in this programme.'),('s','There are no beans.')]
    H=60;im=Image.new('L',(1280,H*len(L)+60),0);d=ImageDraw.Draw(im)
    for i,(a,b) in enumerate(L):
        y=30+i*H
        if a=='t':d.text((640,y),b,font=F(50),fill=235,anchor='mm')
        elif a=='s':d.text((640,y),b,font=F(25,False),fill=190,anchor='mm')
        elif a:d.text((620,y),a,font=F(25,False),fill=165,anchor='rm');d.text((660,y),b,font=F(27),fill=230,anchor='lm')
    A=np.asarray(im,np.float32)/255;h=len(A);n=TOT-PIC;c=np.array([238,226,200.]);v=(720+h)/(n-14)
    for i in range(n):
        y=720-v*max(0,i-4);k=int(np.floor(y));fr=y-k;f=np.zeros((722,1280),np.float32);a0,a1=max(0,k),min(721,k+h)
        if a1>a0:f[a0:a1]+=A[a0-k:a1-k]*(1-fr);f[a0+1:a1+1]+=A[a0-k:a1-k]*fr
        yy=np.arange(720);e=np.clip(np.minimum(yy,719-yy)/70,0,1)[:,None];Image.fromarray((f[:720]*e)[...,None].__mul__(c).clip(0,255).astype(np.uint8)).save(W+f'fr/{PIC+i:05d}.jpg',quality=95)
if 'snd' in sys.argv or 'all' in sys.argv:
    m=Mix(35.0,wet=.20,tone=.011,hum=.0032);e=lambda n:ED[n][0]
    m.put(e('wide')+1.3,swish(.95,500,3000),.10,-.1);m.put(e('wide')+2.2,thud(110,.05),.22)
    def lid(t,g=.09):m.put(t,swish(.6,900,5000,2),g)
    lid(e('opn')+.3);m.put(e('again')+.2,swish(.5,700,3500,2),.08);m.put(e('again')+.73,add(thud(150,.04),.5*tap(400,2600,.02)),.24);lid(e('again')+1.45)
    m.put(e('opn')+1.0,bp(noise(3.),3000,9000)*env(3*SR,.4,.9),.004)
    s=e('sit');m.put(s-.05,add(thud(190,.03),tap()*.7),.26,.25);m.put(s+.13,add(thud(180,.03),tap()*.7),.24,.3);m.put(s+.2,swish(1.6,180,1500),.16);m.put(s+1.6,swish(1.7,160,1300),.17);m.put(s+3.25,thud(70,.10),.42)
    for i in range(7):m.put(s+.5+i*.4,ring([420+rng.uniform(-60,60),910],[.03,.02],[.5,.3],.15),.035,.1)
    b=e('eat');m.put(b+.5,swish(.12,500,3800),.20)
    for i in range(7):m.put(b+.95+i*.27,swish(.11,350,2400),.10)
    q=e('enough');m.put(q+.15,swish(.5,250,1500),.06);m.boots(q+2.75,q+5.02,.008,.36,p=2.);m.boots(25.08,26.6,.30,.02,den=(.02,.07),p=.6)
    m.chew(25.25,34.4,.20,.045,.7);m.chew(25.6,33.8,.12,.09,.8)
    for t_ in(27.9,31.6):m.put(t_,swish(.35,120,420,1),.16,.3)
    m.put(34.35,ring([1568,3136,4704],[.8,.4,.2],[.5,.25,.1],.65),.10,.25);m.write(O+'tag_sfx.wav',.15)
json.dump(dict(lines=[['t_01',round(ED['wide'][0]+1.35,3)],['t_02',round(ED['enough'][0]+1.15,3)]]),open(O+'tag.json','w'))
if 'vid' in sys.argv or 'all' in sys.argv:
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',W+'fr/%05d.jpg','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','-r','24','-movflags','+faststart',O+'tag.mp4'],check=True)
    ks=[int((a+k*.6)*24) for a,k in ED.values()]+[720];ims=[Image.open(W+f'fr/{k:05d}.jpg').resize((640,360)) for k in ks];S=Image.new('RGB',(1920,360*-(-len(ims)//3)));[S.paste(x,(i%3*640,i//3*360)) for i,x in enumerate(ims)];S.save(O+'tag.jpg',quality=88)
