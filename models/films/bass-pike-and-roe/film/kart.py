"""the red go-kart of In My Way, on its own"""
from cast import *
class W_:pass
W=W_()
def tube(name,pts,r,m,cyc=False,n=3):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=n;c.use_fill_caps=True;sp=c.splines.new('POLY');sp.points.add(len(pts)-1);sp.use_cyclic_u=cyc
    for p,q in zip(sp.points,pts):p.co=(*q,1)
    c.materials.append(m);o=bpy.data.objects.new(name,c);sc().objects.link(o);return o
def sign_(name,w,h,t,sz,bg=(226,222,210)):
    im=Image.new('RGB',(w,h),bg);ImageDraw.Draw(im).text((w/2,h/2),t,font=font(sz),fill=(26,28,30),anchor='mm');im.save(TX+name+'.png');return mat(name,TX+name+'.png',rough=.6)
def kmats():
    W.steel=mat('kst',color=(.45,.45,.46),rough=.3,metal=1);W.dsteel=mat('kds',color=(.16,.16,.17),rough=.4,metal=1);W.rub=mat('krub',color=(.02,.02,.022),rough=.8);W.dark=mat('kdk',color=(.03,.03,.033),rough=.5);W.num=sign_('k_num',400,400,'40',250);W.plate=sign_('k_plate',900,240,'COMPANY CAR',118)
class Kart:
    def __init__(s):
        s.e=bpy.data.objects.new('kart',None);sc().objects.link(s.e);red=mat('kred',color=(.50,.035,.018),rough=.22,coat=.9);fr=mat('kfr',color=(.045,.045,.05),rough=.35,metal=.7);s.ob=[];st=W.steel;blk=W.rub
        def P(o,ix=3):o.parent=s.e;o.pass_index=ix;s.ob.append(o);return o
        def loft(name,secs,m,ix=3):    # sections (y,halfwidth,z0,z1), rounded box
            vs=[];n=20
            for y,w,z0,z1 in secs:
                for i in range(n):
                    a=2*math.pi*i/n;c,q=math.cos(a),math.sin(a);e=.55;vs.append((w*math.copysign(abs(c)**e,c),y,(z0+z1)/2+(z1-z0)/2*math.copysign(abs(q)**e,q)))
            fs=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(secs)-1) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(len(vs)-n,len(vs)))];return P(new(name,vs,fs,m,True),ix)
        loft('nose',[(-1.02,.20,.09,.16),(-1.00,.34,.07,.22),(-.90,.42,.06,.29),(-.74,.38,.07,.36),(-.56,.27,.10,.42),(-.46,.24,.12,.44)],red)
        for g in(-1,1):
            o=loft('pod',[(-.36,.05,.09,.15),(-.33,.085,.07,.24),(-.10,.10,.07,.28),(.25,.10,.07,.28),(.33,.07,.09,.22)],red);o.location=(g*.42,0,0)
        P(box('pan',-.30,.30,-.86,.66,.055,.075,fr))
        for g in(-1,1):P(tube('rl',[(g*.30,-.86,.10),(g*.32,.0,.10),(g*.30,.74,.10)],.018,fr))
        P(tube('fb',[(-.40,-.92,.16),(-.36,-1.09,.16),(.36,-1.09,.16),(.40,-.92,.16)],.022,st));P(tube('rb',[(-.50,.62,.16),(-.50,.86,.17),(.50,.86,.17),(.50,.62,.16)],.022,st));P(tube('ax',[(-.5,.60,.15),(.5,.60,.15)],.018,st));P(tube('ax2',[(-.48,-.62,.13),(.48,-.62,.13)],.016,st))
        P(box('seat',-.21,.21,.10,.46,.10,.17,blk,.03));o=P(box('seatb',-.22,.22,.43,.50,.12,.62,blk,.03));o.rotation_euler=(0,0,0)
        for g in(-1,1):P(box('ss',g*.215-.02,g*.215+.02,.14,.48,.12,.34,blk,.015))
        P(box('eng',-.05,.27,.56,.80,.12,.40,W.dsteel,.02))
        for i in range(5):P(box('fin',-.07,.29,.55,.81,.30+i*.028,.312+i*.028,st))
        P(tube('exh',[(-.05,.66,.20),(-.16,.68,.20),(-.24,.76,.24),(-.26,1.0,.30)],.034,st));s.exh=Vector((-.26,1.02,.31))
        o=P(quad('num',[(-.15,-.735,.372),(.15,-.735,.372),(.12,-.57,.425),(-.12,-.57,.425)],W.num));o2=P(quad('plate',[(.27,.885,.20),(-.27,.885,.20),(-.27,.885,.35),(.27,.885,.35)],W.plate));P(box('plb',-.28,.28,.862,.882,.19,.36,fr))
        # steering
        s.sw=bpy.data.objects.new('sw',None);sc().objects.link(s.sw);s.sw.parent=s.e;s.swc=Vector((0,-.20,.585));a=math.radians(28)
        s.swr=Matrix.Translation(s.swc)@Matrix.Rotation(-(math.pi/2-a)*1,4,'X')
        n=36;o=tube('rim',[(.145*math.cos(2*math.pi*i/n),.145*math.sin(2*math.pi*i/n),0) for i in range(n)],.0135,blk,True);o.parent=s.sw;o.pass_index=2;s.ob.append(o)
        for k in range(3):q=-math.pi/2+k*2*math.pi/3;o=tube('spk',[(0,0,0),(.14*math.cos(q),.14*math.sin(q),0)],.009,st);o.parent=s.sw;o.pass_index=2;s.ob.append(o)
        P(tube('col',[tuple(s.swc),(0,-.55,.25)],.012,st))
        s.wh=[]
        def wheel(x,y,r,w):
            pr=[(r*.52,-w/2),(r*.90,-w/2),(r,-w/2+.025),(r,w/2-.025),(r*.90,w/2),(r*.52,w/2)];n=32;vs=[(z,q*math.cos(2*math.pi*i/n),q*math.sin(2*math.pi*i/n)) for q,z in pr for i in range(n)];o=new('tyre',vs,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(5) for i in range(n)],blk,True);P(o)
            h=cyl('hub',r*.53,-w*.36,w*.36,0,0,st,20);h.rotation_euler=(0,math.pi/2,0);h.parent=o;h.pass_index=3;s.ob.append(h)
            for k in range(5):
                q=2*math.pi*k/5
                for sd in(-1,1):b=box('b',sd*w*.36-.008,sd*w*.36+.008,r*.30*math.cos(q)-.014,r*.30*math.cos(q)+.014,r*.30*math.sin(q)-.014,r*.30*math.sin(q)+.014,W.dark);b.parent=o;b.pass_index=3;s.ob.append(b)
            s.wh.append((o,Vector((x,y,r)),r))
        for g in(-1,1):wheel(g*.47,-.62,.135,.13);wheel(g*.47,.60,.15,.17)
    def at(s,K,roll=0,steer=0):
        s.K=K;s.e.matrix_world=K;s.sw.matrix_local=s.swr@Matrix.Rotation(math.radians(steer*2.2),4,'Z')
        for i,(o,p,r) in enumerate(s.wh):o.matrix_local=Matrix.Translation(p)@Matrix.Rotation(math.radians(-steer) if p.y<0 else 0,4,'Z')@Matrix.Rotation(roll/r,4,'X')
        for o in s.ob:o.hide_render=False
    def show(s,v):
        for o in s.ob:o.hide_render=not v
    def rim(s,ang):   # world point on the steering wheel
        return s.K@s.swr@Vector((.145*math.cos(ang),.145*math.sin(ang),0))
