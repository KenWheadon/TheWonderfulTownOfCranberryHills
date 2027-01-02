"""sheet2.py OUT.jpg [--film] : the storyboard, two columns, to be read on a phone: picture with its big words, what is said, what happens, seconds."""
import os,sys,textwrap; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from PIL import Image,ImageDraw,ImageFont
from shots import SHOTS,START,TOTAL
import supers
F=lambda s,b=0: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
BG,INK,GR,GREEN=(250,247,238),(22,22,20),(110,102,90),(38,92,30); W,PH,G=760,428,28; B=H+'/../out/'+('draft' if '--film' in sys.argv else 'board')
C=[]
for i,s in enumerate(SHOTS):
    for k,t in enumerate(s['board']):
        f=min(round(s['s']*24),round(t*24)+1); im=Image.open(f"{B}/{s['id']}/{f:04d}.png").convert('RGB').resize((W,PH),Image.LANCZOS); im=supers.draw(im,s['sup'],t)
        w=s['what'] if isinstance(s['what'],str) else s['what'][k]; n=f"{i+1}{'ab'[k] if len(s['board'])>1 else ''}"; say=s['sub'] if (len(s['board'])==1 or (k==1)==(s['id']=='S04')) else ''; C.append((im,n,s['name'],START[s['id']],START[s['id']]+s['s'],say,w))
def wrap(d,t,f,w):
    L=[];c=''
    for x in t.split():
        if d.textlength((c+' '+x).strip(),font=f)>w: L.append(c); c=x
        else: c=(c+' '+x).strip()
    return L+[c] if c else L
d0=ImageDraw.Draw(Image.new('RGB',(9,9))); ft,fs,fw,fm=F(27,1),F(26,1),F(24),F(21)
H_=[PH+46+34*len(wrap(d0,'"%s"'%c[5] if c[5] else '',fs,W-8))+32*len(wrap(d0,c[6],fw,W-8))+26 for c in C]
rows=[max(H_[i:i+2]) for i in range(0,len(C),2)]; TOP=170; S=Image.new('RGB',(2*W+3*G,TOP+sum(rows)+G),BG); d=ImageDraw.Draw(S)
d.text((G,22),'A REGULAR GUY',font=F(58,1),fill=GREEN); d.text((G,98),'A business ad. He lives in the sewer and he will come and eat your pickles.',font=F(28),fill=INK); d.text((G,133),f'Storyboard. {len(SHOTS)} shots, about {round(TOTAL)} seconds.',font=F(24),fill=GR)
y=TOP
for r in range(len(rows)):
    for c in(0,1):
        i=2*r+c
        if i>=len(C): break
        im,n,nm,a,b,say,w=C[i]; x=G+c*(W+G); S.paste(im,(x,y)); d.rectangle((x,y,x+W-1,y+PH-1),outline=(30,30,30),width=2); d.text((x,y+PH+10),f'{n}. {nm}',font=ft,fill=GREEN); q=f'{a:.1f} to {b:.1f} s'; d.text((x+W-d.textlength(q,font=fm),y+PH+15),q,font=fm,fill=GR); yy=y+PH+48
        for l in wrap(d,'"%s"'%say if say else '',fs,W-8): d.text((x,yy),l,font=fs,fill=INK); yy+=34
        for l in wrap(d,w,fw,W-8): d.text((x,yy),l,font=fw,fill=(60,56,50)); yy+=32
    y+=rows[r]
S.save(sys.argv[1],quality=88); print(S.size,round(TOTAL,1))
