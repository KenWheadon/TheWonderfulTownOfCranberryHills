"""Shot list for "A Regular Day": what happens, when, and where the camera is. Metres and seconds."""
from base import *
import place, props, sea, ox as OX
from place import HY,FZ,KNEEL,SX,STALLS
from people import curve
DAWN,DAY=place.DAWN,place.DAY
EVE=dict(hdri='kloofendal_misty_morning_puresky',strength=.62,sun=((-.78,-.40,.20),8.,(1,.50,.20)),grade=((1.55,.78,.42),(.62,.62,1.05)))
V=Vector; SOFT={'soften':[[0,.35]]}
def hd(p,q): return math.degrees(math.atan2(q[0]-p[0],-(q[1]-p[1])))
def garden(c,pondfog=10,ripple=None,room=False,mist=1.,plants=True): M=place.garden(pondfog=pondfog,ripple=ripple,mist=mist,plants=plants); place.gate(M); c.M=M; (place.room(M) if room else None); place.room_light(60 if not room else 95); return M
def kois(c,L,z=-.27):
    """L=[(kind,seed,centre,radius,speed,phase,size)] circling fish"""
    for k,s,(x,y),r,v,ph,sz in L:
        o=sea.Koi(k,s); o.rig.scale=(sz,)*3; w=v/r
        def at(t,o=o,x=x,y=y,r=r,w=w,ph=ph,s=s): a=ph+w*t; return Matrix.Translation((x+r*math.cos(a),y+r*.8*math.sin(a),z-.05*(s%3)))@Matrix.Rotation(a+(math.pi if w>0 else 0),4,'Z')@Matrix.Scale(sz,4)
        for f,t in c.times(): o.swim(f,t,1.0,1.1,bend=-22 if w>0 else 22)
        c.move(o.rig,at)
def drops(c,at,t0,n=70,v=2.2,seed=1,r=.011):
    R=random.Random(seed); m=mat('Drop',(.75,.85,.88),.03,Transmission_Weight=.0,Specular_IOR_Level=1.,Alpha=.75,Coat_Weight=1.); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1); s=bpy.context.object; s.data.materials.append(m); s.data.shade_smooth(); s.hide_render=True
    for k in range(n):
        o=link(bpy.data.objects.new('drop',s.data)); a=R.uniform(0,6.28); u=V((math.cos(a)*R.uniform(.1,.55),math.sin(a)*R.uniform(.1,.55),R.uniform(.5,1.1)))*v; q=r*R.uniform(.35,1.2); d=R.uniform(0,.12)
        for f,t in c.times():
            x=t-t0-d; p=V(at)+u*max(0,x)-V((0,0,4.9*max(0,x)**2)); o.location=p; o.scale=(q,q,q*1.25); o.hide_render=not(x>0 and p.z>-.15)
            for h in('location','scale','hide_render'): o.keyframe_insert(h,frame=f)
def arc(p,q,h,t0,t1):
    """a thrown path from p to q"""
    p,q=V(p),V(q); return lambda t:p.lerp(q,min(1,max(0,(t-t0)/(t1-t0))))+V((0,0,4*h*min(1,max(0,(t-t0)/(t1-t0)))*(1-min(1,max(0,(t-t0)/(t1-t0))))))
def fly(c,o,path,spin=(9,4,6),t0=0,scale=1.):
    def m(t): u=max(0,t-t0); return Matrix.Translation(path(t))@Matrix.Rotation(spin[2]*u,4,'Z')@Matrix.Rotation(spin[0]*u,4,'X')@Matrix.Rotation(spin[1]*u,4,'Y')@Matrix.Scale(scale,4)
    return c.move(o,m)
def lower(kneel=0): pass
def kneeling(t=0,reach=0.): return dict(rot=(16+14*reach,0,0),bend=30+22*reach,hips=(0,.10-.06*reach,-.48-.06*reach),sway=.3,Left=dict(at=(.13,-.28,.09)),Right=dict(at=(-.13,.30,.14),pitch=62,toe=40,knee=(0,-1,-.3)))
def ride(c,start,heading,speed=OX.SPEED,rider=True,walk=1.,act=None,ph=0.,neck=0.,hat=True,**kw):
    """the ox (wearing the postman's cap) with the chef on its back; returns ox, rider"""
    o=OX.Ox(); h=math.radians(heading); d=V((math.sin(h),-math.cos(h),0)); p0=V((*start,0)); k={}
    for f,t in c.times():
        q=(ph+t/OX.PERIOD*(speed/OX.SPEED))%1; k[t]=o.go(f,ph=q,walk=walk,t=t,neck=neck if not callable(neck) else neck(t),**{a:(b(t) if callable(b) else b) for a,b in kw.items()})
    at=lambda t:p0+d*speed*t; c.move(o.rig,lambda t:Matrix.Translation(at(t))@Matrix.Rotation(h,4,'Z')); c.oxat=at
    if hat: oxhat(c,o)
    r=None
    if rider:
        def root(t):
            M=OX.pose(ph=(ph+t/OX.PERIOD*(speed/OX.SPEED))%1,walk=walk,t=t)[1]; p=at(t); return p.x+d.x*.02,p.y+d.y*.02,.60+float(M[1,3])*1.1,heading
        a=dict(type='stand',root=root,body=lambda t:dict(rot=(-3,1.5*math.sin(2*math.pi*(ph+t/OX.PERIOD)),0),bend=5,hips=(0,0,0),sway=0,Left=dict(at=(.47,-.10,.30),pitch=10,turn=22,knee=(.75,-1,.15)),Right=dict(at=(-.47,-.10,.30),pitch=10,turn=-22,knee=(-.75,-1,.15))),
          hands=lambda t:{s:dict(at=at(t)+V((d.x*.30,d.y*.30,1.62))+V((-d.y,d.x,0))*(.09*g),w=1,dir=(0,-1,-.35),palm=(-g*.5,0,-1),grip=.7) for s,g in(('Left',1),('Right',-1))},blinks=[1.1,3.0],face=dict(SOFT,smile=[[0,.35]])); a.update(act or {}); r=c.actor('chef',**a)
    return o,r
def oxhat(c,o):
    """the cap sits between the horns and rides with the head"""
    e=props.cap(); g=empty('hatgrip'); e.parent=g; g.parent=o.rig; e.scale=(.135,.135,1.15); e.location=(0,-1.155,1.415); e.rotation_euler=(math.radians(24),0,0); o.hat=g; g.rotation_mode='QUATERNION'
    return follow(c,g,o,4)
