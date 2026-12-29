import os,sys,textwrap,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
import os as _os; BOOKDIR=_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..')); MANGA=_os.path.dirname(BOOKDIR)
M=MANGA; FD=M+'/source/fonts/'; ART=M+'/cover/art/'; OUT=BOOKDIR+'/pages/'
W,H=2138,3075; K=(9,9,9); R=(226,52,38); WH=(255,255,255)
f=lambda n,s:ImageFont.truetype(FD+n,s)
BANG=lambda s:f('Bangers-Regular.ttf',s); CB=lambda s:f('ComicNeue-Bold.ttf',s); CI=lambda s:f('ComicNeue-BoldItalic.ttf',s); DELA=lambda s:f('DelaGothicOne-Regular.ttf',s)
def ging():
    t=Image.open(BOOKDIR+'/build/ging_tile.png'); im=Image.new('RGB',(W,H))
    for y in range(0,H,t.height):
        for x in range(0,W,t.width): im.paste(t,(x,y))
    return im
def blank(c=WH): return Image.new('RGB',(W,H),c)
def title(im,text,cx,cy,size,fill=WH,rot=-2):
    fnt=BANG(size); d=ImageDraw.Draw(Image.new('L',(1,1))); bb=d.textbbox((0,0),text,font=fnt,anchor='mm'); tw,th=bb[2]-bb[0],bb[3]-bb[1]
    pad=int(size*.45); L=Image.new('RGBA',(tw+pad*4,th+pad*4),(0,0,0,0)); dd=ImageDraw.Draw(L); c=(L.width//2,L.height//2)
    dd.text((c[0]+size*.04,c[1]+size*.07),text,font=fnt,anchor='mm',fill=R,stroke_width=int(size*.16),stroke_fill=R)
    dd.text(c,text,font=fnt,anchor='mm',fill=fill,stroke_width=int(size*.07),stroke_fill=K)
    L=L.rotate(rot,resample=Image.BICUBIC,expand=True); im.paste(L,(int(cx-L.width/2),int(cy-L.height/2)),L)
def box(im,r,fill=WH,w=10):
    ImageDraw.Draw(im).rectangle(r,fill=fill,outline=K,width=w)
def para(im,text,x,y,width,fnt,fill=K,lead=1.32,align='left'):
    d=ImageDraw.Draw(im); 
    for p in text.split('\n'):
        words=p.split(' '); line=''
        lines=[]
        for w_ in words:
            t=(line+' '+w_).strip()
            if d.textlength(t,font=fnt)>width and line: lines.append(line); line=w_
            else: line=t
        lines.append(line)
        for ln in lines:
            if align=='center': d.text((x+width/2,y),ln,font=fnt,fill=fill,anchor='ma')
            else: d.text((x,y),ln,font=fnt,fill=fill)
            y+=int(fnt.size*lead)
    return y
def art(im,name,cx,by,h=None,w=None,flip=False):
    a=Image.open(ART+name+'.png').convert('RGBA'); a=a.crop(a.getbbox())
    if flip: a=ImageOps.mirror(a)
    s=(h/a.height) if h else (w/a.width); a=a.resize((int(a.width*s),int(a.height*s)),Image.LANCZOS); im.paste(a,(int(cx-a.width/2),int(by-a.height)),a); return a.size
def num(im,p):
    d=ImageDraw.Draw(im); d.rectangle((999,2879,1139,2925),fill=WH,outline=K,width=4); d.text((1069,2902),str(p),font=CB(34),fill=K,anchor='mm')
def stamp(im,text,cx,cy,size,rot=8,col=R):
    fnt=BANG(size); d=ImageDraw.Draw(Image.new('L',(1,1))); bb=d.textbbox((0,0),text,font=fnt,anchor='mm'); tw,th=bb[2]-bb[0],bb[3]-bb[1]
    L=Image.new('RGBA',(tw+size,th+size),(0,0,0,0)); dd=ImageDraw.Draw(L); m=size//4
    dd.rounded_rectangle((m,m,L.width-m,L.height-m),radius=size//6,outline=col,width=max(6,size//12),fill=(255,255,255,235)); dd.text((L.width/2,L.height/2+size*.04),text,font=fnt,fill=col,anchor='mm')
    L=L.rotate(rot,resample=Image.BICUBIC,expand=True); im.paste(L,(int(cx-L.width/2),int(cy-L.height/2)),L)
def dots(size,step=14,r=5,col=K,bg=None):
    L=Image.new('RGBA',size,bg or (0,0,0,0)); d=ImageDraw.Draw(L)
    for j,y in enumerate(range(0,size[1]+step,step)):
        for x in range(-(j%2)*step//2,size[0]+step,step): d.ellipse((x-r,y-r,x+r,y+r),fill=col)
    return L
