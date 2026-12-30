"""Gary: a vending machine with eyes, a flap for a mouth, a bow tie, and nothing but ducks. Faces -Y, stands on z=0."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix
from people import link, mat, prim
import props as K, setpieces as S, ducks as D
V=Vector; pi=math.pi; W,DP,HT=1.0,.80,2.06
MOUTH=V((0,-DP/2,1.33)); WIN=(-.43,.17,.46,1.13)   # x0,x1,z0,z1 of the glass
def T(s,at,size,m,font='ExtraBold',depth=.0008): return S.text(s,at,size,m,(90,0,0),depth,font)
class Gary:
    def __init__(s):
        s.e=link(bpy.data.objects.new('Gary',None)); s.b=link(bpy.data.objects.new('GaryBody',None)); s.b.parent=s.e; s.e.rotation_mode=s.b.rotation_mode='QUATERNION'; s.lq=s.lb=None; O=[]
        red=mat('GaryRed',(.50,.018,.022),.26,Coat_Weight=.8,Coat_Roughness=.08); cr=mat('GaryCream',(.80,.70,.50),.35,Coat_Weight=.4); st=mat('GSteel',(.60,.60,.62),.28,1.); k=mat('GBlack',(.012,.012,.014),.4); ins=mat('GInside',(.62,.62,.60),.6); dk=mat('GDark',(.10,.012,.012),.6)
        y=-DP/2; body=prim('box',V((0,0,HT/2+.03)),(W,DP,HT-.06),red,bevel=.05); body.modifiers['b'].segments=5
        cut=[prim('box',V(((WIN[0]+WIN[1])/2,y+.20,(WIN[2]+WIN[3])/2)),(WIN[1]-WIN[0],.62,WIN[3]-WIN[2]),ins,bevel=0),prim('box',V((0,y+.12,1.33)),(.60,.50,.17),dk,bevel=0)]
        for c in cut: q=body.modifiers.new('c','BOOLEAN'); q.operation='DIFFERENCE'; q.object=c; q.solver='EXACT'; q.material_mode='TRANSFER'
        dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(body.evaluated_get(dg)); me.transform(body.matrix_world)
        for c in cut+[body]: bpy.data.objects.remove(c)
        me.set_sharp_from_angle(angle=math.radians(40)); O.append(link(bpy.data.objects.new('body',me)))
        P=[]; b=lambda c,z,m,bv=.006,r=(0,0,0):P.append(prim('box',V(c),z,m,r,bv))
        # chrome round the glass and mouth, feet, cream face plate
        x0,x1,z0,z1=WIN
        for a,c in(((x0+x1)/2,z0-.012),((x0+x1)/2,z1+.012)): b((a,y-.006,c),(x1-x0+.06,.03,.028),st)
        for a in(x0-.014,x1+.014): b((a,y-.006,(z0+z1)/2),(.028,.03,z1-z0+.03),st)
        for c in(1.232,1.428): b((0,y-.008,c),(.66,.034,.024),st)
        for a in(-.314,.314): b((a,y-.008,1.33),(.026,.034,.20),st)
        b((0,y-.004,.22),(.92,.02,.30),k,.01)
        for i in range(7): b((0,y-.015,.11+.035*i),(.84,.012,.010),st,.002)
        for sx in(-1,1):
            for sy in(-1,1): P.append(prim('cyl',V((sx*.40,sy*.30,.035)),(.09,.09,.07),k,bevel=.01))
        # panel: coin slot, note slot, keypad
        b((.335,y-.004,.80),(.235,.022,.62),cr,.012); b((.335,y-.018,1.02),(.17,.014,.075),k,.005)
        for i,c in enumerate('ABC123456789'):
            q=(.285+.05*(i%3),y-.022,.925-.047*(i//3)); b(q,(.038,.016,.036),st,.004)
        b((.285,y-.018,.66),(.050,.012,.075),st,.004); b((.285,y-.026,.66),(.007,.006,.05),k,0); b((.375,y-.018,.66),(.085,.016,.05),st,.005); b((.375,y-.027,.66),(.066,.006,.006),mat('NoteGlow',(.1,1.,.3),.3,emit=5),0); b((.335,y-.018,.55),(.12,.02,.06),k,.01)
        # shelves and coils
        for z in(z0+.012,.80): b(((x0+x1)/2,y+.232,z),(x1-x0-.004,.44,.016),st,.002); b(((x0+x1)/2,y+.004,z+.004),(x1-x0-.01,.014,.046),cr,.002)
        O.append(K.join(P,'trim')); tx=mat('GInk',(.05,.015,.012),.5); led=mat('GLed',(1.,.25,.05),.4,emit=5)
        for i,c in enumerate('ABC123456789'): O.append(T(c,(.285+.05*(i%3),y-.0308,.925-.047*(i//3)),.026,tx))
        s.disp=T('HELLO',(.335,y-.0262,1.02),.040,led); O.append(s.disp)
        s.coil=[]; from setpieces import curves
        for r,z in enumerate((z0+.02,.808)):
            for c in range(3):
                x=x0+.10+.20*c; n=130; L=[(.080*math.cos(t*.42),.40*t/n-.0,.080*math.sin(t*.42)) for t in range(n)]; o=link(bpy.data.objects.new('coil',curves([(L,False)],.0030,st,'coil',2))); o.location=(x,y+.035,z+.088); s.coil.append(o); O.append(o)
        for i,n in enumerate(('CHIPS','CANDY','WATER','GUM','NUTS','MINTS')): x=x0+.10+.20*(i%3); z=(.804,z0+.016)[i//3]; O.append(T(n,(x,y-.0037,z),.034,tx))
        kinds=['white','mallard','yellow','hen','white','black']; s.d=[]
        for i in range(6):
            q=D.Duck(kinds[i],.60,tag=f'g{i%3}'); q.o.parent=s.b; s.d.append((q,V((x0+.10+.20*(i%3),y+.24,(.810,z0+.022)[i//3])),i))
        g=mat('GGlass',(.9,.95,.95),.02,Alpha=.07); O.append(prim('box',V(((x0+x1)/2,y+.014,(z0+z1)/2)),(x1-x0,.003,z1-z0),g,bevel=0)); O[-1].visible_shadow=False
        # marquee
        O.append(prim('box',V((0,y-.012,1.945)),(.80,.035,.125),mat('Marq',(1.,.80,.45),.4,emit=1.5),bevel=.012)); O.append(T('SNACKS',(0,y-.0305,1.943),.105,mat('MarqT',(.45,.01,.015),.4)))
        O.append(prim('box',V((0,y-.002,1.665)),(.84,.022,.335),cr,bevel=.05))
        # bow tie
        bt=mat('BowTie',(.012,.012,.016),.38,Sheen_Weight=.5); L=[]
        for sd in(-1,1):
            Pn=[];n=18
            for i in range(n+1):
                u=i/n; h=.022+.050*math.sin(min(1,u*1.15)*pi/2)**1.5; d=.020+.020*math.sin(u*pi)
                for j in range(16): a=2*pi*j/16; Pn.append((sd*(.012+.125*u),-d*math.cos(a)*(1+.25*math.sin(2*a)),h*math.sin(a)*(1+.03*math.sin(u*9))))
            me=bpy.data.meshes.new('bow'); me.from_pydata(Pn,[],[(i*16+j,i*16+(j+1)%16,(i+1)*16+(j+1)%16,(i+1)*16+j) for i in range(n) for j in range(16)]+[tuple(range(16)),tuple(range(n*16,n*16+16))]); me.materials.append(bt); me.shade_smooth(); o=link(bpy.data.objects.new('bow',me)); L.append(o)
        L.append(prim('box',V((0,-.012,0)),(.040,.050,.050),bt,bevel=.012)); o=K.join(L,'bowtie'); o.location=(0,y-.045,1.178); o.scale=(1.15,)*3; O.append(o)
        # cord
        O.append(link(bpy.data.objects.new('cord',curves([([(.3,DP/2,.15),(.32,DP/2+.05,.05),(.30,DP/2+.2,.012),(.1,DP/2+.5,.012),(.15,DP/2+.9,.012)],False)],.008,k,'cord',2))))
        # flap: hinged on its top edge
        s.flap=link(bpy.data.objects.new('flap',None)); s.flap.location=(0,y+.004,1.413); fl=[prim('box',V((0,-.004,-.083)),(.594,.018,.166),cr,bevel=.006),prim('box',V((0,-.017,-.140)),(.30,.014,.018),k,bevel=.004)]; f=K.join(fl,'flapm'); f.parent=s.flap; O.append(s.flap); t=T('PUSH',(0,-.0148,-.075),.052,tx); t.parent=s.flap
        # eyes with lids and brows
        wh=mat('EyeW',(.86,.86,.83),.10,Coat_Weight=1.); s.eye=[]; R=.118
        im=mat('EyeI',(.045,.20,.42),.15,Coat_Weight=1.); 
        for sd in(-1,1):
            c=V((sd*.185,y+.012,1.665)); O.append(prim('sph',c,(2*R,2*R,2*R),wh,seg=48)); p=link(bpy.data.objects.new('gaze',None)); p.location=c; O.append(p)
            for a0,a1,m,rr in((0,.50,im,R+.0015),(0,.28,k,R+.0030)):
                Pn=[(0,-rr,0)];n=32
                for i in range(1,7): a=a1*i/6; Pn+=[(rr*math.sin(a)*math.cos(2*pi*j/n),-rr*math.cos(a),rr*math.sin(a)*math.sin(2*pi*j/n)) for j in range(n)]
                me=bpy.data.meshes.new('pup'); me.from_pydata(Pn,[],[(0,1+j,1+(j+1)%n) for j in range(n)]+[(1+i*n+j,1+(i+1)*n+j,1+(i+1)*n+(j+1)%n,1+i*n+(j+1)%n) for i in range(5) for j in range(n)]); me.shade_smooth(); me.materials.append(m); o=link(bpy.data.objects.new('pup',me)); o.parent=p
            g=prim('sph',V((sd*0-.030,-R*.93,.040)),(.026,.012,.026),mat('Glint',(1,1,1),.2,emit=2.),seg=16); g.parent=p
            lids=[]
            for up in(1,-1):
                rr=R+.008; Pn=[];n=30;q=10
                for i in range(q+1):
                    a=pi/2*i/q
                    for j in range(n+1): u=pi*j/n; Pn.append((rr*math.cos(u),-rr*math.sin(u)*math.cos(a),up*rr*math.sin(u)*math.sin(a)))
                me=bpy.data.meshes.new('lid'); me.from_pydata(Pn,[],[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(q) for j in range(n)]); me.shade_smooth(); me.materials.append(red); o=link(bpy.data.objects.new('lid',me)); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.007; so.offset=1; h=link(bpy.data.objects.new('lidh',None)); h.location=c; o.parent=h; h.rotation_mode='XYZ'; lids.append(h); O.append(h)
            br=prim('box',V((0,0,0)),(.20,.030,.036),k,bevel=.012); bh=link(bpy.data.objects.new('brow',None)); br.parent=bh; bh.location=(sd*.185,y-.105,1.815); O.append(bh); s.eye.append((sd,p,lids[0],lids[1],bh))
        for o in O:
            if o.parent is None: o.parent=s.b
        for n_,p_,z_,e_,sz in(('GWin',(-.13,y+.06,1.115),0,5,.4),('GWin2',(-.13,y+.06,.785),0,3.5,.4),('GMarq',(0,y-.12,1.99),0,2.2,.5)):
            l=bpy.data.lights.new(n_,'AREA'); l.shape='RECTANGLE'; l.size=.5; l.size_y=.06; l.energy=e_; l.color=(1.,.93,.80); o=link(bpy.data.objects.new(n_,l)); o.location=p_; o.parent=s.b; o.visible_camera=False; o.rotation_euler=(0,0,0) if n_[:4]=='GWin' else (-1.2,0,0); s.__dict__[n_]=l
    def pose(s,f,M,tilt=(0,0),flap=0.,look=(0,0),lid=.12,low=.06,brow=0.,by=0.,shake=0.,squash=1.,yaw=0.,t=0.,wild=0.,win=1.):
        """tilt: (forward, sideways) degrees about the floor; look: (-1..1 to his left, up); lid 0 open..1 shut; brow + worried, - angry; by: brow height"""
        l,r,_=M.decompose()
        s.e.location=l; s.e.rotation_quaternion=r; s.e.keyframe_insert('location',frame=f); s.e.keyframe_insert('rotation_quaternion',frame=f)
        a,b=math.radians(tilt[0]),math.radians(tilt[1])+shake*.030*math.sin(t*61); px=.42*(1 if b>0 else -1); py=-.33 if a>0 else .33
        B=Matrix.Translation((px,py,0))@Matrix.Rotation(b,4,'Y')@Matrix.Rotation(a,4,'X')@Matrix.Translation((-px,-py,0))@Matrix.Rotation(yaw,4,'Z')@Matrix.Translation((shake*.010*math.sin(t*83+1),shake*.008*math.sin(t*71),abs(shake)*.018*abs(math.sin(t*37)))); l,r,_=B.decompose(); s.b.location=l; s.b.rotation_quaternion=r; q=1/math.sqrt(squash); s.b.scale=(q,q,squash)
        for p in('location','rotation_quaternion','scale'): s.b.keyframe_insert(p,frame=f)
        s.flap.rotation_euler=(-math.radians(78)*flap,0,0); s.flap.keyframe_insert('rotation_euler',frame=f)
        for sd,p,u,d,h in s.eye:
            p.rotation_euler=(math.radians(-24)*look[1],0,math.radians(30)*look[0]); p.keyframe_insert('rotation_euler',frame=f)
            u.rotation_euler=(math.radians(-48+48*2*lid*.95),0,0); d.rotation_euler=(math.radians(58-50*low*1.6),0,0); h.location.z=1.815+.035*by; h.rotation_euler=(0,sd*brow*.42,0)
            for o in(u,d): o.keyframe_insert('rotation_euler',frame=f)
            h.keyframe_insert('rotation_euler',frame=f); h.keyframe_insert('location',frame=f)
        for q,p,i in s.d:
            j=wild; q.pose(f,Matrix.Translation(p+V((.012*j*math.sin(t*23+i*2),0,.03*j*abs(math.sin(t*17+i)))))@Matrix.Rotation(.25*math.sin(i*2.1)+.12*math.sin(t*1.3+i),4,'Z'))
        for i in range(3): q=s.d[i][0]; q.face(f,quack=max(0,math.sin(t*(3+9*wild)+i*2.1)-.93+.6*wild)*(3 if wild==0 else 1),turn=.7*math.sin(t*(.9+3*wild)+i*2),nod=.2*math.sin(t*1.7+i))
        
        for l,e in((s.GWin,5),(s.GWin2,3.5)): l.energy=e*win; l.keyframe_insert('energy',frame=f)
    def spin(s,i,f,a): s.coil[i].rotation_euler=(0,a,0); s.coil[i].keyframe_insert('rotation_euler',frame=f)