def follow(c,g,o,b):
    for f in c.fr:
        bpy.context.scene.frame_set(f); pb=o.rig.pose.bones[b]; m=pb.matrix@pb.bone.matrix_local.inverted(); g.matrix_local=m; l,q,k=m.decompose(); g.location=l; g.rotation_quaternion=q; g.keyframe_insert('location',frame=f); g.keyframe_insert('rotation_quaternion',frame=f)
    return g
def pin(c,ob,a,bone,off,rot=(0,0,0),t0=-9,scale=1.):
    """keep an object in someone's hand"""
    R=Matrix.Rotation(math.radians(rot[2]),4,'Z')@Matrix.Rotation(math.radians(rot[1]),4,'Y')@Matrix.Rotation(math.radians(rot[0]),4,'X'); ob.rotation_mode='QUATERNION'
    for f,t in c.times():
        bpy.context.scene.frame_set(f); pb=a.p.rig.pose.bones[bone]; m=a.p.rig.matrix_world@pb.matrix@Matrix.Translation(off)@R@Matrix.Scale(scale,4); l,q,k=m.decompose(); ob.location=l; ob.rotation_quaternion=q; ob.scale=k
        for h in('location','rotation_quaternion','scale'): ob.keyframe_insert(h,frame=f)
    return ob
def mouth(a,t,h=0):
    """where someone's mouth is at time t"""
    x,y,z,hh=a.root(t); c_,rx,ry=props.headbox(a.p); g=a.p.ground; d=V((math.sin(math.radians(hh)),-math.cos(math.radians(hh)),0)); return V((x,y,z+c_.z-g-.185))+d*(ry*.92-c_.y)
# =================================================================== morning
def s01(c): garden(c); kois(c,[('kohaku',1,(1.5,-2.6),1.1,.35,0,.6)]); c.camera([[0,(1.9,-9.6,1.75)],[5,(1.2,-8.3,1.6)]],[[0,(-.4,4,1.75)],[5,(-.4,4,1.65)]],27,8,12.); return DAWN
def s02(c):
    M=garden(c,room=True,plants=not c.board); q=texmat('QuiltBlue','rough_linen',1.2,(.16,.22,.42),coord='Object'); place.quilt(q,HY+1.72,HY+2.98,FZ+.13)
    up=lambda t:curve([[2.0,0],[3.5,1]],t)
    def body(t): u=up(t); b=math.sin(t*1.7)*.4; return dict(rot=(-86+58*u,0,0),bend=0+42*u+b,neck=-6*u,hips=(0,.0,-.80),sway=0,Left=dict(at=(.10,-.86,.10),pitch=-75,knee=(0,-.3,1)),Right=dict(at=(-.10,-.86,.10),pitch=-75,knee=(0,-.3,1)))
    a=c.actor('chef',type='stand',**{'from':(0,HY+2.86)},z=FZ+.13,heading=0,body=body,look_yaw=[[0,0],[1.9,0],[2.6,-14],[4.2,-14],[4.8,8]],look_pitch=[[0,0],[2,0],[3.4,-6]],face={'blink':[[0,1],[1.0,1],[1.25,.3],[1.4,1],[1.7,1],[1.95,0],[3.7,0],[3.78,1],[3.88,0]],'soften':[[1.8,0],[2.6,.5]],'smile':[[3.2,0],[4.2,.45]]},
     hands=lambda t:{s:dict(at=(g*.40,HY+2.95+.10*up(t),FZ+.24),w=1,dir=(0,-1,-.1),palm=(0,0,-1),grip=.2,pole=(g*.8,.6,-.1)) for s,g in(('Left',1),('Right',-1))})
    for k in('apron','sash'): a.p.parts[k].hide_render=True   # not in bed
    c.light((-1.9,HY+1.2,FZ+1.7),(0,HY+3.4,FZ+.4),1.2,26,(1,.78,.52)); c.camera([[0,(-1.35,HY+1.95,FZ+.62)],[5,(-1.45,HY+1.75,FZ+.80)]],[[0,(.05,HY+3.45,FZ+.25)],[2.0,(.05,HY+3.40,FZ+.28)],[3.6,(.02,HY+3.12,FZ+.62)]],[[0,42],[5,38]],3.2,lambda t:(0,HY+3.2,FZ+.5)); return DAWN
P0,P1=(2.35,6.05),(5.65,4.1)
def s03(c):
    garden(c); a=c.actor('chef',type='walk',speed=.78,step_time=.66,**{'from':P0},heading=hd(P0,P1),look_yaw=[[0,0],[1.2,0],[2.2,-38],[4.4,-30]],look_pitch=[[0,4]],blinks=[1.7,4.0],face=dict(SOFT,smile=[[1.5,.1],[2.6,.5]]))
    c.camera([[0,(.75,1.9,.85)],[5,(1.7,1.75,.90)]],lambda t:V(a.root(t)[:3])*.75+V((3.2,5.4,0))*.25+V((0,0,1.12)),34,3.2,lambda t:V(a.root(t)[:3])+V((0,0,1.5))); c.light((2.2,1.8,2.4),(3.8,5,1.2),1.6,55); return DAWN
def s04(c): garden(c,14); c.camera([[0,(-4.6,-3.4,.42)],[4,(-4.0,-3.5,.50)]],[[0,(1.6,2.8,.62)],[4,(1.9,2.8,.66)]],30,5.6,7.); return DAWN
KH=hd(KNEEL,(0.3,.4))
def s05(c):
    garden(c,8); kois(c,[('kohaku',1,(4.0,-1.5),.55,.30,.5,.55),('ogon',2,(3.8,-1.2),.7,-.32,2.5,.5)],-.20)
    c.actor('chef',type='stand',**{'from':KNEEL},z=.02,heading=KH,body=lambda t:kneeling(t),look_pitch=[[0,2],[1.4,-4],[2.4,0]],look_yaw=[[0,-12],[1.5,-10],[3,12]],blinks=[.9,2.9],face=dict(SOFT,smile=[[1.2,.15],[2.2,.75]],eyes_down=.35),hands=lambda t:{'Left':dict(at=V((*KNEEL,.60))+V((-.36,-.05,0)),w=1,dir=(0,-1,-.3),palm=(0,0,-1),grip=.3),'Right':dict(at=(0,0,0),w=0)})
    c.light((3.6,-.2,1.6),(5.4,-2.0,.9),1.1,26); c.camera([[0,(3.35,-.62,.34)],[4,(3.50,-.80,.42)]],(5.42,-2.02,.86),42,2.8,(5.25,-2.0,1.05)); return DAWN
