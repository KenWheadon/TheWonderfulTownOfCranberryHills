"""stand-ins with the same positions as the kit, only for blocking"""
class SB:
    pass
def _basement():
    O=60;w_=noise_mat('bw',(.30,.30,.27),(.36,.355,.32),2,.85,.1);fl=noise_mat('bf',(.17,.16,.15),(.22,.21,.20),3,.35,.05);X=lambda a,b,c,d,e,f,m:box('b',O+a,O+b,c,d,e,f,m)
    quad('bfl',[(O-4,-4,0),(O+4,-4,0),(O+4,4,0),(O-4,4,0)],fl);quad('bcl',[(O-4,-4,2.8),(O-4,4,2.8),(O+4,4,2.8),(O+4,-4,2.8)],w_)
    quad('l',[(O-4,-4,0),(O-4,4,0),(O-4,4,2.8),(O-4,-4,2.8)],w_);quad('r',[(O+4,-4,0),(O+4,-4,2.8),(O+4,4,2.8),(O+4,4,0)],w_);quad('b',[(O-4,-4,0),(O-4,-4,2.8),(O+4,-4,2.8),(O+4,-4,0)],w_)
    H=.55;Z0,Z1=1.05,2.0
    for a,b in((-4,-1.2-H),(-1.2+H,1.2-H),(1.2+H,4)):X(a,b,4,4.15,0,2.8,w_)
    st=mat('bst',color=(.45,.45,.45),rough=.35,metal=1);sh=[]
    for c in(-1.2,1.2):
        X(c-H,c+H,4,4.15,0,Z0,w_);X(c-H,c+H,4,4.15,Z1,2.8,w_);X(c-H-.05,c+H+.05,3.72,4.2,Z0-.04,Z0,st);s=box('sh',O+c-H,O+c+H,4.05,4.08,Z0,Z1,st);sh.append(s)
    L=[light('bl','AREA',(O,0,2.75),(0,0,-1),60,(1,.93,.80),shape='RECTANGLE',size=3,size_y=.4),light('bl2','AREA',(O-3,-3,2.4),(.6,1,-.4),30,(1,.8,.6),size=1.5)]
    def hatch(i,k):sh[i].location.z=.93*k;sh[i].hide_render=k>.97
    return L,hatch
STL=noise_mat('stl',(.42,.42,.43),(.52,.52,.53),6,.30,.05);STL.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.95
def lathe_o(nm,pr,m,n=40):return newm(nm,[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in pr for i in range(n)],gridf(len(pr),n,True),m)
def tubeo(nm,P_,r,m,n=10):
    P_=[Vector(p) for p in P_];V=[]
    for i,p in enumerate(P_):
        d=(P_[min(i+1,len(P_)-1)]-P_[max(i-1,0)]).normalized();x=d.orthogonal().normalized() if i==0 else (x-d*x.dot(d)).normalized();y=d.cross(x);V+=[p+(x*math.cos(2*math.pi*j/n)+y*math.sin(2*math.pi*j/n))*r for j in range(n)]
    return newm(nm,V,gridf(len(P_),n,True),m)
class SBucket:
    """origin at the base, 0.36 high"""
    def __init__(s):
        s.r=bpy.data.objects.new('bkr',None);sc().objects.link(s.r)
        s.b=lathe_o('bk',[(.0001,.004),(.125,.004),(.128,0),(.165,.34),(.172,.345),(.172,.355),(.160,.355),(.158,.34),(.122,.012),(.0001,.012)],STL);s.lid=lathe_o('bkl',[(.0001,.385),(.02,.385),(.03,.372),(.176,.362),(.178,.350)],STL)
        s.h=tubeo('bkh',[(.170*math.cos(a),0,.330+.24*math.sin(a)) for a in np.linspace(0,math.pi,24)],.005,STL)
        s.liq=lathe_o('bkq',[(.0001,.30),(.10,.30),(.150,.295)],mat('blq',color=(.05,.16,.55),rough=.12,coat=1));s.ob=[s.b,s.lid,s.h,s.liq]
        for o in s.ob:o.parent=s.r
        s.at(None)
    def at(s,M,lid=True):
        for o in s.ob:o.hide_render=M is None
        if M is not None:s.r.matrix_world=M;s.lid.hide_render=not lid
from gummy import _mesh as _gm,BEAR
class SMould:
    H=1.95
    def __init__(s):
        me=_gm('mould',[(x*1.0,y,z,a+.035,b+.035,c+.035) for x,y,z,a,b,c in BEAR],.03,4);me.materials.append(STL);s.o=bpy.data.objects.new('mould',me);sc().objects.link(s.o);s.ob=[s.o];s.at(None)
    def at(s,M):
        s.o.hide_render=M is None
        if M is not None:s.o.matrix_world=M@Matrix.Scale(s.H/1.0,4)
class STongs:
    """tips along +Z from the hand, 0.42 long, jaws close in x"""
    def __init__(s):
        s.ob=[tubeo('tg',[(g*.004,0,-.10),(g*.022,0,.02),(g*.020,0,.20),(g*.0015,0,.34)],.0045,STL,8) for g in(1,-1)];s.at(None)
    def at(s,M):
        for o in s.ob:
            o.hide_render=M is None
            if M is not None:o.matrix_world=M
def _formtex():
    W_,H_=1240,1754;im=Image.new('RGB',(W_,H_),(236,234,226));d=ImageDraw.Draw(im);d.rectangle((90,90,W_-90,330),fill=(16,16,18));d.text((130,165),'FORM 9',font=font(92),fill=(240,238,230),anchor='lm');d.text((130,265),'FINAL FORM',font=font(62),fill=(240,238,230),anchor='lm')
    d.rectangle((90,380,W_-90,820),outline=(16,16,18),width=6);d.text((120,430),'BOX 1',font=font(44),fill=(20,20,22),anchor='lm');d.text((120,510),'What are you?',font=font(84),fill=(20,20,22),anchor='lm')
    for i in range(5):y=880+i*160;d.rectangle((90,y,W_-90,y+130),outline=(90,90,92),width=3);d.text((110,y+26),'BOX %d'%(i+2),font=font(26),fill=(90,90,92),anchor='lm')
    im.save(TX+'form9.png');return TX+'form9.png'
class SForm:
    """A4, centre origin, face +Z, top +Y; bend curls it"""
    def __init__(s):
        s.N=14;s.m=mat('form9',_formtex(),rough=.85);n=s.N;s.o=newm('form',[(0,0,0)]*(n*n),gridf(n,n),s.m,[(i/(n-1),j/(n-1)) for f in gridf(n,n) for j,i in [divmod(k,n) for k in f]]);s.ob=[s.o];s.at(None)
    def at(s,M,bend=.012,bite=0,flut=0):
        s.o.hide_render=M is None
        if M is None:return
        n=s.N;u=np.linspace(-1,1,n);x,y=np.meshgrid(u,u);z=bend*(x**2)+flut*(1-y)/2*np.sin(x*2.2+flut*0);X,Y=x*.105,y*.1485
        if bite:                                    # the lower left corner is gone
            d=(x+1)*.105+(y+1)*.1485;c=.062;k=d<c;X=np.where(k,X+(c-d)*.5,X);Y=np.where(k,Y+(c-d)*.5,Y)
        s.o.data.vertices.foreach_set('co',np.stack([X,Y,z],-1).astype(np.float32).ravel());s.o.data.update();s.o.matrix_world=M
