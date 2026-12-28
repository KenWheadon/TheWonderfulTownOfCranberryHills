# exec'd after g4base: the crab family and their kitchen, from the tracksuit crab film (needs g4base names)
_src=open('~/w/gummy_hoard_sets.py').read().split('# ================= back room')[0].split('\n',2)[2]
_lathe,_ball,_lamp,_box=lathe,ball,lamp,box
exec(_src)
WK=SC.world if SC.world else None
GUM=Gummies(vox=.075)
for m_ in GUM.mats.values():
    I=m_.node_tree.nodes['Principled BSDF'].inputs;I['Subsurface Weight'].default_value=0;I['Transmission Weight'].default_value=0;I['Emission Strength'].default_value=.16
MUM=Crab('mum',shell=(.50,.17,.12),belly=(.74,.52,.40),suit=(.46,.39,.34),stripe=(.72,.68,.60),stache=.22,eye=(.20,.32,.16))
TEEN=Crab('teen',shell=(.46,.22,.08),belly=(.70,.52,.30),suit=(.20,.22,.20),stripe=(.55,.55,.50),stache=.42);KID=Crab('kid',shell=(.66,.26,.14),belly=(.84,.62,.46),suit=(.50,.36,.34),stripe=(.78,.74,.70),stache=.15,spines=False,eye=(.16,.26,.36))
FAM=[MUM,TEEN,KID];XT={}
def stick(c,o,M):XT.setdefault(c.name,[]).append((o,M));return o
hair=noisy('hair',(.20,.16,.13),(.32,.27,.22),4,.6,(1,1,14),.5);pm=P('pearl',(.78,.74,.68),rough=.18,coat=1);cm=noisy('capm',(.40,.29,.10),(.44,.33,.12),8,.8);bm=P('bow',(.52,.30,.28),rough=.6)
for z,r,h_ in((.05,.20,.15),(.235,.085,.075)):stick(MUM,ball('hr',hair,1),TL(0,.07,.93+z)@SCL(r,r*.9,h_))
PRL=[ball('prl',pm,1,k=12) for _ in range(23)]
stick(TEEN,lathe('cap',[(.235*math.cos(q),.17*math.sin(q)) for q in np.linspace(0,1.55,10)],cm),TL(0,.05,.875)@Matrix.Rotation(.10,4,'X'))
stick(TEEN,box('brim',-.13,.13,.17,.40,-.006,.010,cm,.006),TL(0,.05,.885)@Matrix.Rotation(-.12,4,'X'))
stick(KID,ball('kn',bm,1),TL(0,-.06,.97)@SCL(.035,.03,.035))
for g in(1,-1):stick(KID,ball('bw',bm,1),TL(g*.085,-.06,.985)@Matrix.Rotation(g*-.35,4,'Y')@SCL(.075,.03,.052))
def after(c):
    M=Matrix(c.mat().tolist())
    for o,L in XT.get(c.name,[]):o.matrix_world=M@L;o.hide_render=False
    if c is MUM:
        for i,o in enumerate(PRL):
            a=-math.pi/2+(i-11)*.088;f=max(0,-math.sin(a));z=.600-.105*float(ss(.35,.95,np.clip(f,0,1)))+.028-.034*math.cos((i-11)/11*1.2);p=c.body_pt((.500*math.cos(a)*1.02,-.415*abs(math.sin(a))-.022,z));o.matrix_world=TL(*p)@Matrix.Scale(.021*c._s,4);o.hide_render=False
def P_(c,x,y,s,**k):c._s=s;c.show(True);c.pose(x,y,s=s,**k);after(c)
def bl(t,seed=0,every=3.3):u=(t+seed)%every;return max(0,1-abs(u-.1)/.1) if u<.22 else 0
def nofam():
    for c in FAM:
        c.show(False)
        for o,_ in XT.get(c.name,[]):o.hide_render=True
    hide(PRL)
def csay(t,k,off):
    """mouth amount for a crab from a line, as in the tracksuit crab film"""
    i=(t-off)*FPS;T=lip.TR[k]
    if not 0<=i<len(T)-1:return 0.
    f=T[int(i)];return min(.40,(f['jawOpen']/.22*.42+.28*f.get('aa_02',0)+.18*f.get('ow_08',0))*.62)
def cu(c,yaw,dist,up,lens,aim=(0,0,0),t=0,fs=3.2):
    f=(Vector(c.eye_w[0])+Vector(c.eye_w[1]))/2*.45+Vector(c.mouth_world())*.55;a=math.radians(yaw);cam(f+Vector((math.sin(a)*dist,-math.cos(a)*dist,up)),f+Vector(aim),lens,focus=(Vector(c.eye_w[0])+Vector(c.eye_w[1]))/2,fs=fs,t=t)
WKI=bpy.data.worlds.new('wk');WKI.use_nodes=True;WKI.node_tree.nodes['Background'].inputs[0].default_value=(.55,.55,.62,1);WKI.node_tree.nodes['Background'].inputs[1].default_value=.30