def s06(c):
    garden(c,0); kois(c,[('kohaku',1,(3.9,-1.1),.62,.36,.4,.62),('showa',2,(4.1,-1.3),.95,.33,2.4,.58),('ogon',3,(3.7,-.9),.50,-.30,3.9,.52),('shiro',4,(4.0,-.9),1.15,-.36,5.4,.60),('kohaku',5,(3.6,-1.5),.85,.34,4.4,.50),('kohaku',9,(4.3,-.6),.8,.31,1.4,.44)],-.24)
    c.light((3.0,.6,2.6),(3.9,-1.1,-.2),1.2,170); c.camera([[0,(4.7,-1.95,1.42)],[3.5,(4.45,-1.8,1.28)]],[[0,(3.95,-1.10,-.25)],[3.5,(3.85,-1.05,-.25)]],34,5.6); return DAWN
GR=V((4.72,-1.72,-.18)); GU=V((5.02,-1.86,.80))
def s07(c):
    garden(c,5,ripple=[(GR.x,GR.y,.95),(GR.x-.1,GR.y+.1,1.25)]); path=lambda t:V(curve([[0,tuple(GR+V((.10,-.04,.62)))],[.7,tuple(GR+V((.08,-.03,.66)))],[.98,tuple(GR)],[1.22,tuple(GR)],[1.75,tuple(GU)],[3.5,tuple(GU+V((.02,0,.05)))]],t)); u=lambda t:curve([[.6,.35],[.98,1],[1.22,1],[1.75,.1]],t); side=V((math.cos(math.radians(KH)),math.sin(math.radians(KH)),0))
    a=c.actor('chef',type='stand',**{'from':KNEEL},z=.02,heading=KH,body=lambda t:kneeling(t,u(t)),look_pitch=[[0,6],[1.2,6],[1.8,-8]],blinks=[2.4],face={'stern':[[.4,.9],[1.3,.6],[1.8,0]],'eyes_down':.3,'smile':[[1.6,0],[2.2,.9]],'soften':[[1.7,0],[2.1,.6]]},hands=lambda t:{s:dict(at=path(t)+side*g*(.135 if t>1 else .17)+V((0,0,.02)),w=1,dir=(-g*.5,-1,-.25),palm=(-g*1,0,-.05),grip=.55 if t>1 else .1) for s,g in(('Left',1),('Right',-1))})
    k=sea.Koi('kohaku',1); fx=V((math.sin(math.radians(KH)),-math.cos(math.radians(KH)),0))
    for f,t in c.times(): k.swim(f,t,2.6 if t>1.2 else 1,3.2 if t>1.2 else 1.2,axis='z')
    S=.62; c.move(k.rig,lambda t:Matrix.Translation(path(t)*(1)+fx*.09-V((0,0,.0)) if t>1.1 else GR+fx*.09)@Matrix.Rotation(math.radians(KH)+math.pi/2+.18*math.sin(t*17)*(t>1.2),4,'Z')@Matrix.Rotation(.12*math.sin(t*13)*(t>1.2),4,'X')@Matrix.Translation((0,-.30*S,0))@Matrix.Scale(S,4))
    drops(c,GR+V((0,0,.05)),.97,60,1.7,1); drops(c,GR+V((0,0,.1)),1.28,120,2.7,2)
    c.light((3.4,-.4,1.8),(5.2,-2.0,.8),1.1,34); c.camera([[0,(3.05,-2.75,.62)],[3.5,(3.25,-2.80,.72)]],[[0,(5.05,-1.9,.52)],[1.2,(5.05,-1.9,.46)],[1.9,(5.2,-1.95,.80)]],38,3.5,(5.1,-1.95,.8)); return DAWN
# =================================================================== the knife
TB=(-2.3,5.55); TH=.80
def bench(c):
    put('wooden_table_02',(*TB,0),0,1.); put('wooden_cutting_board',(TB[0]-.02,TB[1]-.06,TH),0,1.25); put('tea_set_01',(TB[0]+.42,TB[1]+.10,TH),30,.6); put('wooden_bowl_01',(TB[0]-.42,TB[1]+.12,TH),0,.7)
