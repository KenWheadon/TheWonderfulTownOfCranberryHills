"""triangle.py : Cheeto Clown after he has got in shape. The face, hands and shoes are his own; the rest of him is a prism in the same suit, with his wig squashed into the tip.
clown(): h.TIP is the part the goat bites off (its own object, so that it can go); under it he is Cheeto all the way through."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, noise as N_
import oldcast as OC, base, opinion as O
from base import mat, mesh, link
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos
CR=.47; HW=.92; ZB,ZA,ZC=.13,1.76,1.385; HS=1.62; YC=.055; DP=.135; WIG=1.30      # how far he crouches, half the base, base, apex, bite, head, middle, depth, wig from here up (from the floor)
def half(z):
    """half the width at a height, with round corners"""
    w=HW*(ZA-z)/(ZA-ZB); r=.075
    if z<ZB+r: w-=r*(1-math.sqrt(max(0,1-((ZB+r-z)/r)**2)))*1.2
    if z>ZA-.10: w=min(w,.092*math.sqrt(max(0,1-((z-(ZA-.13))/.10)**2))) if z<ZA-.03 else 0
    return max(w,.0008)
def sect(z,a,grow=0.):
    w=half(z)+grow; d=min(DP,DP*(.35+w/.25))+grow; c,s=cos(a),sin(a); return V((w*math.copysign(abs(c)**.62,c),YC+d*math.copysign(abs(s)**.80,s),z))
def skin(zs,n=72):
    P=[];[P.append(sect(z,2*pi*j/n)) for z in zs for j in range(n)]; return P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(zs)-1) for j in range(n)]
def curls(P,D,seed,name,size=1.25,T=14):
    r=random.Random(seed); Q=[];F=[];SD=4
    for p,d in zip(P,D):
        ax=(d*.35+V((r.gauss(0,.6),r.gauss(0,.6),r.gauss(0,.6)))).normalized(); u=ax.orthogonal().normalized(); v=ax.cross(u); L=r.uniform(.035,.055)*size; R=r.uniform(.010,.015)*size; ph=r.uniform(0,6.28); tw=r.uniform(1.8,2.6); th=r.uniform(.0040,.0054)*size; b=len(Q); pts=[p+d*r.uniform(-.004,.016)+ax*(L*(k/(T-1)-.5))+(u*cos(ph+tw*6.283*k/(T-1))+v*sin(ph+tw*6.283*k/(T-1)))*R*(.7+.5*sin(3.14*k/(T-1))) for k in range(T)]
        for k,q in enumerate(pts):
            tg=(pts[min(k+1,T-1)]-pts[max(k-1,0)]).normalized(); e=tg.orthogonal().normalized() if k==0 else (e-tg*e.dot(tg)).normalized(); f=tg.cross(e); w=th*(.35+.65*sin(3.14*(k+.6)/(T+.2))); Q+=[tuple(q+(e*cos(6.283*j/SD)+f*sin(6.283*j/SD))*w) for j in range(SD)]
        F+=[(b+k*SD+j,b+k*SD+(j+1)%SD,b+(k+1)*SD+(j+1)%SD,b+(k+1)*SD+j) for k in range(T-1) for j in range(SD)]
    return mesh(name,Q,F,bpy.data.materials.get('wig') or mat('wig',(.02,.36,.42),.42,Sheen_Weight=.4),True)
def crumb():
    m=bpy.data.materials.get('Crumb')
    if m: return m
    m=mat('Crumb',(.92,.33,.015),.85); t=m.node_tree; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=55; n.inputs['Detail'].default_value=2; g=t.nodes.new('ShaderNodeNewGeometry'); t.links.new(g.outputs['Position'],n.inputs[0]); r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.60,.13,.003,1); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].color=(1.,.45,.03,1); r.color_ramp.elements[1].position=.62; t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); b=t.nodes.new('ShaderNodeBump'); b.inputs['Distance'].default_value=.012; t.links.new(n.outputs[0],b.inputs['Height']); t.links.new(b.outputs[0],t.nodes['Principled BSDF'].inputs['Normal']); return m
def tipmesh(parent=None):
    """the piece that goes: wig all over, Cheeto where it broke"""
    zs=[ZC+(ZA-ZC)*i/14 for i in range(15)]; P,F=skin(zs,40); m=mat('WigUnder',(.012,.20,.24),.9); q=mesh('tip',P,F+[tuple(range(40))[::-1]],m,True); q.data.materials.append(crumb()); q.data.polygons[-1].material_index=1; r=random.Random(3); C=[];D=[]
    for i in range(420): z=ZC+.012+(ZA-ZC-.012)*(1-math.sqrt(r.random())); a=r.uniform(0,2*pi); p=sect(z,a); C.append(p); D.append(V((p.x*.6,p.y-YC,.2)).normalized())
    return q,curls(C,D,4,'tipcurls')
def clown():
    h=OC.clown(); g=h.ground+CR; B=h.rig.data.bones; hb=B['Head'].head_local
    for n in list(h.parts):
        if n in('outfit','wig','ruff') or n[:3]=='pom': o=h.parts.pop(n); bpy.data.objects.remove(o,do_unlink=True)
    b=h.parts['body']; me=b.data; co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); keep=(co[:,2]>B['Neck'].head_local.z+.02)&(co[:,1]<hb.y+.02)
    for S in('Left','Right'): p=np.array(B[S+'Hand'].head_local); q=np.array(B[S+'HandMiddle1'].head_local); d=(q-p)/np.linalg.norm(q-p); keep|=((co-p)@d>-.045)&(np.linalg.norm(co-(p+q)/2,axis=1)<.26)
    vg=b.vertex_groups.new(name='keep'); vg.add([int(i) for i in np.where(keep)[0]],1,'REPLACE'); m=b.modifiers.new('Keep','MASK'); m.vertex_group='keep'; bpy.context.view_layer.objects.active=b; b.modifiers.move(len(b.modifiers)-1,0)
    h.rig.pose.bones['Head'].scale=(HS,)*3
    up=lambda o:([setattr(v,'co',v.co+V((0,0,g))) for v in o.data.vertices],o)[1]
    zs=[ZB+.075*(1-cos(pi/2*i/6)) for i in range(7)]+list(np.linspace(ZB+.10,ZC,26)); P,F=skin(zs); n=72; suit=OC.suit_material(); wu=mat('WigUnder',(.012,.20,.24),.9); o=mesh('prism',P,F+[tuple(range(n))[::-1]],suit,True); o.data.materials.append(wu); at=o.data.attributes.new('rest','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',np.array(P,np.float32).ravel()); [setattr(f,'material_index',1) for f in o.data.polygons if f.center.z>WIG and len(f.vertices)==4]; h.weld('prism',up(o),'Hips')
    # where the goat will stop: bumpy, orange
    P=[(0,YC,ZC-.004)];k=9
    for i in range(1,k+1):
        for j in range(n): q=sect(ZC,2*pi*j/n); u=i/k; p=V((q.x*u,YC+(q.y-YC)*u,ZC)); p.z+=.016*N_.noise(p*30)-.012*(1-u)+.006*abs(sin(p.x*26)); P.append(p)
    o=mesh('cutface',P,[(0,1+j,1+(j+1)%n) for j in range(n)]+[(1+(i-1)*n+j,1+i*n+j,1+i*n+(j+1)%n,1+(i-1)*n+(j+1)%n) for i in range(1,k) for j in range(n)],crumb(),True); h.weld('cutface',up(o),'Hips')
    q,c=tipmesh(); h.weld('tip',up(q),'Hips'); h.weld('tipcurls',up(c),'Hips'); h.TIP=[q,c]
    # the wig between the brow and the bite, and down both sides of the face
    r=random.Random(9); C=[];D=[]
    while len(C)<330:
        z=r.uniform(1.06,ZC-.006); a=r.uniform(0,2*pi); p=sect(z,a)
        if z<WIG and not(abs(p.x)>half(z)*.80 and z>1.10): continue
        if p.y<YC and z<WIG+.03 and abs(p.x)<.15: continue
        C.append(p); D.append(V((p.x*.6,p.y-YC,.1)).normalized())
    h.weld('sidecurls',up(curls(C,D,5,'sidecurls')),'Hips')
    # a fringe round the face
    e=h.K['eye']; c0=V((0,hb.y,e[2]-.022)); C=[];D=[]
    for i in range(210):
        a=r.uniform(-.42,pi+.42); q=r.uniform(0,1); x=cos(a)*(.088+.030*q); z=sin(a)*(.098+.030*q)*(1.12 if sin(a)>0 else 1); C.append(c0+V((x,-.036-.026*(1-q)-.030*max(0,sin(a)),z))); D.append(V((cos(a)*.7,-.8,sin(a)*.7)).normalized())
    h.weld('fringe',curls(C,D,6,'fringe',.85),'Head')
    # ruff: three pleated bands round the whole of him
    w=bpy.data.materials.get('Ruff') or mat('Ruff',(.88,.87,.83),.8); P=[];F=[];n=520
    for l in range(3):
        b0=len(P); z0=.985-.012*l
        for j in range(n):
            a=2*pi*j/n; p=sect(z0,a); o_=V((p.x*.35/half(z0),(p.y-YC)/DP,0)); o_=o_.normalized() if o_.length>1e-6 else o_
            for i in range(5): u=i/4; P.append(p*1.+o_*(.008+.085*u*(1-.1*l))+V((0,0,.016*sin(j*2*pi/n*58+l*2.1)*u**.8-.030*u*u)))
        F+=[(b0+j*5+i,b0+((j+1)%n)*5+i,b0+((j+1)%n)*5+i+1,b0+j*5+i+1) for j in range(n) for i in range(4)]
    h.weld('ruff3',up(mesh('ruff3',P,F,w,True)),'Hips'); pm=bpy.data.materials.get('Pom') or mat('Pom',(.03,.30,.36),.85,Sheen_Weight=.8)
    for k_,z in enumerate((.80,.54,.28)): h.weld(f'pom{k_}',OC.sphere((0,YC-DP-.022,z+g),.046,pm,'pom',noise=.55,seed=k_),'Hips')
    for S in('Left','Right'):          # a cuff behind each hand
        p=V(B[S+'Hand'].head_local); d=(p-V(B[S+'ForeArm'].head_local)).normalized(); u=d.orthogonal().normalized(); v=d.cross(u); P=[];F=[];n=48
        for i in range(4):
            t=i/3
            for j in range(n): a=2*pi*j/n; q=.030+.034*t+.006*sin(a*9)*t; P.append(p+d*(-.050+.030*t)+(u*cos(a)+v*sin(a))*q)
        F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(3) for j in range(n)]; h.weld('cuff'+S,mesh('cuff',P,F,w,True),S+'Hand')
    h.TALL=1.; return h
def crouch(sway=lambda t:0.,bob=lambda t:0.,feet=.10):
    """dance= : his legs are in there somewhere"""
    return lambda t:dict(hip=(0,0,-CR+bob(t)),pelvis=(0,sway(t),0),chest=(0,sway(t),0),knee=.9,feet=dict(Left=(feet,.10,0,14),Right=(feet,.10,0,14)))
def bitten(t0,who='t'):
    def go(R):
        for f in R.fr: [R.hide(o,R.T(f)<t0,f) for o in R.A[who].p.TIP]
    return go
def carried(M,t0,size=1.):
    """the tip, in the mouth of whoever took it. M(t,R): where its middle is"""
    def go(R):
        e=base.empty('tipc'); e.rotation_mode='QUATERNION'; q,c=tipmesh(); 
        for o in(q,c): o.parent=e; o.location=(0,-YC,-(ZC+ZA)/2+.06)
        for f in R.fr: t=R.T(f); R.key(e,M(t,R),f,size); [R.hide(o,t>=t0,f) for o in(q,c)]
    return go
