"""The tandem: modelled in metres, front towards -Y, wheels on z=0. key(frame, matrix, metres rolled, crank angle)."""
import math, random, bpy
from mathutils import Vector, Matrix
from base import mat, link, tube, lathe, mesh, empty, boxes
R=.335; BBZ=.285; CR=.165
FW,RW=(-.99),(.83); BB=(-.36,.38); SAD=((-.14,.95),(.60,.93)); GRIP=((-.60,1.07),(.065,1.07)); GX=.265; PX=.155
def pedal(i,side,a):
    """pedal axle in bike space; i=0 front, 1 rear; side +1 = rider's left"""
    a=a+(math.pi if side>0 else 0); return Vector((side*PX,BB[i]-CR*math.sin(a),BBZ+CR*math.cos(a)))
def arc(c,r,a0,a1,n,x=0): return [(x,c[0]+r*math.cos(a0+(a1-a0)*k/n),c[1]+r*math.sin(a0+(a1-a0)*k/n)) for k in range(n+1)]
class Tandem:
    def __init__(s):
        s.root=empty('tandem'); s.root.rotation_mode='QUATERNION'; r=s.root
        paint=mat('Paint',(.86,.42,.015),.25,.1,Coat_Weight=1.); chrome=mat('Chrome',(.75,.76,.78),.18,1.); tyre=mat('Tyre',(.62,.55,.42),.75); rub=mat('Rubber',(.02,.02,.02),.7); tan=mat('Leather',(.24,.085,.03),.45,Coat_Weight=.3); dark=mat('ChainSteel',(.10,.10,.11),.35,1.); wick=mat('Wicker',(.45,.26,.10),.8); redr=mat('Reflector',(.7,.01,.01),.2,emit=.3)
        T=lambda P,rad,m=paint,n=12:tube(P,rad,m,n,'tube',r)
        def bend(a,b,c,k=8): a,b,c=map(Vector,(a,b,c)); return [tuple(a*(1-t)**2+b*2*t*(1-t)+c*t*t) for t in (i/k for i in range(k+1))]
        hd=Vector((0,-.735,.86)); hb=Vector((0,-.775,.72)); s1=(0,SAD[0][0]-.0,.80); s2=(0,SAD[1][0]-.02,.78); b1=(0,BB[0],BBZ); b2=(0,BB[1],BBZ); hub=(0,RW,R)
        T([tuple(hd+Vector((0,.013,.05))),tuple(hb-Vector((0,.013,.03)))],.021); T([b1,s1],.0165); T([b2,s2],.0165); T([tuple(hd),s1],.0155); T([s1,s2],.0155); T([tuple(hb),b1],.019); T([b1,b2],.019); T([tuple(hb),(0,.443,.44)],.0125)
        for x in(-1,1):
            T([(x*.035,BB[1]+.03,BBZ),(x*.062,RW,R)],.0095); T([(x*.022,s2[1]+.01,.74),(x*.062,RW,R)],.0085); T(bend((x*.045,hb.y-.012,.70),(x*.055,FW+.10,.55),(x*.055,FW,R)),.0105); T([(x*.0,hb.y-.006,.70),(x*.045,hb.y-.012,.70)],.013)
            tube([(x*.055,FW,R),(x*.075,FW,R)],.012,chrome,10,'nut',r); tube([(x*.055,RW,R),(x*.078,RW,R)],.012,chrome,10,'nut',r)
        for y,z in SAD:
            T([(0,y-.0,.74),(0,y+.01,z-.045)],.0125,chrome); V=[];F=[];n=20;k=11
            for i in range(k):
                u=i/(k-1); yy=y-.135+.27*u; w=.018+.075*(1/(1+math.exp(-(u-.55)*11))); w*=math.sqrt(max(.02,1-max(0,(u-.86)/.14)**2))*math.sqrt(max(.02,1-max(0,(.08-u)/.08)**2)); top=z+.012*(u-.4)**2*4
                V+=[(w*math.cos(6.2832*j/n),yy,top-.022+(.026 if math.sin(6.2832*j/n)>0 else .034)*math.sin(6.2832*j/n)) for j in range(n)]
            F=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k-1) for j in range(n)]+[tuple(range(n)),tuple((k-1)*n+j for j in range(n))[::-1]]; mesh('saddle',V,F,tan,True,r)
            for x in(-.045,.045): o=tube([(x+.018*math.cos(q*.9),y+.085+.018*math.sin(q*.9),z-.075+.0022*q) for q in range(26)],.003,chrome,6,'spring',r)
        # bars: front swept back, rear bar clamped to the front seat post
        s.bar=empty('bar'); s.bar.parent=r
        T([tuple(hd+Vector((0,.013,.05))),(0,-.715,1.02)],.0125,chrome)
        for x in(-1,1):
            T(bend((0,-.72,1.03),(x*.20,-.80,1.03),(x*.255,-.70,1.065))+[(x*GX,GRIP[0][0]-.05,GRIP[0][1])],.011,chrome); tube([(x*(GX-.002),GRIP[0][0]-.065,GRIP[0][1]),(x*GX,GRIP[0][0]+.06,GRIP[0][1])],.0165,rub,12,'grip',r)
            T(bend((0,-.12,.90),(x*.17,-.10,.93),(x*.235,-.03,1.03))+[(x*GX,GRIP[1][0]-.06,GRIP[1][1])],.011,chrome); tube([(x*(GX-.002),GRIP[1][0]-.065,GRIP[1][1]),(x*GX,GRIP[1][0]+.06,GRIP[1][1])],.0165,rub,12,'grip',r)
        o=lathe([(.026,0),(.027,.008),(.022,.020),(.010,.028),(.002,.030)],chrome,20,'bell',r); o.location=(-.17,-.755,1.05)
        # basket
        c=(0,-.95,.86); it=[]
        for k in range(8):
            z=c[2]+.025*k; w=.13+.005*k; d=.095+.004*k; tube([(w*sx,c[1]+d*sy,z) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1.0))],.006 if k<7 else .009,wick,6,'weave',r)
        for k in range(28):
            q=k/28*4; e=int(q); f=q-e; x,y=[(-1+2*f,-1),(1,-1+2*f),(1-2*f,1),(-1,1-2*f)][e]; tube([(x*.13,c[1]+y*.095,c[2]-.005),(x*.165,c[1]+y*.123,c[2]+.185)],.004,wick,5,'stake',r)
        boxes([((-.13,c[1]-.095,c[2]-.008),(.13,c[1]+.095,c[2]))],wick,'floor',0,r)
        # mudguards
        for cy,a0,a1 in((FW,.35,2.6),(RW,.15,2.75)):
            V=[];n=26
            for i in range(n+1):
                a=a0+(a1-a0)*i/n
                for x,rr in((-.030,.352),(-.018,.366),(0,.371),(.018,.366),(.030,.352)): V.append((x,cy+rr*math.cos(a),R+rr*math.sin(a)))
            mesh('guard',V,[(i*5+j,i*5+j+1,(i+1)*5+j+1,(i+1)*5+j) for i in range(n) for j in range(4)],paint,True,r)
        lathe([(.0,0),(.022,.002),(.022,.012),(.0,.014)],redr,16,'refl',r).matrix_local=Matrix.Translation((0,RW+.370,.405))@Matrix.Rotation(-math.pi/2,4,'X')
        # wheels
        s.wheels=[]
        for y in(FW,RW):
            w=empty('wheel',(0,y,R)); w.parent=r; s.wheels.append(w)
            def ring(rad,th,m,sx=1.):
                n,k=56,10; V=[(th*sx*math.cos(6.2832*j/k),(rad+th*math.sin(6.2832*j/k))*math.cos(6.2832*i/n),(rad+th*math.sin(6.2832*j/k))*math.sin(6.2832*i/n)) for i in range(n) for j in range(k)]; mesh('ring',V,[(i*k+j,i*k+(j+1)%k,((i+1)%n)*k+(j+1)%k,((i+1)%n)*k+j) for i in range(n) for j in range(k)],m,True,w)
            ring(.316,.019,tyre); ring(.294,.009,chrome,1.3); tube([(-.045,0,0),(.045,0,0)],.017,chrome,14,'hub',w); V=[];F=[]
            for i in range(32):
                a=6.2832*i/32; b=a+(.55 if i%4<2 else -.55); x=.035*(1 if i%2 else -1); p=Vector((x,.016*math.cos(b),.016*math.sin(b))); q=Vector((0,.290*math.cos(a),.290*math.sin(a))); d=(q-p).normalized(); u=d.orthogonal().normalized(); v=d.cross(u); k=len(V)
                for e in(p,q): V+=[tuple(e+(u*math.cos(2.0944*j)+v*math.sin(2.0944*j))*.0013) for j in range(3)]
                F+=[(k+j,k+(j+1)%3,k+3+(j+1)%3,k+3+j) for j in range(3)]
            mesh('spokes',V,F,chrome,False,w)
        # cranks, rings, chains (drive side = rider's right, -X)
        s.cranks=[]; s.pedals=[]
        for i,y in enumerate(BB):
            c=empty('crank',(0,y,BBZ)); c.parent=r; s.cranks.append(c); tube([(-.075,0,0),(.075,0,0)],.012,chrome,12,'axle',c)
            for sd in(-1,1): tube([(sd*.085,0,0),(sd*.10,0,-sd*CR if True else 0)],.0095,chrome,8,'arm',c)
            for x in((-.060,-.072) if i==1 else (-.072,)):
                n=44; V=[]
                for j in range(n*2): a=6.2832*j/(2*n); rr=.088+(.004 if j%2 else 0); V+=[(x-.0015,rr*math.cos(a),rr*math.sin(a)),(x-.0015,.070*math.cos(a),.070*math.sin(a))]
                mesh('chainring',V,[(2*j,2*j+1,2*((j+1)%(2*n))+1,2*((j+1)%(2*n))) for j in range(2*n)],chrome,False,c)
                for q in range(5): a=6.2832*q/5; tube([(x-.0015,.01*math.cos(a),.01*math.sin(a)),(x-.0015,.074*math.cos(a),.074*math.sin(a))],.0055,chrome,6,'spider',c)
            for sd in(-1,1):
                p=empty('pedal'); p.parent=r; s.pedals.append((i,sd,p)); boxes([((-.045,-.046,-.010),(.045,-.030,.010),0),((-.045,.030,-.010),(.045,.046,.010),0),((-.008,-.045,-.008),(.008,.045,.008),1),((-.045,-.045,-.007),(-.038,.045,.007),1),((.038,-.045,-.007),(.045,.045,.007),1)],[rub,chrome],'pedal',.002,p)
        for y0,r0,y1,r1,z1,x in((BB[0],.09,BB[1],.09,BBZ,-.0735),(BB[1],.09,RW,.038,R,-.0615)):
            A=[(x,y0+r0*math.cos(a),BBZ+r0*math.sin(a)) for a in [math.pi/2+math.pi*k/14 for k in range(15)]]; B=[(x,y1+r1*math.cos(a),z1+r1*math.sin(a)) for a in [-math.pi/2+math.pi*k/14 for k in range(15)]]; tube(A+B+[A[0]],.0035,dark,6,'chain',r)
        s.stand=empty('stand',(0.05,BB[1]+.09,.26)); s.stand.parent=r; tube([(0,0,0),(.13,.02,-.255)],.008,chrome,8,'leg',s.stand)
    def key(s,f,M,dist,ang,stand=False):
        l,q,_=M.decompose(); s.root.location=l; s.root.rotation_quaternion=q; s.root.keyframe_insert('location',frame=f); s.root.keyframe_insert('rotation_quaternion',frame=f)
        for w in s.wheels: w.rotation_euler=(dist/R,0,0); w.keyframe_insert('rotation_euler',frame=f)
        for i,c in enumerate(s.cranks): c.rotation_euler=(ang,0,0); c.keyframe_insert('rotation_euler',frame=f)
        for i,sd,p in s.pedals: p.location=pedal(i,sd,ang); p.keyframe_insert('location',frame=f)
        s.stand.rotation_euler=(0,0,0) if stand else (math.radians(-80),0,0); s.stand.keyframe_insert('rotation_euler',frame=f)