CHEF=(TB[0],TB[1]+.62)
def rows(k): return V((TB[0]-.21+.062*k,TB[1]-.10,TH+.030))
def s08(c):
    garden(c,6); bench(c); top=V((TB[0],TB[1]+.02,1.90)); lo=V((TB[0],TB[1]+.10,1.16)); T1,T2,T3=.55,1.05,2.05
    kp=lambda t:V(curve([[0,tuple(lo)],[T1,tuple(lo)],[T2,tuple(top)],[T3,tuple(top+V((0,0,.05)))]],t)); sl=lambda t:max(0,min(1,(t-T2)/(T3-T2)))
    def kn(t): # the knife hand draws fast figures round the fish
        if t<T1: return V((TB[0]-.34,TB[1]+.12,1.18))
        w=(t-T1)*15; g=curve([[T1,0],[T2,1],[T3,1],[2.4,0]],t); return V((TB[0]-.34,TB[1]+.12,1.18)).lerp(V((TB[0]-.30+.20*math.sin(w),TB[1]+.20,1.62+.24*math.sin(w*1.31+.8))),g)
    a=c.actor('chef',type='stand',**{'from':CHEF},heading=0,look_pitch=[[0,8],[T1,6],[T2,-18],[T3,-18],[2.5,6]],face={'stern':[[0,.5],[.6,1]],'smile':[[2.3,0],[2.8,.5]]},body=lambda t:dict(bend=6-9*sl(t),hips=(0,0,-.03),Left=dict(at=(.17,-.05,.09)),Right=dict(at=(-.17,.10,.09))),hands=lambda t:{'Right':dict(at=kn(t),w=1,dir=(.35,-1,.35),palm=(.9,0,-.4),grip=.95),'Left':dict(at=kp(min(t,T1+.18))+V((.12,.05,-.05)) if t<T2 else V((TB[0]+.30,TB[1]+.10,1.10)),w=1,dir=(-.5,-1,.1),palm=(0,0,1),grip=.25)})
    kf=props.knife(); pin(c,kf,a,'RightHand',(0,.075,-.025),(0,0,0)); aim=kf
    for f,t in c.times():   # blade points forward and across
        w=(t-T1)*15; q=Matrix.Rotation(.9*math.sin(w+1.2)*(T1<t<2.3),4,'Z')@Matrix.Rotation(-1.15+.4*math.sin(w*1.31)*(T1<t<2.3),4,'X')@Matrix.Rotation(math.pi/2,4,'Y'); aim.rotation_quaternion=q.to_quaternion(); aim.keyframe_insert('rotation_quaternion',frame=f)
    k=sea.Koi('kohaku',1); 
    for f,t in c.times(): k.swim(f,t,1.6,3.)
    c.move(k.rig,lambda t:Matrix.Translation(kp(t))@Matrix.Rotation(math.pi/2+max(0,t-T1)*2.4,4,'Z')@Matrix.Rotation(max(0,t-T1)*3.1,4,'X')@Matrix.Translation((0,-.28,0))@Matrix.Scale(.6,4)); c.show(k.rig,-9,T3)
    wh=mat('Slash',(1,.97,.9),.5,emit=5.); wh.cycles.emission_sampling='NONE'
    for i in range(7):   # flashes of steel
        t0=T2+.05+i*.135; an=[.6,-.5,1.2,.1,-1.0,.9,-.2][i]; n=22; pts=[(math.cos(-.9+1.8*j/n)*.55-.35,0,math.sin(-.9+1.8*j/n)*.55) for j in range(n+1)]; o=tube(pts,[.0075*math.sin(math.pi*j/n)+.0002 for j in range(n+1)],wh,5,'slash'); o.location=top+V((0,-.10,0)); o.rotation_euler=(.1,an*2.2,0); c.show(o,t0,t0+.10); o.visible_shadow=False
    R=random.Random(3)
    for i in range(8):
        n=props.nigiri(i); q=top+V((R.uniform(-.25,.25),R.uniform(-.1,.1),R.uniform(-.12,.14))); fly(c,n,lambda t,q=q,i=i:q+(rows(i)-q)*min(1,max(0,(t-T3)/.62))+V((0,0,.35*4*min(1,max(0,(t-T3)/.62))*(1-min(1,max(0,(t-T3)/.62))))),(R.uniform(6,14),R.uniform(4,9),0),T3,1.35); c.show(n,T3,T3+.60)
    props.poof(c,top,T3-.05,.34,4,n=16,dur=.7); c.light((TB[0]+.6,3.4,2.4),(TB[0],6,1.5),1.4,60); c.camera([[0,(TB[0]+.55,3.05,1.42)],[3.2,(TB[0]+.35,3.25,1.45)]],[[0,(TB[0],6.0,1.36)],[1.0,(TB[0],6.0,1.52)],[2.0,(TB[0],6.0,1.52)],[2.6,(TB[0],6.0,1.36)]],38,3.5,(TB[0],5.9,1.5)); return DAWN
def s09(c):
    garden(c,0,plants=not c.board); bench(c)
    for i in range(8):
        n=props.nigiri(i); t0=.15+i*.17; q=rows(i); c.move(n,lambda t,q=q,t0=t0:Matrix.Translation(q+V((0,0,max(0,4.9*(t0+.22-t)**2*1.6 if t<t0+.22 else .012*math.exp(-9*(t-t0-.22))*abs(math.sin(26*(t-t0-.22)))))))@Matrix.Rotation(math.pi/2+.05*math.sin(i*3),4,'Z')@Matrix.Rotation(max(0,t0+.22-t)*7,4,'X')@Matrix.Scale(1.0,4)); c.show(n,t0-.1)
    c.light((TB[0]+.5,4.6,1.7),rows(4),.5,9); c.camera([[0,(TB[0]-.30,TB[1]-.62,1.06)],[2.6,(TB[0]+.06,TB[1]-.60,1.03)]],[[0,(TB[0]-.10,TB[1]-.08,.83)],[2.6,(TB[0]+.03,TB[1]-.08,.835)]],58,4,lambda t:rows(2.5+t)); return DAWN
# =================================================================== the mailman
MS=(-9.35,5.15)
def letter(): e=empty('letter'); boxes([((-.0015,-.075,-.05),(.0015,.075,.05))],mat('Letter',(.84,.80,.70),.8),'l',0,e); s=lathe([(.012,-.003),(.012,.003)],mat('Seal',(.5,.03,.02),.4),16,'seal',e); s.rotation_euler=(0,math.pi/2,0); return e
def s10(c):
    garden(c); wv=lambda t:curve([[1.5,0],[2.0,1],[3.6,1]],t)
    a=c.actor('mailman',type='walk',speed=1.15,step_time=.55,stop_at=2.3,**{'from':(MS[0]-2.05,MS[1])},heading=90,look_yaw=[[0,0],[1.4,22]],blinks=[1.0,2.9],face={'smile':[[0,.5],[1.2,1]],'ah':lambda t:.8*max(0,math.sin(t*13))*(1.3<t<2.9),'soften':.5},hands=lambda t:{'Right':dict(at=V((a_x(t)+.24,MS[1]-.44,1.42))+V((.06,.09*math.sin(t*11)*wv(t),.0)),w=wv(t),dir=(0,-.1,1),palm=(0,-1,0),grip=.12,pole=(-.9,.2,-.5)),'Left':dict(at=(0,0,0),w=0)})
    l=letter(); pin(c,l,a,'RightHand',(0,.13,-.02),(0,0,90)); c.light((-7.6,3.6,2.3),(-9.6,5.1,1.4),1.2,44); c.camera([[0,(-6.7,3.95,1.45)],[3.6,(-7.0,4.05,1.5)]],[[0,(-10.2,5.2,1.25)],[2.2,(-9.5,5.12,1.36)]],38,3.2,lambda t:V(a.root(t)[:3])+V((0,0,1.55))); return DAWN
def a_x(t): u=min(1,max(0,(t-1.3)/1.)); return MS[0]-2.05+1.15*(min(t,1.3)+(u-u**3+u**4/2 if t>1.3 else 0))
def throw_hand(o,h,t,T=.55,side=-1):
    """windup, whip, follow-through for a right-hand flick towards heading h; o = shoulder point"""
    d=V((math.sin(math.radians(h)),-math.cos(math.radians(h)),0)); s=V((-d.y,d.x,0))*side
    return V(curve([[0,tuple(o+d*.24+s*.02+V((0,0,-.18)))],[T-.22,tuple(o-d*.06+s*.26+V((0,0,.05)))],[T,tuple(o+d*.50+s*.02+V((0,0,.02)))],[T+.25,tuple(o+d*.44-s*.16+V((0,0,-.12)))]],t))
