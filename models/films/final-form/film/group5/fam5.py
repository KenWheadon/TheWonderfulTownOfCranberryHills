"""the crab family in this framework: FAM(name).p(x,y,yaw,...) sizes in metres. Names live in the namespace CFN so nothing collides"""
CFN={'__name__':'cfn'};_q=open('~/w/cfroom.py').read();exec(_q[:_q.index('# ================= back room')].replace("SC.collection.objects.link","SC.collection.objects.link"),CFN)
exec('''
MUM=Crab('mum',shell=(.50,.17,.12),belly=(.74,.52,.40),suit=(.46,.39,.34),stripe=(.72,.68,.60),stache=.22,eye=(.20,.32,.16))
TEEN=Crab('teen',shell=(.46,.22,.08),belly=(.70,.52,.30),suit=(.20,.22,.20),stripe=(.55,.55,.50),stache=.42);KID=Crab('kid',shell=(.66,.26,.14),belly=(.84,.62,.46),suit=(.50,.36,.34),stripe=(.78,.74,.70),stache=.15,spines=False,eye=(.16,.26,.36))
CAST=dict(mum=MUM,teen=TEEN,kid=KID);XT={};n0_=set(bpy.data.objects)
def stick(c,o,M):XT.setdefault(c.name,[]).append((o,M));return o
hair=noisy('hair',(.20,.16,.13),(.32,.27,.22),4,.6,(1,1,14),.5);pm=P('pearl',(.78,.74,.68),rough=.18,coat=1);cm=noisy('capm',(.40,.29,.10),(.44,.33,.12),8,.8);bm=P('bow',(.52,.30,.28),rough=.6);bpk=P('bpk',(.10,.30,.34),rough=.7)
TL=lambda x,y,z:Matrix.Translation((x,y,z));SCL=lambda a,b,c:Matrix.Diagonal((a,b,c,1))
for z,r,h_ in((.05,.20,.15),(.235,.085,.075)):stick(MUM,ball('hr',hair,1),TL(0,.07,.93+z)@SCL(r,r*.9,h_))
PRL=[ball('prl',pm,1,k=12) for _ in range(23)]
cap=lathe('cap',[(.235*math.cos(q),.17*math.sin(q)) for q in np.linspace(0,1.55,10)],cm);stick(TEEN,cap,TL(0,.05,.875)@Matrix.Rotation(.10,4,'X'));stick(TEEN,box('brim',-.13,.13,.17,.40,-.006,.010,cm,.006),TL(0,.05,.885)@Matrix.Rotation(-.12,4,'X'))
stick(KID,ball('kn',bm,1),TL(0,-.06,.97)@SCL(.035,.03,.035))
for g in(1,-1):stick(KID,ball('bw',bm,1),TL(g*.085,-.06,.985)@Matrix.Rotation(g*-.35,4,'Y')@SCL(.075,.03,.052))
stick(KID,ball('bpk',bpk,1),TL(0,.46,.60)@SCL(.22,.13,.24))
def after(c):
    M=Matrix(c.mat().tolist())
    for o,L in XT.get(c.name,[]):o.matrix_world=M@L;o.hide_render=False
    if c is MUM:
        for i,o in enumerate(PRL):
            a=-math.pi/2+(i-11)*.088;f=max(0,-math.sin(a));z=.600-.105*float(ss(.35,.95,np.clip(f,0,1)))+.028-.034*math.cos((i-11)/11*1.2);p=c.body_pt((.500*math.cos(a)*1.02,-.415*abs(math.sin(a))-.022,z));o.matrix_world=TL(*p)@Matrix.Scale(.021*c._s,4);o.hide_render=False
def crab_(c,x,y,s,**k):c._s=s;c.show(True);c.pose(x,y,s=s,**k);after(c)
def hide_():
    for c in CAST.values():
        c.show(False)
        for o,_ in XT.get(c.name,[]):o.hide_render=True
    for o in PRL:o.hide_render=True
''',CFN)
MUM,TEEN,KID,crab_,nofam=[CFN[k] for k in('MUM','TEEN','KID','crab_','hide_')]
def ctalk(k,t,off):
    """mouth amount for the crab mouths, 0 to .36"""
    T_=lip.TR[k];i=(t-off)*FPS
    if not 0<=i<len(T_)-1:return 0.
    f=T_[int(i)];return min(.40,f['jawOpen']/.22*.20+.18*f.get('aa_02',0)+.12*f.get('ow_08',0))
class Lint5:
    """the kit's real gummy bear, placed by matrix, feet at the origin"""
    def __init__(s):s.l=bear.Lint();s.l.show(False)
    def at(s,M,size=.024):
        s.l.show(M is not None)
        if M is not None:s.l.size=size;s.l.at((0,0,0),M=M)
LINT=Lint5()
