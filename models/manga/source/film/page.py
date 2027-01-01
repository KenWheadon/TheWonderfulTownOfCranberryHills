"""page.py [NAME..] : puts the inked panels on their pages and adds bubbles, narration, sound effects, impact lines, rain. -> pages/NAME.png"""
import os,sys,math,json,random,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from panels import PAGES,P,PW,PH,layout
import panels,trim
D2=getattr(panels,'DRAFT2',False); PRINT=getattr(panels,'PRINT',False)      # laid out for the printed book, see trim.py
from letters import L,FX
SC=float(os.environ.get('SC','1')); BOOK=os.path.basename(os.path.dirname(os.path.abspath(__file__)))[4:]; W_=os.path.expanduser('~/w/'); D=W_+(f'art{BOOK}/' if SC==1 else f'rough{BOOK}/'); O=W_+(f'pages{BOOK}/' if SC==1 else f'roughpages{BOOK}/'); os.makedirs(O,exist_ok=True); FD=W_+'fonts/'; S=2 if SC==1 else 1
INK=(9,9,9); PAPER=(255,255,255); RED=(226,52,38); BG=dict(white=PAPER,black=INK)
_f={}
def font(n,s):
    k=(n,int(s)); 
    if k not in _f: _f[k]=ImageFont.truetype(FD+dict(talk='ComicNeue-Bold.ttf',ital='ComicNeue-BoldItalic.ttf',sfx='Bangers-Regular.ttf',jp='DelaGothicOne-Regular.ttf',brush='YujiBoku-Regular.ttf')[n],int(s))
    return _f[k]
def poly(d,q,fill,line=None,w=0):
    if w: d.line(q+q[:2],fill=line,width=int(w),joint='curve')
    d.polygon(q,fill=fill)