def s11(c):
    garden(c,6); bench(c); [c.move(props.nigiri(i),lambda t,i=i:Matrix.Translation(rows(i))@Matrix.Rotation(math.pi/2,4,'Z')) for i in range(7)]; h=-62; T=.75; sh=V((CHEF[0]-.10,CHEF[1]-.05,1.40))
    a=c.actor('chef',type='stand',**{'from':CHEF},heading=-30,look_yaw=[[0,-10],[.4,-46]],look_pitch=[[0,0]],blinks=[.25,1.5],face={'stern':[[.2,.2],[.5,1],[1.0,.2]],'smile':[[1.0,0],[1.4,.9]],'eyes_right':.4},body=lambda t:dict(twist=curve([[.2,0],[T-.2,20],[T,-26],[1.4,-16]],t),bend=4,Left=dict(at=(.16,-.10,.09)),Right=dict(at=(-.16,.08,.09))),hands=lambda t:{'Right':dict(at=throw_hand(sh,h,t,T),w=1,dir=(-.35,-1,.25),palm=(.6,0,-.8),grip=.35),'Left':dict(at=V((TB[0]+.22,TB[1]+.16,TH+.10)),w=1,dir=(0,-1,-.2),palm=(0,0,-1),grip=.1)})
    n=props.nigiri(8); rel=throw_hand(sh,h,T,T)+V((-.13,-.06,.02)); fly(c,n,lambda t:throw_hand(sh,h,t,T)+V((-.13,-.06,.02)) if t<T else rel+V((-6.4,-.55,.35))*(t-T)-V((0,0,1.4*(t-T)**2)),(3,2,8),T,1.25)
    c.light((TB[0]-.6,3.6,2.2),(TB[0],6,1.4),1.3,52); c.camera([[0,(TB[0]-1.75,3.55,1.45)],[2,(TB[0]-1.6,3.7,1.45)]],(TB[0]-.22,6.0,1.30),45,2.8,(TB[0]-.1,6.0,1.45)); return DAWN
def eat(c,who,at,h,T,face=None,**kw):
    """someone standing whose open mouth receives sushi at time T"""
    f={'wide':[[max(0,T-.45),0],[T-.15,1],[T+.02,1],[T+.10,0]],'smile':[[0,.7],[T-.5,.7],[T-.3,0]],'shock':[[T-.45,0],[T-.2,.8],[T+.1,.8],[T+.35,1.2]],'ah':[[0,0]]}; f.update(face or {}); return c.actor(who,type='stand',**{'from':at},heading=h,face=f,**kw)
def s12(c):
    garden(c,4); T=1.25; a=eat(c,'mailman',MS,90,T,{'ee':lambda t:.7*abs(math.sin((t-T)*13))*(t>T+.15)},look_yaw=[[0,8],[1.2,0]],blinks=[.35,1.85],look_pitch=[[0,0],[T,-3],[T+.1,4]]); m=mouth(a,T); n=props.nigiri(8); st=m+V((1.5,-.02,.20)); fly(c,n,lambda t:st.lerp(m-V((.05,0,.0)),min(1,t/T))+V((0,0,.10*math.sin(math.pi*min(1,t/T)))),(1.2,5.2,2.2),0,1.15); c.show(n,-9,T+.03)
    c.light((-8.2,4.2,2.0),(-9.3,5.1,1.55),.9,24); c.camera([[0,(-8.35,4.20,1.60)],[1.25,(-8.50,4.35,1.60)],[2.4,(-8.52,4.42,1.60)]],[[0,(-8.75,5.10,1.62)],[1.25,(-9.18,5.12,1.60)]],[[0,27],[.3,29],[1.2,50]],2.8,lambda t:m); return DAWN
def s13(c):
    garden(c); T=.75; a=eat(c,'mailman',MS,90,.02,{'shock':1.1,'wide':[[.1,0],[.5,1]]},body=lambda t:dict(rot=(0,5*math.sin(t*38)*sm(t*2),0),bend=3)); c.show(a.p.rig,-9,T+.24); [c.show(o,-9,T+.24) for o in a.p.parts.values()]
    o,_=ride(c,(MS[0]+.30,MS[1]),90,0.,rider=False,walk=0.,neck=lambda t:-4+6*math.sin(t*1.4),yaw=lambda t:curve([[1.4,0],[2.0,-28],[2.7,-28],[3.3,20]],t),jaw=lambda t:curve([[1.9,0],[2.2,13],[2.9,11],[3.2,0]],t),ear=lambda t:18 if t>2 else 0); c.show(o.rig,T+.24)
    props.poof(c,(MS[0]+.25,MS[1]-.1,1.0),T-.05,1.75,1,n=40,dur=1.8); R=random.Random(4)
    for i in range(9):   # his letters flutter down
        l=letter(); p=V((MS[0]+R.uniform(-.2,.4),MS[1]+R.uniform(-.3,.3),1.2)); u=V((R.uniform(-1,1.4),R.uniform(-1.5,.6),R.uniform(1.,2.2))); w=R.uniform(3,6)
        c.move(l,lambda t,p=p,u=u,w=w,i=i:Matrix.Translation((lambda x:V((p.x+u.x*(1-math.exp(-1.6*x)),p.y+u.y*(1-math.exp(-1.6*x)),max(.02,p.z+u.z*(1-math.exp(-2.4*x))/1.6-.62*x+.07*math.sin(w*x)))))(max(0,t-T)))@Matrix.Rotation(i+w*.6*min(2.4,max(0,t-T)),4,'Z')@Matrix.Rotation(math.pi/2+.7*math.sin(w*max(0,t-T))*(1 if t<T+2.6 else 0),4,'Y')); c.show(l,T+.06)
    c.light((-7.0,3.0,2.6),(-9.2,5.1,1.2),1.6,60); c.camera([[0,(-6.1,2.65,1.42)],[4,(-6.4,2.9,1.40)]],[[0,(-9.15,5.15,1.10)],[4,(-8.95,5.12,1.08)]],33,4,(-8.9,5.0,1.3),shake=[[T,0],[T+.05,.012],[T+.5,0]]); return DAWN
