"""crab wife, teen and four-year-old with pearls, cap and bow, from the crab family film"""
from cast import *
import crab as cr_
from crab import Crab,mat_plain
def ball_(n,m,k=24):
    a=np.linspace(-math.pi/2,math.pi/2,k//2+1);pr=[(math.cos(q)+1e-5,math.sin(q)) for q in a];return new(n,[(r*math.cos(2*math.pi*i/k),r*math.sin(2*math.pi*i/k),z) for r,z in pr for i in range(k)],[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(pr)-1) for j in range(k)],m,True)
class Family:
    def __init__(s):
        s.MUM=Crab('mum',shell=(.50,.17,.12),belly=(.74,.52,.40),suit=(.46,.39,.34),stripe=(.72,.68,.60),stache=.22,eye=(.20,.32,.16));s.TEEN=Crab('teen',shell=(.46,.22,.08),belly=(.70,.52,.30),suit=(.20,.22,.20),stripe=(.55,.55,.50),stache=.42);s.KID=Crab('kid',shell=(.66,.26,.14),belly=(.84,.62,.46),suit=(.50,.36,.34),stripe=(.78,.74,.70),stache=.15,spines=False,eye=(.16,.26,.36));s.xt={}
        hair=noise_mat('chair',(.20,.16,.13),(.32,.27,.22),4,.6,.4);pm=mat_plain('pearl',(.78,.74,.68),.18,1);cm=noise_mat('capm',(.40,.29,.10),(.44,.33,.12),8,.8);bm=mat_plain('bow',(.52,.30,.28),.6);TL=lambda x,y,z:Matrix.Translation((x,y,z));SC=lambda a,b,c:Matrix.Diagonal((a,b,c,1))
        for z,r,h in((.05,.20,.15),(.235,.085,.075)):s.st(s.MUM,ball_('hr',hair),TL(0,.07,.93+z)@SC(r,r*.9,h))
        s.PRL=[ball_('prl',pm,12) for _ in range(23)];k=36;pr=[(.235*math.cos(q),.17*math.sin(q)) for q in np.linspace(0,1.55,10)];cap=new('cap',[(r*math.cos(a*2*math.pi/k),r*math.sin(a*2*math.pi/k),z) for r,z in pr for a in range(k)],[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(9) for j in range(k)],cm,True)
        s.st(s.TEEN,cap,TL(0,.05,.875)@Matrix.Rotation(.10,4,'X'));s.st(s.TEEN,box('brim',-.13,.13,.17,.40,-.006,.010,cm,.006),TL(0,.05,.885)@Matrix.Rotation(-.12,4,'X'));s.st(s.KID,ball_('kn',bm),TL(0,-.06,.97)@SC(.035,.03,.035))
        for g in(1,-1):s.st(s.KID,ball_('bw',bm),TL(g*.085,-.06,.985)@Matrix.Rotation(g*-.35,4,'Y')@SC(.075,.03,.052))
        s.show(False)
    def st(s,c,o,M):s.xt.setdefault(c.name,[]).append((o,M))
    def show(s,on=True):
        for c in(s.MUM,s.TEEN,s.KID):
            c.show(on)
            for o,_ in s.xt[c.name]:o.hide_render=not on
        for o in s.PRL:o.hide_render=not on
    def pose(s,c,x,y,sz,**k):
        """sizes at the table were MUM 1.05, TEEN .86, KID .56"""
        c.show(True);c.pose(x,y,s=sz,**k);M=Matrix(c.mat().tolist())
        for o,L in s.xt[c.name]:o.matrix_world=M@L;o.hide_render=False
        if c is s.MUM:
            q=lambda a,b,u:(lambda v:v*v*(3-2*v))(min(1,max(0,(u-a)/(b-a))))
            for i,o in enumerate(s.PRL):a=-math.pi/2+(i-11)*.088;f=max(0,-math.sin(a));z=.600-.105*q(.35,.95,f)+.028-.034*math.cos((i-11)/11*1.2);p=c.body_pt((.500*math.cos(a)*1.02,-.415*abs(math.sin(a))-.022,z));o.matrix_world=Matrix.Translation([float(v) for v in p])@Matrix.Scale(.021*sz,4);o.hide_render=False