class Pg:
    """drawing in page pixels, on a sheet that is S times larger"""
    def __init__(s,im): s.k=S; s.rec=None; s.im=im; s.d=ImageDraw.Draw(im)
    def text(s,xy,t,fn,size,fill,gap=1.02,stroke=0,sfill=None,mirror=False):
        f=font(fn,size*S); ls=t.split('\n'); lh=size*S*gap; w=max(f.getlength(l) for l in ls)
        if getattr(s,'loose',False): xy=s.keep('text',t,xy,(-w/2/S,-lh*len(ls)/2/S,w/2/S,lh*len(ls)/2/S),size)
        if mirror:
            n=Image.new('L',(int(w)+20,int(lh*len(ls))+20),0); dd=ImageDraw.Draw(n); [dd.text((n.width/2,lh*(i+.5)+10),l,font=f,fill=255,anchor='mm') for i,l in enumerate(ls)]; n=n.transpose(Image.FLIP_LEFT_RIGHT); s.im.paste(Image.new('RGB',n.size,fill),(int(xy[0]*S-n.width/2),int(xy[1]*S-n.height/2)),n); return
        for i,l in enumerate(ls): s.d.text((xy[0]*S,xy[1]*S+(i-(len(ls)-1)/2)*lh),l,font=f,fill=fill,anchor='mm',stroke_width=int(stroke*S),stroke_fill=sfill)
    def keep(s,kind,t,at,box,size=0):
        """print pages: moves lettering in from the cut and the spine, and notes where it went for preflight.py. box = left, top, right, bottom around at"""
        if getattr(s,'quad',None): at=inside(s.quad,at,box,t)
        if s.rec is None: return at
        x,y=at; o=[]
        for c,a,b,n in((x,box[0],box[2],PW),(y,box[1],box[3],PH)): lo,hi=trim.SAFE-a,n-trim.SAFE-b; o.append(c if lo>hi else min(max(c,lo),hi))
        s.rec.append(dict(kind=kind,text=t,box=[round(v) for v in(o[0]+box[0],o[1]+box[1],o[0]+box[2],o[1]+box[3])],size=round(size,1),moved=[round(o[0]-x),round(o[1]-y)])); return tuple(o)
    def size(s,t,fn,size,gap=1.02): f=font(fn,size*S); ls=t.split('\n'); return max(f.getlength(l) for l in ls)/S,size*gap*len(ls)
    def bubble(s,at,t,tip=None,size=44,kind='say',tail=.62,seed=1,also=None,**k):
        size*=1.14; fn='talk'; w,h=s.size(t,fn,size); n=t.count('\n')+1; a=w/2*1.18+size*.62; b=h/2*1.22+size*.62; inv=kind=='mirror'; F,E=(INK,PAPER) if inv else (PAPER,INK); r=random.Random(seed); g=(1.10*1.42 if kind=='shout' else 1.10*1.2 if kind=='phone' else 1.)*1.0; ga=a*g+size*.07; gb=b*g*(1.16/1.10 if kind in('shout','phone') else 1)+size*.07; cx,cy=s.keep('bubble',t,at,(-ga,-gb,ga,gb),size); q=[]      # the whole balloon, outline included, stays inside the safe area (Ken, Dec 29), not only its words
        if kind in('shout','phone'):
            m=15 if kind=='shout' else 19; a*=1.10; b*=1.16
            for i in range(m*2): an=math.pi*i/m+r.uniform(-.05,.05); e=(1.0 if i%2 else r.uniform(1.20,1.42) if kind=='shout' else r.uniform(1.10,1.2)); q.append((cx+a*e*math.cos(an),cy+b*e*math.sin(an)))
        elif kind=='thought':      # a cloud, and small clouds towards whoever thinks it
            for i in range(220): an=2*math.pi*i/220; c,q_=math.cos(an),math.sin(an); e=2/2.5; u=1.0+.13*abs(math.sin(an*6)); q.append((cx+a*u*abs(c)**e*math.copysign(1,c),cy+b*u*abs(q_)**e*math.copysign(1,q_)))
        else:
            for i in range(90): an=2*math.pi*i/90; c,q_=math.cos(an),math.sin(an); e=2/2.5; q.append((cx+a*abs(c)**e*math.copysign(1,c),cy+b*abs(q_)**e*math.copysign(1,q_)))
        if s.rec and BOOK in('9','10','11','12','13','14','15','16','17','18','19','20','21','22','23','24','25','26','27','28','29','30','fl'):      # the whole balloon stays in the safe area, not only its words
            X,Y=[p[0] for p in q],[p[1] for p in q]; e=size*.07; ox=max(0,trim.SAFE+e-min(X))-max(0,max(X)-(PW-trim.SAFE-e)); oy=max(0,trim.SAFE+e-min(Y))-max(0,max(Y)-(PH-trim.SAFE-e)); cx+=ox; cy+=oy; q=[(x+ox,y+oy) for x,y in q]; w0=s.rec[-1]; w0['box']=[round(w0['box'][i]+(oy if i%2 else ox)) for i in range(4)]; w0['balloon']=[round(min(X)+ox),round(min(Y)+oy),round(max(X)+ox),round(max(Y)+oy)]
        T=None
        if tip and kind=='thought':
            dx,dy=tip[0]-cx,tip[1]-cy; an=math.atan2(dy,dx); D_=math.hypot(dx,dy); ed=1.13/math.hypot(math.cos(an)/a,math.sin(an)/b); lw=size*.13
            for i in range(3): r_=size*(.42-.12*i); e=ed+size*.45+(max(size*1.6,(D_-ed)*tail)-size*.2)*i/2; x,y=cx+math.cos(an)*e,cy+math.sin(an)*e; s.d.ellipse([(x-r_-lw/2)*S,(y-r_*.8-lw/2)*S,(x+r_+lw/2)*S,(y+r_*.8+lw/2)*S],fill=E); s.d.ellipse([(x-r_+lw/2)*S,(y-r_*.8+lw/2)*S,(x+r_-lw/2)*S,(y+r_*.8-lw/2)*S],fill=F)
            tip=None
        TT=[]
        for tip in [q_ for q_ in(tip,also) if q_]:      # also: a second tail, for two people who say it together
            dx,dy=tip[0]-cx,tip[1]-cy; an=math.atan2(dy,dx); ed=1/math.hypot(math.cos(an)/a,math.sin(an)/b); D_=math.hypot(dx,dy); e=ed+max(size*.7,(D_-ed)*tail); wd=min(size*.52,a*.4)
            nx,ny=-math.sin(an),math.cos(an); tx,ty=cx+math.cos(an)*e,cy+math.sin(an)*e; c0=(cx+math.cos(an)*ed*.72,cy+math.sin(an)*ed*.72); bend=size*.35
            if kind=='phone':
                mx,my=cx+math.cos(an)*(ed+(e-ed)*.45),cy+math.sin(an)*(ed+(e-ed)*.45); T=[(c0[0]+nx*wd,c0[1]+ny*wd),(mx+nx*wd*1.1,my+ny*wd*1.1),(mx+nx*wd*.1,my+ny*wd*.1),(tx,ty),(mx-nx*wd*.9,my-ny*wd*.9),(mx-nx*wd*.1,my-ny*wd*.1),(c0[0]-nx*wd,c0[1]-ny*wd)]
            else:
                f=lambda sd:[((1-u)**2*(c0[0]+sd*nx*wd)+2*u*(1-u)*((c0[0]+tx)/2+nx*bend+sd*nx*wd*.55)+u*u*tx,(1-u)**2*(c0[1]+sd*ny*wd)+2*u*(1-u)*((c0[1]+ty)/2+ny*bend+sd*ny*wd*.55)+u*u*ty) for u in [i/12 for i in range(13)]]; T=f(1)+f(-1)[::-1]
            TT.append(T)
        up=lambda Q:[(x*S,y*S) for x,y in Q]; lw=size*.13*S
        for T in TT: poly(s.d,up(T),F,E,lw)
        poly(s.d,up(q),F,E,lw)
        for T in TT: s.d.polygon(up(T),fill=F)
        s.text((cx,cy),t,fn,size,E,mirror=kind=='mirror')
    def caption(s,at,t,size=42,dark=False):
        """at = its top left corner"""
        size*=1.10; w,h=s.size(t,'ital',size); x,y=s.keep('caption',t,at,(0,0,w+size*1.1,h+size*.84),size); px,py=size*.55,size*.42; r=[v*S for v in(x,y,x+w+2*px,y+h+2*py)]; F,E=(INK,PAPER) if dark else (PAPER,INK); s.d.rectangle(r,fill=F,outline=E,width=int(5*S)); s.text((x+px+w/2,y+py+h/2),t,'ital',size,E)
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
        if s.rec is not None:
            M=hm if BOOK in('9','10','11','12') and halo is not None else em; M=M if squash==1 else M.resize((M.width,int(M.height*squash))); M=M.rotate(rot,expand=True); bx=M.getbbox(); wide=(bx[2]-bx[0])/S/(PW-2*trim.SAFE)
            if wide>1 and BOOK in('9','10','11','12'): return s.sfx(at,t,size*.995/wide,rot,fill,edge,halo,fn,jit,seed,vert,grow,squash,w1,w2)      # too wide for the safe area: a little smaller
            at=s.keep('sfx',t,at,((bx[0]-M.width/2)/S,(bx[1]-M.height/2)/S,(bx[2]-M.width/2)/S,(bx[3]-M.height/2)/S),size)
        for M,c in((hm,halo),(em,edge),(fm,fill)):
            if c is None: continue
            if squash!=1: M=M.resize((M.width,int(M.height*squash)),Image.LANCZOS)
            M=M.rotate(rot,Image.BICUBIC,expand=True); s.im.paste(Image.new('RGB',M.size,c),(int(at[0]*S-M.width/2),int(at[1]*S-M.height/2)),M)
    def song(s,at,t,size,rot=0,tip=None,tail=.55,fill=RED,seed=2,notes=2):
        """words that are sung: they ride on a waving ribbon with notes at its ends (notes: 2 both, 1 left, -1 right, 0 none). A text of spaces is a ribbon with nothing on it"""
        z=size*S; f=font('sfx',z); sung=bool(t.strip()); w=f.getlength(t)*1.06 if sung else z*.24*len(t); A=z*.13; h=z*.66; q=max(w*1.02,z*2.6); pad=int(z*2.2); W,H=int(w+2*pad),int(z*4.4); cy=H/2; Y=lambda x:cy+A*math.sin(6.2832*(x-pad)/q+seed*1.3); Sl=lambda x:math.atan(A*6.2832/q*math.cos(6.2832*(x-pad)/q+seed*1.3))
        x0,x1=pad-z*.55,W-pad+z*.55; X=[x0+(x1-x0)*i/60 for i in range(61)]; band=[(x,Y(x)-h) for x in X]+[(x1-z*.32,Y(x1))]+[(x,Y(x)+h) for x in X[::-1]]+[(x0+z*.32,Y(x0))]
        im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); lw=int(z*.10)
        for wd,c in((lw*3.4,PAPER),(lw*1.5,INK)): d.line(band+band[:2],fill=c+(255,),width=int(wd),joint='curve')
        d.polygon(band,fill=(fill if sung else PAPER)+(255,)); x=pad
        for c in t if sung else '':
            a=f.getlength(c)*1.06; m=int(z*2); g=Image.new('L',(m,m),0); e=Image.new('L',(m,m),0); ImageDraw.Draw(g).text((m/2,m/2),c,font=f,fill=255,anchor='ms' if 0 else 'mm'); ImageDraw.Draw(e).text((m/2,m/2),c,font=f,fill=255,anchor='mm',stroke_width=int(z*.07)); r_=-math.degrees(Sl(x+a/2)); o=(int(x+a/2-m/2),int(Y(x+a/2)-m/2))
            im.paste(INK+(255,),o,e.rotate(r_,Image.BICUBIC)); im.paste(PAPER+(255,),o,g.rotate(r_,Image.BICUBIC)); x+=a
        def note(x,y,k,two):
            P=[(x,y)]+([(x+k*1.25,y-k*.22)] if two else [])
            for gr,c in((k*.20,PAPER),(k*.075,INK),(0,fill)):
                for px,py in P: d.ellipse([px-k*.36-gr,py-k*.27-gr,px+k*.36+gr,py+k*.27+gr],fill=c+(255,)); d.rectangle([px+k*.24-gr,py-k*1.45-gr,px+k*.36+gr,py+gr],fill=c+(255,))
                if two: X0,Y0=x+k*.24,y-k*1.45; X1,Y1=x+k*1.61,y-k*1.67; d.polygon([(X0-gr,Y0-gr),(X1+gr,Y1-gr),(X1+gr,Y1+k*.34+gr),(X0-gr,Y0+k*.34+gr)],fill=c+(255,))
                else: d.polygon([(x+k*.30-gr,y-k*1.45-gr*1.5),(x+k*.95+gr,y-k*.75),(x+k*.80+gr,y-k*.35+gr),(x+k*.30-gr,y-k*.95+gr)],fill=c+(255,))
        if notes>0: note(x0-z*.05,Y(x0)-h*.75,z*.52,True)
        if notes in(2,-1): note(x1-z*.05,Y(x1)-h*.80,z*.55,False)
        im=im.rotate(rot,Image.BICUBIC,expand=True); bx=im.getbbox(); at=s.keep('song',t,at,((bx[0]-im.width/2)/S,(bx[1]-im.height/2)/S,(bx[2]-im.width/2)/S,(bx[3]-im.height/2)/S),size)
        if tip:      # to the mouth it comes from
            dx,dy=tip[0]-at[0],tip[1]-at[1]; D_=math.hypot(dx,dy) or 1; ux,uy=dx/D_,dy/D_; e=size*.5+(D_-size*.5)*tail; k=size*.34; T=[(at[0]-uy*k,at[1]+ux*k),(at[0]+ux*e,at[1]+uy*e),(at[0]+uy*k,at[1]-ux*k)]; up=[(x*S,y*S) for x,y in T]; s.d.line(up+up[:2],fill=PAPER,width=int(lw*3.4),joint='curve'); s.d.line(up+up[:2],fill=INK,width=int(lw*1.5),joint='curve'); s.d.polygon(up,fill=fill)
        s.im.paste(im.convert('RGB'),(int(at[0]*S-im.width/2),int(at[1]*S-im.height/2)),im.getchannel('A'))
    def burst(s,at,r0,r1,n=13,seed=1,fill=PAPER,edge=INK,w=7,sq=1.,core=None):
        r=random.Random(seed); q=[]
        for i in range(2*n): a=math.pi*i/n+r.uniform(-.06,.06); e=r1*r.uniform(.72,1.15) if i%2 else r0; q.append(((at[0]+e*math.cos(a))*S,(at[1]+e*sq*math.sin(a))*S))
        poly(s.d,q,fill,edge,w*2*S)
        if core: s.burst(at,r0*.5,r1*.5,n,seed+1,core,None,0,sq)
    def focus(s,at,r0,r1,n=130,seed=1,fill=INK,wd=9,sq=1.,span=None):
        """impact lines that run in towards a point"""
        r=random.Random(seed)
        for i in range(n):
            a=2*math.pi*(i+r.random()*.8)/n; e=r0*r.uniform(1.,1.55); w=wd*r.uniform(.3,1.3); c,q=math.cos(a),math.sin(a); s.d.polygon([((at[0]+e*c)*S,(at[1]+e*q*sq)*S),((at[0]+r1*c-q*w)*S,(at[1]+r1*q+c*w)*S),((at[0]+r1*c+q*w)*S,(at[1]+r1*q-c*w)*S)],fill=fill)
    def cloud(s,at,R,n=8,seed=1,fill=PAPER,edge=INK,w=6):
        """an inked puff of smoke"""
        r=random.Random(seed); B=[(at[0],at[1],R*.62)]+[(at[0]+R*.62*math.cos(6.283*i/n+r.uniform(-.2,.2)),at[1]+R*.52*math.sin(6.283*i/n+r.uniform(-.2,.2)),R*r.uniform(.30,.44)) for i in range(n)]
        for x,y,q in B: s.d.ellipse([(x-q-w)*S,(y-q-w)*S,(x+q+w)*S,(y+q+w)*S],fill=edge)
        for x,y,q in B: s.d.ellipse([(x-q)*S,(y-q)*S,(x+q)*S,(y+q)*S],fill=fill)
        for x,y,q in B[1:]: a=math.atan2(y-at[1],x-at[0]); s.d.arc([(x-q*.62)*S,(y-q*.62)*S,(x+q*.62)*S,(y+q*.62)*S],math.degrees(a)-60,math.degrees(a)+30,fill=edge,width=int(w*.6*S))
    def trail(s,at,tip,rim,n=7,seed=1,fill=INK,w=1.,ghosts=3,edge=PAPER):
        """something falls from `at` to `tip`, rim is a point on its edge: speed lines behind it, and pale rings where it was a moment ago"""
        r=random.Random(seed); R=math.hypot(rim[0]-tip[0],rim[1]-tip[1]); dx,dy=tip[0]-at[0],tip[1]-at[1]; D=math.hypot(dx,dy) or 1; c,q=dx/D,dy/D
        for i in range(n):
            u=(2*(i+.5)/n-1)*.98; o=u*R; e=math.sqrt(max(0,1-u*u))*R; l=D*r.uniform(.55,1.) ; b=max(2.,R*.055*w)*r.uniform(.7,1.3); x,y=tip[0]-q*o-c*e*.9,tip[1]+c*o-q*e*.9; X,Y=x-c*l,y-q*l
            s.d.polygon([(X*S,Y*S),((x-q*b)*S,(y+c*b)*S),((x+q*b)*S,(y-c*b)*S)],fill=fill)
        for i in range(ghosts):
            f=(i+1)/(ghosts+1)*.62; x,y=tip[0]-dx*(f+.10),tip[1]-dy*(f+.10); z=R*(1-.10*i); wd=max(2,R*.05*w*(1-.22*i))
            for a in range(0,360,30): s.d.arc([(x-z)*S,(y-z)*S,(x+z)*S,(y+z)*S],a,a+19-3*i,fill=fill,width=int(wd*S))
    def ticks(s,at,r0,r1,n=16,seed=1,fill=INK,wd=8,sq=1.,span=(0,6.283)):
        """short sharp strokes round a hit"""
        r=random.Random(seed)
        for i in range(n): a=span[0]+(span[1]-span[0])*(i+.5)/n; c,q=math.cos(a),math.sin(a)*sq; e=r1*r.uniform(.75,1.15); w=wd*r.uniform(.6,1.3); s.d.polygon([((at[0]+r0*c-q*w)*S,(at[1]+r0*q+c*w)*S),((at[0]+r0*c+q*w)*S,(at[1]+r0*q-c*w)*S),((at[0]+e*c)*S,(at[1]+e*q)*S)],fill=fill)
    def rain(s,box,n,seed=1,ln=(50,190),fill=PAPER,sl=.20,w=(1.,2.6)):
        r=random.Random(seed)
        for _ in range(n): x=r.uniform(box[0]-60,box[2]+60); y=r.uniform(box[1]-100,box[3]); l=r.uniform(*ln); q=r.uniform(*w); s.d.polygon([(x*S,y*S),((x-l*sl+q)*S,(y+l)*S),((x-l*sl-q)*S,(y+l)*S)],fill=fill)
    def drops(s,at,R,n=26,seed=1,fill=RED,cone=(0,6.283)):
        r=random.Random(seed)
        for _ in range(n):
            a=r.uniform(*cone); d=R*r.uniform(.45,1.); z=R*r.uniform(.015,.055)*(1.4-d/R); x,y=at[0]+d*math.cos(a),at[1]+d*math.sin(a); c,q=math.cos(a),math.sin(a); s.d.polygon([((x-c*z*4)*S,(y-q*z*4)*S),((x-q*z)*S,(y+c*z)*S),((x+q*z)*S,(y-c*z)*S)],fill=fill); s.d.ellipse([(x-z)*S,(y-z)*S,(x+z)*S,(y+z)*S],fill=fill)