# =================================================================== into town
def s14(c):
    place.road(); o,r=ride(c,(0,-2.6),180,1.05,act=dict(look_yaw=[[0,0],[1.6,0],[2.6,28],[4.2,24]],look_pitch=[[0,2]])); at=c.oxat
    c.light((2.6,.5,2.6),(0,.4,1.7),1.6,40); c.camera(lambda t:at(t)+V((2.9-.12*t,3.35-.12*t,1.30)),lambda t:at(t)+V((-.10,.15,1.30)),30,4,lambda t:at(t)+V((0,-.1,1.9))); 
    return dict(DAY,sun=((.75,.30,.50),6.5,(1,.78,.52)))
def merchants(c,skip=(),**faces):
    out={}
    for k,y in STALLS.items():
        if k in skip: continue
        f=dict(face={'smile':.6,'ah':lambda t,y=y:.7*max(0,math.sin(t*12+y))*(math.sin(t*2+y)>0),'soften':.4},blinks=[.8+.2*y%1,2.6],look_yaw=[[0,-20]]); f.update(faces.get(k,{})); out[k]=c.actor(k,type='stand',**{'from':(SX-.72,y)},heading=90,**f)
    return out
def call(k,t0=0): 
    y=STALLS[k]; return lambda t:{'Right':dict(at=V((SX-.40,y-.36,1.52+.06*math.sin(t*7+y))),w=1,dir=(-.2,-.2,1),palm=(0,-1,.2),grip=.15,pole=(-.9,.2,-.5)),'Left':dict(at=V((SX-.38,y+.26,.86)),w=1,dir=(0,-1,-.1),palm=(0,0,-1),grip=.1)}
def s15(c):
    place.street(); o,r=ride(c,(.75,8.6),0,1.05); at=c.oxat; merchants(c); c.light((1.8,1.5,2.8),(.7,5.5,1.7),1.6,40); c.camera([[0,(1.75,-3.4,1.30)],[4.5,(1.65,-2.9,1.35)]],[[0,(-.35,6,1.65)],[4.5,(-.25,5,1.60)]],33,4,lambda t:at(t)+V((0,-.4,1.8))); return DAY
def s16(c):
    place.street(); merchants(c,fish=dict(hands=call('fish')),veg=dict(hands=call('veg')),pots=dict(hands=call('pots'))); c.light((-.2,-1.6,2.5),(SX-.6,0,1.4),2.2,300); c.camera([[0,(2.0,-.75,1.6)],[3,(1.7,-.35,1.55)]],[[0,(-3.5,-.05,1.30)],[3,(-3.5,.05,1.30)]],25,5.6,5.); return DAY
RP=(.75,.9)
def s17(c):
    place.street(); hs=[-128,-98,-62]; Ts=[.50,1.0,1.5]; sh=V((RP[0]-.14,RP[1]-.05,2.02))
    def hand(t):
        i=min(2,max(0,sum(t>x+.22 for x in Ts))); return throw_hand(sh,hs[i],t-Ts[i]+.45,.45)
    o,r=ride(c,RP,0,0.,walk=0.,act=dict(look_yaw=[[0,-60],[.6,-60],[.9,-48],[1.3,-48],[1.5,-34]],face={'stern':[[.1,0],[.35,1],[1.6,1],[1.9,0]],'smile':[[1.6,0],[2.0,.8]]},hands=lambda t:{'Right':dict(at=hand(t),w=1,dir=(-.9,-.6,.2),palm=(.3,0,-1),grip=.35),'Left':dict(at=V((RP[0]+.09,RP[1]-.30,1.62)),w=1,dir=(0,-1,-.35),palm=(-.4,0,-1),grip=.7)}),yaw=8)
    for i in range(3):
        n=props.nigiri(i+9); T=Ts[i]; q=throw_hand(sh,hs[i],.45,.45)+V((-.12,-.03,.02)); d=V((math.sin(math.radians(hs[i])),-math.cos(math.radians(hs[i])),0)); fly(c,n,lambda t,T=T,q=q,d=d:q+d*7.*max(0,t-T)+V((0,0,.2*max(0,t-T)-1.2*max(0,t-T)**2)),(3,2,9),T,1.25); c.show(n,T-.04)
    c.light((-1.0,-.9,2.8),(.7,.9,1.9),1.2,80); c.camera([[0,(-1.65,-1.55,1.85)],[2.2,(-1.45,-1.35,1.85)]],(.55,.75,1.90),42,3.2,(RP[0]-.05,RP[1]-.1,2.1)); return DAY
def changed(c,k):
    """what a merchant has become; returns its root"""
    y=STALLS[k]
    if k=='fish':
        o=sea.Octopus(); 
        for f,t in c.times(): o.pose(f,t,{1:.55+.35*math.sin(t*3),6:.75+.25*math.sin(t*2.6+1),0:.25,7:.15},look=4*math.sin(t*1.3))
        o.rig.location=(SX-.18,y,.74); o.rig.rotation_euler=(0,0,math.radians(90)); o.rig.scale=(.84,)*3; b=props.band((.20,.30,.55)); b.parent=o.rig; b.scale=(.205,.200,1.7); b.location=(0,.135,.72); b.rotation_euler=(.50,0,0); return o.rig
    if k=='veg':
        e=empty('yamroot',(SX-.62,y,.0)); a=props.yam(e); a.scale=(9.6,)*3; a.location=(0,0,.68); h=props.kasa(); h.parent=e; h.scale=(.135,.135,1.15); h.location=(.02,0,1.545); h.rotation_euler=(.05,.10,0)
        c.move(e,lambda t:Matrix.Translation((SX-.62,y,0))@Matrix.Rotation(.13*math.exp(-1.6*max(0,t-.8))*math.sin(9*max(0,t-.8)),4,'X')); return e
    e=empty('bucketroot'); b=put('wooden_bucket_01',(0,0,0),30,1.0,parent=e); h=props.roundcap(); h.parent=e; h.scale=(.105,.105,1.); h.location=(.10,.03,.385); h.rotation_euler=(0,.34,0)
    def m(t): u=max(0,t-.85); z=.784+(max(0,.75-4.9*max(0,u-.02)**2) if u<.41 else .07*math.exp(-5*(u-.41))*abs(math.sin(11*(u-.41)))); return Matrix.Translation((SX+.17,y-.02,z))@Matrix.Rotation(.30*math.exp(-2.6*max(0,u-.41))*math.sin(13*max(0,u-.41))*(u>.41),4,'Y')@Matrix.Rotation(.7*u if u<.41 else .287,4,'Z')
    c.move(e,m); return e
