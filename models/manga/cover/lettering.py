"""lettering.py : the words and hand-cut letters of source/film/page.py, without the page parts, for cover.py"""
import os,random
from PIL import Image,ImageDraw,ImageFont
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","source","fonts",""); S=2
INK=(9,9,9); PAPER=(255,255,255); RED=(226,52,38)
_f={}
def font(n,s):
    k=(n,int(s)); 
    if k not in _f: _f[k]=ImageFont.truetype(FD+dict(talk='ComicNeue-Bold.ttf',ital='ComicNeue-BoldItalic.ttf',sfx='Bangers-Regular.ttf',jp='DelaGothicOne-Regular.ttf',brush='YujiBoku-Regular.ttf')[n],int(s))
    return _f[k]
class Pg:
    """drawing in 300ths of an inch, on a sheet that is S times larger"""
    def __init__(s,im): s.im=im; s.d=ImageDraw.Draw(im)
    def text(s,xy,t,fn,size,fill,gap=1.02,stroke=0,sfill=None):
        f=font(fn,size*S); ls=t.split('\n'); lh=size*S*gap; w=max(f.getlength(l) for l in ls)
        for i,l in enumerate(ls): s.d.text((xy[0]*S,xy[1]*S+(i-(len(ls)-1)/2)*lh),l,font=f,fill=fill,anchor='mm',stroke_width=int(stroke*S),stroke_fill=sfill)
    def size(s,t,fn,size,gap=1.02): f=font(fn,size*S); ls=t.split('\n'); return max(f.getlength(l) for l in ls)/S,size*gap*len(ls)
    def sfx(s,at,t,size,rot=0,fill=RED,edge=INK,halo=PAPER,fn='sfx',jit=.10,seed=2,vert=False,grow=0.,squash=1.,w1=.05,w2=.10):
        """big hand-cut letters, each a little crooked"""
        r=random.Random(seed); n=len(t); f0=font(fn,size*S); x=0; G=[]
        for i,c in enumerate(t):
            z=size*(1+r.uniform(-jit,jit)+grow*(i/(max(1,n-1))-.5)); G.append((c,z,r.uniform(-9,9)*jit*10))
        W=[]; cx=0
        for c,z,a in G: f=font(fn,z*S); ad=(z*S*1.0 if vert else f.getlength(c)*1.03+z*S*.02); W.append((c,z,a,cx+ad/2)); cx+=ad
        pad=int(size*S*1.0); sh=(int(size*S*2.2),int(cx+2*pad)) if vert else (int(cx+2*pad),int(size*S*2.2)); hm,em,fm=[Image.new('L',sh,0) for _ in range(3)]
        for c,z,a,px in W:
            f=font(fn,z*S); m=int(z*S*2.0); 
            for M,st in((hm,w1+w2),(em,w1),(fm,0)):
                g=Image.new('L',(m,m),0); ImageDraw.Draw(g).text((m/2,m/2),c,font=f,fill=255,anchor='mm',stroke_width=int(z*S*st)); g=g.rotate(a+(90 if vert and c in'ー' else 0),Image.BICUBIC); o=(int(sh[0]/2-m/2+r.uniform(0,0)),int(pad+px-m/2)) if vert else (int(pad+px-m/2),int(sh[1]/2-m/2)); M.paste(255,(o[0],o[1]),g)
        for M,c in((hm,halo),(em,edge),(fm,fill)):
            if c is None: continue
            if squash!=1: M=M.resize((M.width,int(M.height*squash)),Image.LANCZOS)
            M=M.rotate(rot,Image.BICUBIC,expand=True); s.im.paste(Image.new('RGB',M.size,c),(int(at[0]*S-M.width/2),int(at[1]*S-M.height/2)),M)
