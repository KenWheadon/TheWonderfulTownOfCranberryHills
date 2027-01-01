"""revolver_sheet.py OUT.png : draws the reference sheet of Shrimp Detective's revolver with the chapter's own comic.py, ink.py and lettering, at rough size. Run it from a chapter's folder: SC=.4 python film13/revolver_sheet.py OUT.png"""
import sys,os; OUT=os.path.abspath(sys.argv[1]); sys.argv=sys.argv[:1]; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import panels
from mathutils import Vector as V,Matrix
def pose(views):
    """views: several guns in one picture, each (open, rounds, out, place, turn round z, size)"""
    def f(S):
        import revolver as RV; S.fires=[]
        for o,r,out,at,yaw,k in views: g=RV.revolver(o,r,out); g.matrix_world=Matrix.Translation(at)@Matrix.Rotation(yaw,4,'Z')@Matrix.Scale(k,4)
    return f
def one(**k): return pose([(k.get('open',0),k.get('rounds',7),k.get('out',{}),(0,0,0),0,10)])
c=V((0,-1.2,.35)); b=V((-.25,-.75,.33))
def view(n,d,dist,look,lens,w=900,h=700,**k): look=V(look); panels.PANELS[n]=dict(s='X',t=0.,set=dict(scene=one(**k),cam=dict(at=tuple(look+V(d).normalized()*dist),look=tuple(look),lens=lens,tilt=0,loc=1)),res=(w,h),box=(0,0),fig=99,sky=0.)
view('rvA',(-1,.06,.10),7.2,(0,-1.2,.18),62,1400,760); view('rvB',(-1,.72,.42),7.2,(-.15,-1.15,.16),62,1400,760,open=.5); view('rvC',(-1,.72,.42),7.2,(-.2,-1.15,.12),62,1400,760,open=1)
view('rvD',(-.28,1,.42),3.6,(-.26,-.5,.36),62,open=1); view('rvE',(-.28,1,.42),3.6,(-.26,-.5,.36),62,open=1,rounds=1); view('rvF',(-.28,1,.42),3.6,(-.26,-.5,.36),62,open=1,rounds=0); view('rvG',(-.55,1,.50),3.8,(-.27,-.45,.36),62,open=1,rounds=6,out={6:.030}); view('rvH',(-.9,-1,.18),5.2,(-.1,-1.35,.25),62,1400,760,open=1,rounds=0)
import comic,ink,page; from PIL import Image,ImageDraw
import contextlib,io
T=dict(rvA='SHUT',rvB='HALF OPEN. IT TURNS ON THE ARM UNDER THE BARREL',rvC='OPEN. THE ARM AND ITS AXLE STAY IN THE GUN',rvH='OPEN, FROM THE FRONT. YOU CAN SEE THE ARM',rvD='SEVEN BULLETS',rvE='ONE BULLET LEFT',rvF='EMPTY: SEVEN BLACK HOLES',rvG='THE SEVENTH GOING IN')
for n in T: comic.render(n); ink.ink(n)
W,H=2138,3075; im=Image.new('RGB',(W,H),(255,255,255)); g=page.Pg(im); s0=page.S; k=lambda v:int(v)
def put(n,x,y,w):
    a=Image.open(ink.D+n+'.png').convert('RGB'); h=int(w*a.height/a.width); im.paste(a.resize((w,h),Image.LANCZOS),(x,y)); ImageDraw.Draw(im).rectangle([x,y,x+w,y+h],outline=(9,9,9),width=7); d=ImageDraw.Draw(im); f=page.font('talk',33); d.text((x+w/2,y+h+30),T[n],font=f,fill=(9,9,9),anchor='mm'); return y+h+66
d=ImageDraw.Draw(im); d.text((W/2,105),"SHRIMP DETECTIVE'S REVOLVER",font=page.font('sfx',120),fill=(226,52,38),anchor='mm',stroke_width=5,stroke_fill=(9,9,9)); d.text((W/2,205),'SEVEN CHAMBERS, SEVEN BULLETS. THE CYLINDER SWINGS OUT TO HIS RIGHT AND NEVER LEAVES THE GUN.',font=page.font('talk',36),fill=(9,9,9),anchor='mm')
y=260; y1=put('rvA',80,y,970); put('rvB',1088,y,970); y=y1; y1=put('rvC',80,y,970); put('rvH',1088,y,970); y=y1; y1=put('rvD',80,y,970); put('rvE',1088,y,970); y=y1; put('rvF',80,y,970); y1=put('rvG',1088,y,970)
im.crop((0,0,W,min(H,y1+20))).resize((W//2,min(H,y1+20)//2),Image.LANCZOS).save(OUT); print('sheet',OUT)