def swap(k,seed,oth):
    def fn(c):
        y=STALLS[k]; place.street(); T=.50; a=eat(c,k,(SX-.72,y),90,T,{'smile':[[0,.5],[.1,0]]},look_yaw=[[0,4]]); rest=merchants(c,skip=oth); m=mouth(a,T); n=props.nigiri(seed); st=m+V((2.6,.25,.22)); fly(c,n,lambda t:st.lerp(m-V((.05,0,0)),min(1,max(0,t/T))),(3,7,4),0,1.2); c.show(n,-9,T+.02)
        c.show(a.p.rig,-9,.82); r=changed(c,k); c.show(r,.82 if k!='pots' else .85); props.poof(c,(SX-.55,y,1.25),.66,.92,seed,n=36,dur=1.35)
        c.light((-.9,y-1.6,2.5),(SX-.5,y,1.4),1.3,170); c.camera([[0,(-.35,y-.95,1.62)],[2.6,(-.52,y-.80,1.60)]],[[0,(SX-.55,y,1.38)],[.9,(SX-.55,y,1.32)],[2.6,(SX-.50,y,1.28)]],36,3.5,(SX-.45,y,1.4),shake=[[.64,0],[.70,.010],[1.1,0]]); return DAY
    return fn
def pile(e,seed=1,wide=.62):
    """goods lashed into one tall load, base at the origin"""
    T_=lambda n,x,y,z,t=0,s=1,**k: put(n,(x,y,z),t,s,parent=e,**k); T_('wooden_crate_01',0,0,.0,0,.92); T_('wicker_basket_01',-.16,.0,.34,90,1.0); T_('wicker_basket_01',.19,.0,.34,90,1.); T_('wooden_bucket_02',.02,0,.47,0,.72); T_('ceramic_vase_01',-.15,.03,.70,0,1.); T_('antique_ceramic_vase_01',.15,-.02,.70,0,.95); T_('ceramic_vase_02',.0,.12,.70,0,.9); T_('brass_pot_01',.02,-.13,.70,0,.7); R=random.Random(seed)
    for n,cx,s in(('food_apple_01',-.16,1.),('yellow_onion',.19,1.2)):
        for k in range(12): T_(n,cx+R.uniform(-.09,.09),R.uniform(-.13,.13),.41+.03*(k//7),R.uniform(0,360),s)
    rp=mat('Rope',(.38,.27,.14),.9)
    for x in(-.24,.24): tube([(x,-.21,.0),(x,-.215,.33),(x*.8,-.24,.50),(x*.7,-.20,.72),(x*.7,.20,.72),(x*.8,.24,.50),(x,.215,.33),(x,.21,.0)],.009,rp,7,'rope',e)
    return e
def load(c,o,back=1.54):
    e=empty('oxload'); g=empty('lg'); g.parent=o.rig; g.rotation_mode='QUATERNION'; e.parent=g; pile(e); e.location=(0,.05,back+.015); e.rotation_euler=(0,0,0); bl=texmat('Blanket','rough_linen',.8,(.35,.09,.06),coord='Object'); V_=[]; n,m=20,10
    for i in range(n+1):
        for j in range(m+1): a=math.radians(-78+156*i/n); r=.47; V_.append((r*1.0*math.sin(a),-.42+.94*j/m,back-.50+.52*math.cos(a)+.005*math.sin(i*2+j)))
    b=mesh('blanket',V_,[(i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1) for i in range(n) for j in range(m)],bl,True,g); b.modifiers.new('s','SOLIDIFY').thickness=.012; follow(c,g,o,1); return e
def s21(c):
    place.street(); [changed(c,k) for k in STALLS]; ox_=(.35,1.35); o,_=ride(c,ox_,0,0.,rider=False,walk=0.,yaw=lambda t:curve([[0,0],[1,-24],[2.6,-24],[3.4,0]],t)); load(c,o); at=(-.62,1.25); q=lambda t:V(curve([[0,(-.40,1.25,1.12)],[.5,(-.40,1.25,1.12)],[1.4,(.02,1.40,2.02)],[1.9,(.12,1.40,2.02)]],t))
    a=c.actor('chef',type='stand',**{'from':at},heading=90,body=lambda t:dict(bend=curve([[0,10],[1.4,-6],[2.6,2]],t),Left=dict(at=(.16,-.08,.09)),Right=dict(at=(-.16,.08,.09))),look_yaw=[[0,0],[2.1,0],[2.7,-62]],look_pitch=[[0,12],[1.4,-14],[2.4,0]],blinks=[2.2],face=dict(SOFT,smile=[[2.0,.2],[2.8,.9]]),hands=lambda t:{s:dict(at=q(t)+V((-.03,g*.15,0)),w=curve([[2.0,1],[2.7,0]],t),dir=(-g*.35,-1,.35),palm=(-g,0,0),grip=.25) for s,g in(('Left',1),('Right',-1))})
    b=empty('last'); put('ceramic_vase_02',(0,0,-.15),0,1.05,parent=b); c.move(b,q); c.light((-1.6,-1.2,2.7),(-.4,1.3,1.5),1.5,50); c.camera([[0,(-.55,-3.3,1.55)],[4,(-.75,-3.0,1.55)]],[[0,(-.85,1.4,1.32)],[4,(-.95,1.4,1.30)]],29,4.5,(-.5,1.2,1.5)); return DAY
def s22(c):
    place.road(); a=c.actor('chef',type='walk',speed=1.02,step_time=.60,**{'from':(-.25,9.4)},heading=0,look_yaw=[[0,10],[2.5,-6]],look_pitch=[[0,2]],blinks=[1.2,3.6],face=dict(SOFT,smile=.65),body=lambda t:dict(bend=11,neck=-8),hands=lambda t:{s:dict(at=V((-.25+g*.15,a_y(t)-.19,1.22)),w=1,dir=(-g*.2,-.3,1),palm=(-g*.6,1,0),grip=.8,pole=(g*.7,.1,-.9)) for s,g in(('Left',1),('Right',-1))})
    e=empty('back'); pile(e,5); e.scale=(.86,)*3; e.rotation_euler=(math.radians(6),0,0); b=a.p.rig.data.bones['Spine2']; g=empty('bk'); g.rotation_mode='QUATERNION'; e.parent=g; z=a.p.ground
    e.location=(0,.36,z+.86); boxes([((x-.018,.13,z+.55),(x+.018,.17,z+1.62)) for x in(-.20,.20)]+[((-.22,.14,z+h),(.22,.17,z+h+.03)) for h in(.80,1.1,1.4)]+[((-.22,.14,z+.82),(.22,.56,z+.85))],mat('Frame',(.25,.16,.08),.7),'frame',.004,g); st=mat('Strap',(.30,.20,.10),.9)
    for s in(-1,1): tube([(s*.15,.15,z+1.42),(s*.15,.02,z+1.50),(s*.145,-.12,z+1.38),(s*.15,-.165,z+1.22),(s*.19,-.08,z+1.05),(s*.20,.14,z+.95)],.014,st,7,'strap',g)
    for f in c.fr:
        bpy.context.scene.frame_set(f); pb=a.p.rig.pose.bones['Spine1']; m=a.p.rig.matrix_world@pb.matrix@pb.bone.matrix_local.inverted(); l,q,_=m.decompose(); g.location=l; g.rotation_quaternion=q; g.keyframe_insert('location',frame=f); g.keyframe_insert('rotation_quaternion',frame=f)
    o,_=ride(c,(.45,12.4),0,1.02,rider=False,ph=.3,neck=-4); load(c,o); c.light((1.2,3.0,2.2),(-.2,7,1.3),1.4,40); c.camera(lambda t:(1.55,4.1-.95*t,.92),lambda t:(-.02,a_y(t)+.7,1.34),32,4,lambda t:(-.2,a_y(t)-.1,1.5)); return EVE
def a_y(t): return 9.4-1.02*t
SAY=[(.9,1.78),(2.18,4.34),(4.9,5.94)]
def s23(c):
    garden(c,8); at=(-.2,6.75); talk=lambda t:any(a<=t<b for a,b in SAY)
    a=c.actor('chef',type='stand',**{'from':at},heading=8,look_yaw=[[0,18],[.8,-4],[4.0,-4],[4.5,-8]],look_pitch=[[0,-4],[1,0]],blinks=[.6,3.1,5.6],body=lambda t:dict(bend=1.5*math.sin(t*1.5),Left=dict(at=(.12,-.03,.09),turn=8,pitch=0),Right=dict(at=(-.12,.03,.09),turn=-8)),face={'soften':.45,'smile':[[0,.3],[.8,.15],[3.9,.2],[6.2,.9]],'ah':lambda t:(.15+.75*abs(math.sin(t*9.3)*math.sin(t*4.1+1)))*talk(t),'ee':lambda t:.5*abs(math.sin(t*6.7))*talk(t)},
      hands=lambda t:{s:dict(at=V((at[0]+g*.05,at[1]+.13+.02*g,1.08)),w=0.,dir=(-g,0,0),palm=(0,1,0),grip=.3) for s,g in(('Left',1),('Right',-1))})
    o,_=ride(c,(2.0,8.0),-58,0.,rider=False,walk=0.,jaw=lambda t:5+4*math.sin(t*6),yaw=lambda t:curve([[0,-20],[2.4,-20],[3.2,6]],t),neck=-6); e=empty('home',(-1.5,7.35,.0),12); pile(e); c.light((-1.6,4.4,2.2),(-.2,6.7,1.45),1.1,30,(1,.80,.60)); c.camera([[0,(-.62,3.15,1.42)],[5.6,(-.38,4.10,1.50)],[7.2,(-.37,4.15,1.50)]],[[0,(.16,6.8,1.34)],[5.6,(.16,6.8,1.47)],[7.2,(.16,6.8,1.47)]],[[0,31],[5.6,47],[7.2,48]],4,(at[0],at[1]-.08,1.55)); return EVE
SHOTS=[dict(id=f'S{i+1:02d}',make=m,s=s,board=b,name=n,size=z,what=w) for i,(m,s,b,n,z,w) in enumerate([
 (s01,5.0,[1.5],'First light','Wide','Dawn. Fog lies on the pond and the house is asleep.'),
 (s02,5.0,[1.2,4.4],'He wakes','Medium','His eyes open. He sits up, calm, already smiling.'),
 (s03,5.0,[2.1],'The garden','Tracking','He walks the stone path past the lantern and the red maple.'),
 (s04,4.0,[2.0],'Fog on the water','Low wide','The morning fog rolls off the pond.'),
 (s05,4.0,[2.6],'He looks at the koi','Medium','He kneels at the edge and looks down fondly.'),
 (s06,3.5,[1.5],'The koi','His view','Red, white, gold and black, turning slowly under the water.'),
 (s07,3.5,[.6,2.3],'He takes one','Medium','A pause. One quick grab, a splash, a wriggling koi.'),
 (s08,3.2,[1.35],'The knife','Medium','He tosses it up. The blade flashes too fast to follow.'),
 (s09,2.6,[2.3],'Sushi','Close-up','Eight perfect pieces land on the board, one after another.'),
 (s10,3.6,[2.5],'The mailman','Medium','"Good morning! Mail for you!"'),
 (s11,2.0,[.9],'The flick','Medium','No answer. Just one piece of sushi, thrown hard.'),
 (s12,2.4,[.95],'Straight in','Close-up','It spins across the garden and into his open mouth.'),
 (s13,4.0,[1.12,2.5],'Poof','Wide','Smoke, falling letters, and an ox in a postman\'s cap.'),
 (s14,5.0,[2.2],'The ride','Tracking','He rides the ox to town between the rice fields.'),
 (s15,4.5,[3.0],'The market','Wide','They plod in under the lanterns.'),
 (s16,3.0,[1.2],'The merchants','Wide','Fish! Fruit! Fine pots! Three sellers call out to him.'),
 (s17,2.2,[1.02],'Three throws','Medium','One, two, three, without getting down.'),
 (swap('fish',9,('fish',)),2.6,[.3,2.25],'The fishmonger','Medium','Poof. An octopus.'),
 (swap('veg',10,('veg','fish')),2.6,[2.25],'The grocer','Medium','Poof. A yam.'),
 (swap('pots',11,('veg','pots','fish')),2.6,[2.25],'The potter','Medium','Poof. An old bucket.'),
 (s21,4.0,[1.7],'All their goods','Wide','He loads everything onto the ox. Nobody can object.'),
 (s22,5.0,[2.0],'The walk home','Tracking','Evening. He walks home under a mountain of goods.'),
 (s23,7.2,[3.0],'Sushi man','Medium','"Yes. A regular day in the life for me. Sushi man."')])]
