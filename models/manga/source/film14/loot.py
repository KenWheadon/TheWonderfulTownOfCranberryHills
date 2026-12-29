"""loot.py : the things in SHELL GAME: the red bullets, the frogs' own gun, their permit, the button, the chip, forks and napkins, the bread."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
from people import mat,prim,link
import base,props as K
from base import lathe,tube
pi=math.pi; Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(math.radians(a),4,x)
def join(L,n): bpy.context.view_layer.update(); return K.join(L,n)
def bullet(k=1.,at=(0,0,0),M=None):
    """stands on z=0, nose up, 6 cm at k=1: large, so that it reads. Red, the only red thing the frogs own"""
    br=mat('RedBrass',(.60,.03,.02),.3); ld=mat('RedLead',(.80,.10,.06),.35)
    o=join([lathe([(0,0),(.0125,0),(.0125,.003),(.0108,.0045),(.0108,.006),(.0120,.0075),(.0120,.036),(0,.036)],br,40),lathe([(.0112,.036),(.0110,.042),(.0092,.051),(.0055,.057),(0,.0595)],ld,40,cap=False)],'bagbullet'); o.matrix_world=(M or Tr(at))@Matrix.Scale(k,4); return o
def blackgun():
    """their revolver: the same maker, but black, and with a short barrel"""
    import shrimp as S; g=S.revolver(); b=mat('FrogGun',(.012,.012,.014),.25,Coat_Weight=.6); w=mat('FrogGrip',(.70,.68,.62),.4)
    for i,m in enumerate(g.data.materials):
        if m.name.startswith('Nickel'): g.data.materials[i]=b
        if m.name.startswith('GripWood'): g.data.materials[i]=w
    g.name='gunblack'; return g
def button(M,k=1.):
    bl=mat('CoatButton',(.09,.045,.02),.3,Coat_Weight=.6); bk=mat('BtnHole',(.01,.008,.006),.8)
    o=join([lathe([(.0,.0025),(.009,.0025),(.0105,.0045),(.0135,.0045),(.0145,.002),(.0135,0),(0,0)],bl,32)]+[prim('cyl',V((x*.0032,y*.0032,.0027)),(.0026,.0026,.0008),bk,bevel=0,seg=12) for x in(-1,1) for y in(-1,1)],'badgebutton'); o.matrix_world=M@Matrix.Scale(k,4); return o
def chip(M,k=1.):
    r=mat('ChipRed',(.55,.02,.02),.4); w=mat('ChipWhite',(.85,.83,.78),.5); L=[prim('cyl',V((0,0,0)),(.045,.045,.0075),r,bevel=.0015,seg=36),prim('cyl',V((0,0,0)),(.026,.026,.0082),w,bevel=.0008,seg=30)]
    for i in range(6): a=pi/3*i; L.append(prim('box',V((.0195*math.cos(a),.0195*math.sin(a),0)),(.0075,.008,.0080),w,(0,0,a),.0005))
    o=join(L,'badgechip'); o.matrix_world=M@Matrix.Scale(k,4); return o
def fork(M,k=1.):
    """tines up +Z, held at the origin"""
    s=mat('SteelFork',(.8,.8,.8),.3,.6); L=[tube([(0,0,-.09),(0,0,.05)],[.0042,.003],s,8),tube([(0,0,.05),(0,-.002,.065)],[.003,.007],s,8)]
    for x in(-.0105,-.0035,.0035,.0105): L.append(tube([(x*.5,-.002,.062),(x,-.004,.078),(x,-.002,.115)],[.002,.0021,.0012],s,6))
    o=join(L,'forkprop'); o.matrix_world=M@Matrix.Scale(k,4); return o
def napkin(h):
    """a white cloth tucked into the collar"""
    w=mat('Napkin',(.90,.89,.86),.9); b=h.rig.data.bones['Spine2'].head_local; P=[];F=[];n=14
    for i in range(n+1):
        for j in range(n+1):
            u=j/n*2-1; v=i/n; x=u*(.075+.15*v); z=b.z+.205-.36*v+.03*abs(u)*(1-v); P.append((x,b.y-.205-.055*math.sin(min(1,v*1.4)*pi/2)+.10*u*u+.006*math.sin(u*13)*v,z))
    F=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(n) for j in range(n)]; me=bpy.data.meshes.new('napkin'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(w); o=link(bpy.data.objects.new('napkin',me)); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.005; h.rigid('Spine2',[o],'napkin')
def slice_(M,k=1.,crust=0):
    """a slice of bread standing on its edge, or only the end crust of it"""
    c=mat('CrustS',(.42,.20,.06),.7); w=mat('Crumb',(.92,.86,.72),.9); P=[]
    for i in range(40): a=2*pi*i/40; r=1/(abs(math.cos(a))**4+abs(math.sin(a))**4)**.25; P.append((.052*r*math.cos(a)*(1.1 if math.sin(a)>.2 else 1),.055*r*math.sin(a)))
    def sl(s,d,m): me=bpy.data.meshes.new('s'); n=len(P); me.from_pydata([(x*s,y0,z*s) for y0 in(-d,d) for x,z in P],[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]); me.materials.append(m); return link(bpy.data.objects.new('s',me))
    o=join([sl(1.,.007,c)]+([] if crust else [sl(.90,.0076,w)]),'badgeslice'); o.matrix_world=M@Matrix.Scale(k,4); return o
def permit(M,w=.24):
    """PERMIT TO CARRY one (1) gun"""
    import noise as NO
    def dr(im,d,f):
        q=(28,28,34); r=(176,22,22); t=lambda y,s,z,c=q,wt='ExtraBold':d.text((800,y),s,font=f(z,wt),fill=c,anchor='mm')
        d.rectangle((36,36,1564,1064),outline=q,width=12); d.rectangle((66,66,1534,1034),outline=q,width=4); t(190,'GUN PERMIT',190); d.line((140,320,1460,320),fill=q,width=7); t(420,'This lets the',72,q,'MediumItalic'); t(535,'YAKUZA FROGS',130); t(660,'carry one (1) gun.',84,q,'MediumItalic'); d.line((140,745,1460,745),fill=q,width=7)
        t(830,'VALID UNTIL',72,q,'Bold'); t(950,'TUESDAY',150,r)
    m=NO.page('permit',1600,1100,dr); o=NO.sheetobj(m,w,w*1100/1600); o.name='badgepermit'; o.matrix_world=M; return o
def roll(M,L=.10,r=.012):
    """the permit, rolled up"""
    w=mat('Napkin',(.90,.89,.86),.9); P=[];F=[];n=60
    for i in range(n+1): a=i/n*4.6*pi; q=r*(.35+.65*i/n); P+=[(q*math.cos(a),0,q*math.sin(a)),(q*math.cos(a),L,q*math.sin(a))]
    F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]; me=bpy.data.meshes.new('roll'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(w); o=link(bpy.data.objects.new('badgeroll',me)); o.modifiers.new('t','SOLIDIFY').thickness=.0008; o.matrix_world=M; return o
def pile(at,R=.44,H=.34,n=520,meat=5,seed=3,floor=0.,rad=.0058): import spag; return spag.Spag(None,at,-9,R=R,H=H,n=n,rad=rad,meat=meat,seed=seed,still=True,floor=floor)
def cap(at,tilt=(0,0,0),col=(.016,.026,.075),k=1.):
    """a policeman's cap without its policeman"""
    c=mat('CapLoose',col,.7); b=mat('CapBandL',(.02,.02,.025),.3); g=mat('BadgeGold',(.95,.66,.20),.22,1.)
    o=join([lathe([(.0,.085),(.09,.083),(.128,.070),(.132,.058),(.108,.034),(.100,.030)],c,40,cap=False),lathe([(.100,.030),(.099,0),(.094,0)],b,40,cap=False),prim('box',V((0,-.115,-.004)),(.15,.075,.005),b,(.35,0,0),.002),prim('cyl',V((0,-.122,.052)),(.036,.042,.008),g,(pi/2-.25,0,0),.002,8)],'badgecap')
    o.matrix_world=Tr(at)@R_(tilt[2],'Z')@R_(tilt[0],'X')@R_(tilt[1],'Y')@Matrix.Scale(k,4); return o
def hat(at,tilt=(0,0,0),k=1.):
    """his fedora, on its own"""
    import shrimp as S; o=S.fedora((0,0,0)); o.name='badgehat'; o.matrix_world=Tr(at)@R_(tilt[2],'Z')@R_(tilt[0],'X')@R_(tilt[1],'Y')@Matrix.Scale(k,4); return o
def shades(at,tilt=(0,0,0),k=1.):
    blk=mat('Shades',(.004,.004,.005),.06,Coat_Weight=1.); L=[prim('cyl',V((x*.095,0,0)),(.095,.078,.007),blk,(pi/2,0,x*.25),.002,32) for x in(-1,1)]+[prim('box',V((0,0,.012)),(.12,.008,.010),blk,bevel=.002)]+[prim('box',V((x*.145,.075,.0)),(.006,.15,.009),blk,(0,0,x*.05),.001) for x in(-1,1)]
    o=join(L,'badgeshades'); o.matrix_world=Tr(at)@R_(tilt[2],'Z')@R_(tilt[0],'X')@R_(tilt[1],'Y')@Matrix.Scale(k,4); return o
