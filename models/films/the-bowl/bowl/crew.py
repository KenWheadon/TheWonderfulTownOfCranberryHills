"""The people who are new to this film: six fixed FBI agents and the fans in the stands. MakeHuman CC0 data."""
import bpy, math, os, numpy as np
from mathutils import Vector, Matrix
import people as Q, cast as K, folk as FK
from people import prim, mat, shape, cloth, fabric, skull, link
HERE=os.path.dirname(os.path.abspath(__file__))
def expr(eth):
    return {k:{a:b for a,b in v.items() if os.path.exists(f'{HERE}/mpfb/targets/expression/units/{eth}/{a}.target.gz')} for k,v in FK.EXPR.items()}
def word(s,at,size,rot,m,ext=.0012):
    c=bpy.data.curves.new('n','FONT'); c.body=s; c.size=size; c.extrude=ext; c.align_x='CENTER'; c.align_y='CENTER'; c.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Bold.otf',check_existing=True); c.materials.append(m); o=link(bpy.data.objects.new('n',c)); o.matrix_world=Matrix.Translation(at)@rot; bpy.context.view_layer.update(); return o
#        ethnicity, skin, eyes, brows, hair, age, weight
AGENTS={1:('caucasian','skin_young_caucasian_male.jpg','eyes_blue.png','eyebrow002','hair_short01',0,'average'),2:('african','skin_young_african_male.jpg','eyes_darkbrown.png','eyebrow001','hair_short03',0,'average'),3:('asian','skin_young_asian_male.jpg','eyes_brown.png','eyebrow003','hair_short02',0,'average'),
 4:('caucasian','skin_young_caucasian_male2.jpg','eyes_grey.png','eyebrow004','hair_short04',.2,'max'),5:('african','skin_middleage_african_male.jpg','eyes_brown.png','eyebrow006',None,.4,'max'),6:('caucasian','skin_middleage_caucasian_male.jpg','eyes_lightblue.png','eyebrow011','hair_short02',.6,'average')}
def shades(s):
    ey=np.empty(len(s.parts['eyes'].data.vertices)*3); s.parts['eyes'].data.vertices.foreach_get('co',ey); ey=ey.reshape(-1,3); q=ey[ey[:,0]>0]; e=(q.max(0)+q.min(0))/2; y=q[:,1].min()-.012
    blk=mat('Shades',(.004,.004,.005),.06,Coat_Weight=1.); L=[prim('box',Vector((sx*e[0]*1.08,y+.004,e[2]-.003)),(.052,.005,.038),blk,(0,0,sx*.22),.0024) for sx in(-1,1)]+[prim('box',Vector((0,y-.002,e[2]+.006)),(.022,.005,.006),blk,bevel=.001)]
    for sx in(-1,1): a=Vector((sx*(e[0]*1.08+.026),y+.010,e[2]+.006)); b=Vector((sx*(s.sk['w']+.004),e[1]+.085,e[2]+.004)); d=b-a; o=prim('box',(a+b)/2,(.004,.007,d.length),blk,bevel=.001); o.matrix_world=Matrix.Translation((a+b)/2)@d.to_track_quat('Z','X').to_matrix().to_4x4(); L.append(o)
    s.rigid('Head',L,'shades')
def agent(k):
    """agent k: black suit, dark glasses, navy vest with FBI on the front and back"""
    eth,skin,eye,brow,hair,old,wt=AGENTS[k]; g='outfit_male_elegantsuit01'
    s=FK.Folk(dict(shape=shape(eth,old,'average','average' if wt=='average' else 'max',.6),expression_set=eth,expressions=expr(eth),skin=skin,eye_colour=eye,eyes='eyes_high-poly',eyebrows='eyebrows_'+brow,teeth='teeth_teeth_base',tongue='tongue_tongue01',**({'hair':hair} if hair else {}),dress=[(g,None,None),('shoes_shoes01',cloth((.015,.015,.017),rough=.35),None)]))
    s.sk=skull(s); shades(s); (FK.grey_hair(s,(.006,.005,.005),(.045,.04,.038)) if k in(2,3) else None); V,F,W=s.garments[g]; arm=W[:,[i for i,b in enumerate(s.bones) if 'Arm' in b or 'Hand' in b]].sum(1); sh=s.rig.data.bones['LeftArm'].head_local.z; hz=s.rig.data.bones['LeftUpLeg'].head_local.z; navy=fabric('VestNavy',(.012,.022,.075),.75,500,.4); z0=hz+.13; idx=[]
    for i,f in enumerate(F):
        c=V[f].mean(0)
        if z0<c[2]<sh+.075 and arm[f].max()<.42 and not(c[1]<0 and c[2]>sh-.035 and abs(c[0])<.055): idx.append(i)
    s.layer('vest',g,idx,.013,navy,.006); used=np.unique(np.concatenate([F[i] for i in idx])); T=V[used]; yel=mat('Yellow',(1.,.62,.02),.5); zf=sh-.115; zb=sh-.10; n=np.abs(T[:,0])<.10
    yf=T[n&(np.abs(T[:,2]-zf)<.05)][:,1].min()-.021; yb=T[n&(np.abs(T[:,2]-zb)<.06)][:,1].max()+.021
    s.rigid('Spine2',[word('FBI',Vector((0,yf-.002,zf)),.115,Matrix.Rotation(math.pi/2,4,'X'),yel),word('FBI',Vector((0,yb+.002,zb)),.17,Matrix.Rotation(math.pi,4,'Z')@Matrix.Rotation(math.pi/2,4,'X'),yel)],'letters'); s.k=k; return s
SHIRT=[(.60,.05,.04),(.05,.20,.55),(.75,.50,.05),(.08,.35,.14),(.55,.50,.45),(.35,.08,.40),(.80,.30,.05),(.05,.38,.42)]
def fan(k):
    fem=k%2; eth=('caucasian','african','asian')[k%3]; old=(0,.5,.2,.9,0,.7)[k%6]; col=SHIRT[(k*3)%8]; age='old' if old>.8 else 'middleage' if old>.35 else 'young'; sk=f'skin_{age}_{eth}_{"female" if fem else "male"}.jpg'
    if not os.path.exists(HERE+'/human/textures/'+sk): sk=f'skin_young_{eth}_{"female" if fem else "male"}.jpg'
    sh=FK.fem(eth,old) if fem else shape(eth,old,'average',('average','max')[k%4==2],.4); of=('outfit_female_casualsuit01','outfit_female_casualsuit02')[(k//2)%2] if fem else ('outfit_male_casualsuit02','outfit_male_casualsuit04','outfit_male_casualsuit06')[(k//2)%3]
    hair=('hair_bob01','hair_ponytail01','hair_long01','hair_braid01')[(k//2)%4] if fem else ('hair_short01','hair_short03','hair_afro01','hair_short04')[(k//2)%4]
    s=FK.Folk(dict(shape=sh,expression_set=eth,expressions=expr(eth),skin=sk,eye_colour='eyes_brown.png',eyes='eyes_low-poly',eyebrows='eyebrows_eyebrow003',teeth='teeth_teeth_base',hair=hair,base={'mouth-corner-puller':.5,'mouth-open':.45},dress=[(of,cloth(col),None),('shoes_shoes02',None,None)])); return s