def inside(q,at,box,t='',m=16):
    """chapter 15: no words cross from one panel into the next (Ken, round 3). q = the panel's four corners, clockwise from the top left"""
    (ax,ay),(bx,by),(cx,cy),(dx,dy)=q; x,y=at; X=lambda a,b,u:a[0]+(b[0]-a[0])*(u-a[1])/((b[1]-a[1]) or 1); Y=lambda a,b,u:a[1]+(b[1]-a[1])*(u-a[0])/((b[0]-a[0]) or 1); x0,y0=at
    for _ in range(4):
        l=max(X(q[0],q[3],y+v) for v in(box[1],box[3]))+m; r=min(X(q[1],q[2],y+v) for v in(box[1],box[3]))-m
        if box[2]-box[0]<r-l: x=min(max(x,l-box[0]),r-box[2])
        else: x=(l+r-box[0]-box[2])/2; print('too wide for its panel:',t)
        u=max(Y(q[0],q[1],x+v) for v in(box[0],box[2]))+m; d=min(Y(q[3],q[2],x+v) for v in(box[0],box[2]))-m
        if box[3]-box[1]<d-u: y=min(max(y,u-box[1]),d-box[3])
        else: y=(u+d-box[1]-box[3])/2; print('too tall for its panel:',t)
    if abs(x-x0)+abs(y-y0)>40: print('moved',round(x-x0),round(y-y0),repr(t))
    return x,y
