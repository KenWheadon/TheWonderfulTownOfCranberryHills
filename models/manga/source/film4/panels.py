"""ANGEL HAIR, chapter 4: pages, panels and cameras. Page size and margins come from trim.py (7 x 10 in print, with bleed). A panel without a camera of its own uses the film's."""
from trim import PW,PH,SAFE as MG,FOOT,GT
PRINT=True
P={}
def p(id,s,t,at=None,look=None,lens=None,**k):
    c={a:b for a,b in(('at',at),('look',look),('lens',lens)) if b is not None}; P[id]=dict(s=s,t=t,**({'cam':c} if c else {}),**k); return id
PAGES=[]
def notail(bpy,R):      # seen from straight behind, his tail is in the way
    for o in bpy.data.objects:
        if o.name=='tail': o.animation_data_clear(); o.hide_render=True
def only(bpy,R):       # the cover: nobody but her, on nothing
    for o in bpy.data.objects:
        n=[m.name for m in getattr(o.data,'materials',[]) or [] if m]
        if o.type in('MESH','CURVE','FONT') and not any(x.startswith(('Pasta','RedFelt','HatRibbon','FlowerHeart','Petal','Pearl','Bead','Sauce')) for x in n): o.animation_data_clear(); o.hide_render=True
def page(name,*rows,bg='white',bleed=False): PAGES.append(dict(name=name,rows=rows,bg=bg,bleed=bleed))
one=lambda h,*a,**k:(h,[(1,p(*a,**k))],0)
SW=(.02,1.12,1.46)
page('00',one(1,'0a','S03',3.4,(.10,-.62,1.16),(-.84,.0,1.10),34,fn=only,solid=1,drop=('hero','vo')),bleed=True)
page('01',one(.50,'1a','S01',4.2,(12.3,-1.7,.60),(9.3,1.5,1.72),25),(.50,[(.42,p('1b','S01',4.9,(11.4,.55,1.62),(9.85,1.80,1.70),38)),(.58,p('1c','S02',.62,(-.2,-.20,1.45),(2.6,-.74,1.20),30,drop=('wife',)))],60),bg='black')
page('02',one(.58,'2a','S02',2.0),one(.42,'2b','S03',.5,(.36,-.50,1.33),(-.84,.0,1.15),40,drop=('hero',)))
page('03',one(1,'3a','S03',3.0,(.42,-.80,1.16),(-.80,-.02,1.10),36),bleed=True)
page('04',one(1/3,'4a','S04',.4),one(1/3,'4b','S04',1.2),one(1/3,'4c','S04',2.1))
page('05',one(.36,'5a','S05',1.1),one(.34,'5b','S06',.45),one(.30,'5c','S06',1.3,(.10,-.55,1.12),(-.50,-.03,.80),44))
page('06',(.34,[(.5,p('6a','S07',.9)),(.5,p('6b','S07',1.75,(-.06,-.24,1.27),(.80,.01,1.20),50))],60),one(.66,'6c','S07',2.6,(-.04,-.32,1.22),(.78,.0,1.18),32))
page('07',(.36,[(.5,p('7a','S08',.45,(.45,-1.45,1.35),(-.72,.0,1.05),36)),(.5,p('7b','S08',.80,(.45,-1.45,1.35),(-.72,.0,1.05),36))],0),one(.64,'7c','S08',2.7,(1.60,-1.70,1.62),(-.15,.0,.92),30))
page('08',one(.40,'8a','S09',2.4),(.60,[(.5,p('8b','S09',3.2,(-1.95,-.12,1.24),(-2.6,.0,1.20),40,drop=('hero','vo'))),(.5,p('8c','S09',5.7,(-1.12,-.80,1.44),(-2.10,.45,1.56),30))],-60))
page('09',one(.36,'9a','S10',.7),one(.64,'9b','S10',2.8,(-.10,-1.55,1.56),(.66,-.78,1.60),36))
page('10',one(.52,'10a','S11',2.4),one(.48,'10b','S11',4.6,(.40,-.30,1.58),(0,1.36,1.60),36,drop=('hero',)))
page('11',(.28,[(.5,p('11a','S12',.6)),(.5,p('11b','S12',1.5))],60),one(.38,'11c','S13',1.3),one(.34,'11d','S14',1.0,(-.24,.46,1.64),(.24,-.74,1.655),40))
page('12',one(.58,'12a','S15',1.8),one(.42,'12b','S16',2.2),bg='black')
page('13',(.34,[(.5,p('13a','S17',1.2)),(.5,p('13b','S18',.7,(.40,.06,1.18),(.02,1.12,1.47),40))],-60),one(.40,'13c','S19',1.0,(.75,-1.75,1.10),(-.02,.62,1.12),30),one(.26,'13d','S19',2.42,(.55,-1.75,1.00),(.0,.10,.70),34))
page('14',one(.36,'14a','S20',1.0),one(.64,'14b','S21',1.3,(10.95,.72,1.60),(12.35,1.46,1.50),30))
page('15',one(.26,'15a','S22',.7),one(.44,'15b','S23',.58,(11.35,-3.3,1.15),(11.40,1.4,1.32),36,bang=1,hit=(12.45,1.45,1.3)),one(.30,'15c','S23',1.95,(11.55,-.60,.95),(12.42,1.45,.40),34))
page('16',one(.42,'16a','S24',1.0),(.58,[(.5,p('16b','S24',2.6,(12.35,.62,1.66),(13.28,.98,1.64),42)),(.5,p('16c','S25',.6))],60))
page('17',one(.60,'17a','S26',.55,(12.2,-3.3,1.15),(12.25,1.4,1.32),34,bang=1,hit=(13.35,.98,1.3)),one(.40,'17b','S26',1.95,(12.75,-1.10,.95),(13.02,1.10,.40),30),bleed=True)
page('18',one(.44,'18a','S27',1.6,(12.60,.80,1.62),(14.17,1.62,1.50),32),(.56,[(.5,p('18b','S28',.6)),(.5,p('18c','S28',2.0))],60))
page('19',one(.40,'19a','S29',.55,(13.1,-3.3,1.15),(13.15,1.4,1.32),34,bang=1,hit=(14.25,1.62,1.3)),one(.60,'19b','S30',3.0,(14.8,-1.75,1.12),(12.75,1.6,1.00),27))
page('20',one(.30,'20a','S30',5.2,(12.9,.30,1.70),(11.50,1.90,1.70),40),one(.70,'20b','S31',2.6,(12.72,.98,1.74),(11.56,1.86,1.70),32))
page('21',one(1,'21a','S32',1.6,(9.4,.70,1.80),(13.3,1.18,1.25),36),bleed=True)
page('22',one(.30,'22a','S33',.15),one(.70,'22b','S33',2.0,(10.80,.74,1.70),(11.88,1.0,1.66),33))
page('23',one(.32,'23a','S34',1.8),one(.32,'23b','S34',4.8),one(.36,'23c','S35',1.4,(11.62,.62,1.74),(10.50,1.13,1.67),33))
page('24',(.30,[(.5,p('24a','S35',2.05,(11.30,.42,1.76),(10.98,1.08,1.66),40)),(.5,p('24b','S35',2.8,(11.30,.42,1.76),(10.98,1.08,1.66),40))],0),one(.36,'24c','S36',.8),one(.34,'24d','S36',2.4))
page('25',one(.30,'25a','S37',.8),one(.34,'25b','S37',2.2),one(.36,'25c','S38',1.4))
page('26',one(1,'26a','S39',2.0,(12.3,-.02,.95),(10.40,1.17,1.22),35),bleed=True)
page('27',one(1/3,'27a','S40',.3),one(1/3,'27b','S40',1.4),one(1/3,'27c','S40',2.45))
page('28',one(.34,'28a','S41',1.6,(10.62,-.12,1.74),(10.16,1.35,1.72),46),one(.66,'28b','S41',3.3,(10.62,-.12,1.70),(10.16,1.35,1.60),34),bg='black')
page('29',one(1,'29a','S42',3.,(0,-.10,2.05),(0,-.0201,0),50,outl=22),bleed=True)
P['0a']['look']='cover'
for k in('26a','8c','7c'): P[k]['hide']=('tail',)
P['26a']['cuts']=(.16,.28,.44,.80)      # keeps a tone on the pavement, so the picture reaches the cut
for q in P.values():
    if q['s'] in('S11','S13'): q.setdefault('tone',{'outfit_toigo_male_double':.004})      # the chief's dark suit
    if q['s'] in('S02','S03','S04','S05','S06','S07','S08','S09','S10'): q.setdefault('bexp',1.5)
def layout(g):
    x0,y0,x1,y1=(0,0,PW,PH) if g['bleed'] else (MG,MG,PW-MG,PH-MG-FOOT); R=g['rows']; H=y1-y0-GT*(len(R)-1); y=y0; o=[]
    for h,cs,sl in R:
        hh=H*h; W=x1-x0-GT*(len(cs)-1); x=x0
        for i,(w,id) in enumerate(cs):
            a,b=x,x+W*w; l=0 if i==0 else sl/2; r=0 if i==len(cs)-1 else sl/2; o.append((id,[(a+l,y),(b+r,y),(b-r,y+hh),(a-l,y+hh)])); x=b+GT
        y+=hh+GT
    return o
for g in PAGES:
    for id,q in layout(g): P[id]['box']=(int(min(a for a,_ in q)),int(min(b for _,b in q))); P[id]['res']=(int(max(a for a,_ in q))-P[id]['box'][0]+1,int(max(b for _,b in q))-P[id]['box'][1]+1)
PANELS=P
if __name__=='__main__': print(' '.join(k for k,v in P.items() if v['s']))
