"""A white hen, facing -Y. Everything is one feathered loft plus simple parts; the neck and head shift for the bob."""
from kit import *
from fish import cr,newm,gridf,sm
SP_=np.array([(.165,.300),(.13,.275),(.07,.245),(.0,.232),(-.065,.245),(-.108,.285),(-.128,.335),(-.138,.385),(-.150,.425),(-.172,.442),(-.196,.440)])
RA=np.array([.018,.056,.088,.104,.100,.076,.050,.038,.034,.030,.013]);RW=RA*np.array([1,.95,.92,.90,.90,.92,.95,.95,.88,.85,.8])
def frame(u):
    c=cr(SP_,u);d=(cr(SP_,np.minimum(1,u+.01))-cr(SP_,np.maximum(0,u-.01)));d/=np.linalg.norm(d,axis=1)[:,None]+1e-9;return c,d,np.stack([-d[:,1],d[:,0]],1)*-1
def surf(u,th,k=1.):
    c,d,n=frame(u);r=cr(RA,u).ravel()*k;w=cr(RW,u).ravel()*k
    return np.stack([w*np.cos(th),c[:,0]+n[:,0]*r*np.sin(th),c[:,1]+n[:,1]*r*np.sin(th)],1)
class Chicken:
    def __init__(s):
        rg=np.random.default_rng(3);wm=[mat(f'fe{i}',color=c,rough=.75,sheen=.3) for i,c in enumerate([(.72,.69,.62),(.64,.60,.52),(.78,.76,.71)])];red=mat('comb',color=(.55,.025,.02),rough=.45,sss=.1);yel=mat('beak',color=(.72,.42,.08),rough=.4,coat=.2);blk=mat('ceye',color=(.01,.008,.006),rough=.03,coat=1);am=mat('cey2',color=(.65,.22,.03),rough=.2,coat=1)
        nu,nt=60,28;U,T=np.meshgrid(np.linspace(0,1,nu),np.arange(nt)/nt*2*np.pi,indexing='ij');s.parts=[]
        P=surf(U.ravel(),T.ravel());f=gridf(nu,nt,True)+[tuple(range(nt))[::-1],tuple(range((nu-1)*nt,nu*nt))];s.reg(newm('hen',P,f,wm[0]),P,U.ravel())
        # feather cards
        def cards(p,back,nrm,L,W,lift,u,name):
            n=len(p);back=back/np.linalg.norm(back,axis=1)[:,None];side=np.cross(back,nrm);side/=np.linalg.norm(side,axis=1)[:,None];L=L[:,None];W=W[:,None];lf=lift[:,None]
            q=[p-side*W*.35,p+side*W*.35,p+back*L*.55+side*W*.5+nrm*L*lf*.7,p+back*L*.9+side*W*.28+nrm*L*lf*.95,p+back*L+nrm*L*lf,p+back*L*.9-side*W*.28+nrm*L*lf*.95,p+back*L*.55-side*W*.5+nrm*L*lf*.7]
            co=np.stack(q,1).reshape(-1,3);o=newm(name,co,np.arange(7*n).reshape(-1,7),wm);o.data.polygons.foreach_set('material_index',rg.choice(3,n,p=[.5,.25,.25]));s.reg(o,co,np.repeat(u,7))
        n=3600;u=rg.uniform(.02,.90,n);th=rg.uniform(0,6.283,n);p=surf(u,th);p1=surf(u,th,1.05);nr=p1-p;nr/=np.linalg.norm(nr,axis=1)[:,None];b=surf(np.maximum(0,u-.02),th)-p;sz=np.interp(u,[0,.5,.65,.9],[1.1,1,.7,.42]);cards(p,b,nr,.042*sz*rg.uniform(.8,1.2,n),.024*sz,rg.uniform(.05,.22,n),u,'fc')
        # wings
        for g in(1,-1):
            n=420;a=rg.uniform(0,1,n);h=rg.uniform(-1,1,n);p=np.stack([g*(.094+.012*np.sin(a*3)-.018*h*h-.03*a*a),-.055+.17*a,.262-.05*a*a*0+h*.045*(1-.55*a)+.012*a],1);bk=np.tile([[-.12*g,1,.08]],(n,1))+rg.normal(0,.06,(n,3));nr=np.tile([[g*1.,0,.15]],(n,1));cards(p,bk,nr,np.where(a>.5,.085,.045)*rg.uniform(.8,1.1,n),np.full(n,.024),rg.uniform(0,.12,n),np.full(n,.2),'wing')
        # tail fan
        n=34;a=np.linspace(-1,1,n);p=np.stack([a*.022,np.full(n,.145),np.full(n,.292)],1);bk=np.stack([a*.35,np.full(n,.75),.85-.35*abs(a)],1)+rg.normal(0,.05,(n,3));nr=np.stack([np.sign(a+1e-6),np.zeros(n)-.1,np.zeros(n)+.1],1);nr/=np.linalg.norm(nr,axis=1)[:,None];cards(p,bk,nr,rg.uniform(.10,.15,n),np.full(n,.036),rg.uniform(0,.1,n),np.zeros(n),'tail')
        # comb, wattles, beak, eyes
        t=np.linspace(0,1,41);y=-.128-.062*t;z0=.452+.012*np.sin(t*3.0);ht=(.012+.026*np.abs(np.sin(t*np.pi*4.5+.3))**.8)*np.sin(np.pi*np.clip(t*.9+.08,0,1))**.5;co=[]
        for x in(-.0035,.0035):
            co+=[np.stack([np.full(41,x),y,z0+.012-.02],1),np.stack([np.full(41,x*.5),y+.006*t,z0+ht+.012],1)]
        co=np.vstack(co);f=[(i,i+1,42+i,41+i) for i in range(40)]+[(82+i+1,82+i,123+i,124+i) for i in range(40)]+[(41+i,42+i,124+i,123+i) for i in range(40)];s.reg(newm('comb',co,f,red),co,np.ones(len(co)))
        def ball(c,r,m,k=(1,1,1),nm='b'):
            a,b=np.meshgrid(np.linspace(0,np.pi,13),np.arange(20)/20*2*np.pi,indexing='ij');co=np.stack([np.sin(a)*np.cos(b)*k[0],np.sin(a)*np.sin(b)*k[1],np.cos(a)*k[2]],-1).reshape(-1,3)*r+c;s.reg(newm(nm,co,gridf(13,20,True),m),co,np.ones(len(co)))
        for g in(1,-1):
            ball((g*.0085,-.186,.408),.012,red,(.45,.8,1.45));ball((g*.0245,-.171,.450),.0078,am,(.6,1,1));ball((g*.0275,-.172,.4505),.0048,blk,(.7,1,1));ball((g*.021,-.170,.447),.016,red,(.45,1,1))
        a=np.linspace(0,1,8);co=[]
        for q in a:
            r=.0125*(1-q)**.75+.0004
            for j in range(12):e=j/12*2*np.pi;co.append((r*.75*np.cos(e),-.190-.036*q,.440-.010*q*q+r*np.sin(e)))
        co=np.array(co);s.reg(newm('beak',co,gridf(8,12,True),yel),co,np.ones(len(co)))
        s.legs=[]
        for g in(1,-1):
            th_=cyl_('th',.034,.013,wm[0]);ta=cyl_('ta',.0075,.0065,yel);to=[cyl_('to',.0055,.0025,yel) for _ in range(4)];s.legs.append((g,th_,ta,to))
        s.all=[p[0] for p in s.parts]+[o for l in s.legs for o in [l[1],l[2]]+l[3]]
    def reg(s,o,co,u):s.parts.append((o,np.asarray(co,float),sm(.42,.74,u)))
    def show(s,on=True):
        for o in s.all:o.hide_render=not on
    def pose(s,x,y,z=0,yaw=0,d=0,turn=0,peck=0,walk=1):
        """d = distance walked; turn = head yaw in degrees"""
        L=.15;Mw=Matrix.Translation((x,y,z+.006*math.sin(d/L*2*math.pi)*walk))@Matrix.Rotation(math.radians(yaw),4,'Z')
        c=(d/L)%1;bob=(-.028+.056*((c/.75) if c<.75 else 1-(c-.75)/.25))*walk          # head holds still, then darts forward
        a=math.radians(turn);p0=np.array([0,-.128,0])
        for o,co,w in s.parts:
            q=co.copy();r=co-p0;ca,sa=np.cos(a*w),np.sin(a*w);q[:,0]=p0[0]+r[:,0]*ca-r[:,1]*sa;q[:,1]=p0[1]+r[:,0]*sa+r[:,1]*ca;q[:,1]+=w*bob;
            if peck:q[:,1]-=w*.05*peck;q[:,2]-=w*.12*peck
            o.data.vertices.foreach_set('co',q.astype(np.float32).ravel());o.data.update();o.matrix_world=Mw
        for g,th,ta,to in s.legs:
            off=0 if g>0 else .5;c=d/(2*L)+off;n=math.floor(c);u=c-n;D=(n-off)*2*L+L/2-d;up=0
            if u>.5:q=ss_((u-.5)*2);D+=2*L*q;up=math.sin(math.pi*(u-.5)*2)
            if not walk:D=0;up=0
            F=Vector((g*.035,.0-D,.008+.055*up));hip=Vector((g*.045,.005,.185));hk=Vector((g*.040,F.y*.6+.035+.02*up,.105+.03*up));seg(th,Mw@hip,Mw@hk);seg(ta,Mw@hk,Mw@F)
            for o,an in zip(to,(0,32,-32,180)):
                e=math.radians(an);l=.052 if an!=180 else .026;seg(o,Mw@F,Mw@(F+Vector((math.sin(e)*l,-math.cos(e)*l*(1-.4*up),-.004-.03*up))))
def ss_(u):return u*u*(3-2*u)
def cyl_(n,r0,r1,m):
    k=12;vs=[(r*math.cos(2*math.pi*i/k),r*math.sin(2*math.pi*i/k),z) for r,z in((r0,0),(r1,1)) for i in range(k)];return new(n,vs,[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]+[tuple(range(k))[::-1],tuple(range(k,2*k))],m,True)
def seg(o,a,b):
    v=b-a;o.matrix_world=Matrix.Translation(a)@v.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((1,1,max(v.length,1e-4),1))