BEHIND=('focus','trail','ticks','flash')
Pg.flash=Pg.burst
def art(id):
    im=Image.open(D+id+'.png').convert('RGB'); m=P[id].get('mirror')
    if m:
        import cv2; z=np.load(D+id+'.npz'); J=json.load(open(D+id+'.json')); g=[int(i) for i,n in J['mat'].items() if 'ornate_mirror' in n]; k=np.isin(z['mi'],g)&(z['n'][...,0]<-.97)&(z['alb'].max(2)<.05); k=cv2.morphologyEx(k.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9))); n,lb,st,_=cv2.connectedComponentsWithStats(k); k=lb==1+int(st[1:,4].argmax()); print(id,'glass',k.mean()); M=Image.fromarray((k*255).astype(np.uint8)).resize(im.size,Image.LANCZOS); im=Image.composite(Image.open(D+m+'.png').convert('RGB'),im,M)
    return im
def grow(A,o): k=max(1,int(o*S/4))*2+1; q=A.resize((A.width//2,A.height//2)); return q.filter(ImageFilter.MaxFilter(min(k,31))).resize(A.size,Image.LANCZOS)
def make(g):
    late=[]
    rec=[] if PRINT else None; sh=Image.new('RGB',(PW*S,PH*S),BG[g['bg']]); 
    for id,q in layout(g):
        if P[id].get('s',1) is None: x0,y0=P[id]['box']; ImageDraw.Draw(sh).rectangle([v*S for v in(x0,y0,x0+P[id]['res'][0],y0+P[id]['res'][1])],fill=INK); continue
        if not os.path.exists(D+id+'.png'): print('missing',id); continue
        x0,y0=P[id]['box']; w,h=P[id]['res']; a=art(id).resize((w*S,h*S),Image.LANCZOS if SC==1 else Image.BICUBIC); C=Pg(a); PT={k:(v[0]/SC,v[1]/SC) for k,v in json.load(open(D+id+'.json'))['pt'].items()}
        A_=None
        if P[id].get('zoom'):        # a closer crop of the same picture: scale, left, top
            z,zx,zy=P[id]['zoom']; bx=[int(v) for v in(zx*a.width,zy*a.height,(zx+1/z)*a.width,(zy+1/z)*a.height)]; A_=Image.open(D+id+'_a.png').resize(a.size,Image.LANCZOS).crop(bx).resize(a.size,Image.LANCZOS); a=a.crop(bx).resize(a.size,Image.LANCZOS); C=Pg(a); PT={k:((v[0]-zx*w)*z,(v[1]-zy*h)*z) for k,v in PT.items()}
        if P[id].get('look'):        # the figure is cut out and put on a drawn ground
            A=A_ or Image.open(D+id+'_a.png').resize(a.size,Image.LANCZOS); B=Image.new('RGB',a.size,P[id].get('bgc',RED) if P[id]['look']=='cover' else PAPER); C=Pg(B); c=PT.get('gun'); cv=P[id]['look']=='cover'
            if cv: C.focus((w*.5,h*.47),w*.50,h*1.2,120,7,INK,30); r=w*.41; C.d.ellipse([(w*.5-r-10)*S,(h*.47-r-10)*S,(w*.5+r+10)*S,(h*.47+r+10)*S],fill=INK); C.d.ellipse([(w*.5-r)*S,(h*.47-r)*S,(w*.5+r)*S,(h*.47+r)*S],fill=PAPER)
            else: C.focus(c,w*.30,h*1.3,190,7,INK,34); C.focus(c,w*.5,h*1.3,60,9,RED,30)
            B.paste(a,(0,0),A); a=B; C=Pg(a)
        if P[id].get('ground'):      # the figure on flat black, red or white: nothing else to look at
            G={'black':INK,'red':RED,'white':PAPER,'blue':(24,98,222)}[P[id]['ground']]; A=Image.open(D+id+'_a.png').resize(a.size,Image.LANCZOS); B=Image.new('RGB',a.size,G); C=Pg(B); run(C,[i for i in L.get(id,[]) if i[0] in BEHIND],w,h,PT,'in'); o=P[id].get('halo',9); 
            if o: B.paste(P[id].get('halofill',INK if P[id]['ground']!='black' else PAPER),(0,0),grow(A,o))
            B.paste(a,(0,0),A); a=B; C=Pg(a); run(C,[i for i in L.get(id,[]) if i[0] not in BEHIND],w,h,PT,'in')
        elif P[id].get('bang') and not P[id].get('look') and os.path.exists(D+id+'_a.png'):   # impact lines go behind the people
            keep=a.copy(); fl=[i for i in L.get(id,[]) if i[0] in BEHIND]; run(C,fl,w,h,PT,'in'); a.paste(keep,(0,0),Image.open(D+id+'_a.png').resize(a.size,Image.LANCZOS))
            run(C,[i for i in L.get(id,[]) if i[0] not in BEHIND],w,h,PT,'in')
        else: run(C,L.get(id,[]),w,h,PT,'in')
        if P[id].get('pop'): late.append((id,a,x0,y0))
        m=Image.new('L',a.size,0); qq=[((x-x0)*S,(y-y0)*S) for x,y in q]; ImageDraw.Draw(m).polygon(qq,fill=255); sh.paste(a,(x0*S,y0*S),m)
        if not g['bleed'] or len(g['rows'])>1: d=ImageDraw.Draw(sh); E=lambda v,n:v if not(PRINT and g['bleed']) else -30 if v<=0 else n+30 if v>=n else v; Q=[(E(x,PW)*S,E(y,PH)*S) for x,y in q]; d.line(Q+Q[:2],fill=INK if g['bg']=='white' else PAPER,width=int(7*S),joint='curve')
    for id,a,x0,y0 in late:          # figures that step out of their panel
        A=Image.open(D+id+'_a.png').resize(a.size,Image.LANCZOS); e=ImageDraw.Draw(A); sh.paste(INK if g['bg']=='white' else PAPER,(x0*S,y0*S),grow(A,8)); sh.paste(a,(x0*S,y0*S),A)
    for id,q in layout(g):           # bubbles may cross the borders
        if os.path.exists(D+id+'.json'): x0,y0=P[id]['box']; w,h=P[id]['res']; PT={k:(v[0]/SC,v[1]/SC) for k,v in json.load(open(D+id+'.json'))['pt'].items()}; C=Pg(sh); C.rec=rec; C.quad=q if (BOOK=='15' or g.get('inside')) and not g['bleed'] else None; run(C,L.get(id,[]),w,h,PT,'over',x0,y0)
    C=Pg(sh); C.rec=rec
    if PRINT and not g['bleed']: n=str(trim.number(BOOK,g['name'])); w,h=C.size(n,'talk',34); C.keep('number',n,trim.NUM,(-w/2,-h/2,w/2,h/2),34); C.text(trim.NUM,n,'talk',34,PAPER if g['bg']=='black' else INK)
    elif not g['bleed']: C.text((PW/2,PH-40),str(int(g['name'])),'talk',34,PAPER if g['bg']=='black' else INK)
    C.loose=True; [f(C) for f in FX.get(g['name'],[])]
    if S>1: sh=sh.resize((PW,PH),Image.LANCZOS)
    if rec is not None: json.dump(dict(page=g['name'],bleed=g['bleed'],letters=rec),open(O+g['name']+'.json','w'),ensure_ascii=False)
    sh.save(O+g['name']+'.png',compress_level=1,dpi=(300,300)); print(g['name'])
def run(C,items,w,h,PT,when,x0=0,y0=0):
    X=lambda p:((PT[p][0]+x0,PT[p][1]+y0) if isinstance(p,str) else (PT[p[0]][0]+x0+p[1]*w,PT[p[0]][1]+y0+p[2]*h) if isinstance(p[0],str) else (p[0]*w+x0,p[1]*h+y0)) if p is not None else None
    for it in items:
        k,at,*a=it; kw=a.pop() if a and isinstance(a[-1],dict) else {}; kw=dict(kw); over=kw.pop('over',k in('bubble','caption','sfx','song'))
        if over!=(when=='over'): continue
        for z in('tip','rim','also'):
            if z in kw:
                nm=isinstance(kw[z],str); kw[z]=X(kw[z])
                if z in('tip','also') and k=='bubble' and nm and D2: kw[z]=(min(max(kw[z][0],x0+.12*w),x0+.88*w),min(max(kw[z][1],y0+.15*h),y0+.85*h))      # a mouth outside the picture: point as far as its edge
        if k=='rain': C.rain((0,0,w,h),at,**kw)
        elif k=='fn': at(C,w,h,PT)
        else: getattr(C,k)(X(at),*a,**kw)
if __name__=='__main__':
    n=sys.argv[1:]
    for g in PAGES:
        if not n or g['name'] in n: make(g)
