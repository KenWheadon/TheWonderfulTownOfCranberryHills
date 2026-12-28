"""FINGER FOOD, chapter 3: pages, panels and cameras. Page size and margins come from trim.py (7 x 10 in print, with bleed). A panel without a camera of its own uses the film's."""
from trim import PW,PH,SAFE as MG,FOOT,GT
PRINT=True
P={}
def p(id,s,t,at=None,look=None,lens=None,**k):
    c={a:b for a,b in(('at',at),('look',look),('lens',lens)) if b is not None}; P[id]=dict(s=s,t=t,**({'cam':c} if c else {}),**k); return id
PAGES=[]
def notail(bpy,R):      # seen from straight behind, his tail is in the way
    for o in bpy.data.objects:
        if o.name=='tail': o.animation_data_clear(); o.hide_render=True
def only(bpy,R):       # the cover: nobody but the two men and the spaghetti, on nothing
    for o in bpy.data.objects:
        n=[m.name for m in getattr(o.data,'materials',[]) or [] if m]
        if o.type in('MESH','CURVE','FONT') and not any(x.startswith(('Pasta','Shrimp','Trench','Felt','Hat','Bead','Cuff','Link','Tailcoat','Skin','outfit','shoes','Sauce','Hair','hair','eye','Eye','Nickel','Grip','Gun','Bore','Belt','Beef')) for x in n): o.animation_data_clear(); o.hide_render=True
def page(name,*rows,bg='white',bleed=False): PAGES.append(dict(name=name,rows=rows,bg=bg,bleed=bleed))
one=lambda h,*a,**k:(h,[(1,p(*a,**k))],0)
page('00',one(1,'0a','S17',3.2,(8.9,1.45,.62),(12.6,1.45,2.35),27,fn=only,solid=1,drop=('hero','vo')),bleed=True)
page('01',one(.54,'1a','S01',4.,(12.3,-1.7,.60),(9.3,1.5,1.75),25),(.46,[(.5,p('1b','S01',4.6,(11.4,.55,1.62),(9.75,1.80,1.70),38)),(.5,p('1c','S02',.5,(10.62,2.9,1.55),(10.62,4.5,1.62),34,drop=('hero','vo')))],60),bg='black')
page('02',one(.42,'2a','S02',1.5),(.28,[(.42,p('2b','S02',3.4,(10.40,3.75,1.60),(10.68,4.5,1.86),40,drop=('hero','vo'))),(.58,p('2c','S03',.45,(10.10,3.55,1.64),(11.12,4.05,1.66),36))],-60),one(.30,'2d','S03',.85))
page('03',one(.36,'3a','S03',2.0,(10.44,4.22,1.74),(11.32,3.88,1.76),34),one(.36,'3b','S03',3.6,(10.62,4.12,1.77),(11.32,3.86,1.78),38),one(.28,'3c','S04',1.2,(12.1,1.35,1.70),(10.5,2.22,1.74),34,drop=('h','paws'),set=dict(cam=dict(focus='s'))))
page('04',one(1,'4a','S04',1.8,(8.55,1.62,1.50),(13.6,1.42,1.45),38,fn=notail),bleed=True)
page('05',one(.42,'5a','S05',.6,hide=('runner_knuckle',)),(.28,[(.55,p('5b','S06',1.2)),(.45,p('5c','S05',1.3,(12.10,.45,.62),(12.30,1.10,.20),46))],60),one(.30,'5d','S07',1.1))
page('06',one(.60,'6a','S08',1.4,(10.72,.95,1.55),(12.42,1.45,1.62),30),(.40,[(.5,p('6b','S08',2.4,(11.25,.90,1.72),(12.42,1.45,1.70),42)),(.5,p('6c','S09',.6))],-60))
page('07',one(.60,'7a','S10',1.6,(11.42,1.00,1.30),(12.42,1.45,1.92),29),one(.40,'7b','S11',.8,(11.50,.74,1.80),(10.32,1.34,1.79),44))
page('08',one(.56,'8a','S12',.56,(12.0,-3.7,1.15),(12.0,1.4,1.20),37,bang=1,hit=(13.75,1.5,.6)),(.44,[(.5,p('8b','S12',1.9,(11.4,-.35,1.45),(12.45,1.45,1.42),33)),(.5,p('8c','S12',2.45,(13.15,-.35,1.05),(13.75,1.5,.28),34))],70),bleed=True)
page('09',one(.38,'9a','S13',.95),(.32,[(.5,p('9b','S13',1.9,(11.55,.05,1.05),(12.55,1.10,.98),32)),(.5,p('9c','S13',2.3,(11.25,.75,1.72),(12.42,1.45,1.70),42))],60),one(.30,'9d','S13',2.95,(11.0,-.05,1.50),(12.62,1.42,1.42),32))
page('10',(.30,[(.5,p('10a','S14',.42)),(.5,p('10b','S15',.40))],-60),one(.38,'10c','S16',.62,bang=1,hit=(15.7,-1.75,.8)),one(.32,'10d','S16',1.6,(11.2,-3.2,1.45),(13.4,.6,1.05),25))
page('11',one(1,'11a','S17',3.2,(9.05,-.75,.45),(12.45,1.45,2.75),20,bs=2.2),bleed=True)
page('12',one(.46,'12a','S18',1.5,(11.5,-4.7,1.35),(11.45,1.4,1.72),37),one(.54,'12b','S19',1.6))
page('13',one(.36,'13a','S19',3.7,(11.10,.80,1.90),(12.42,1.50,1.74),42),one(.34,'13b','S20',.8),(.30,[(.5,p('13c','S21',.55)),(.5,p('13d','S21',1.3,(11.42,.95,1.78),(12.42,1.47,1.72),46))],60))
page('14',one(.44,'14a','S22',.9),one(.56,'14b','S23',.58,(11.35,-3.1,1.40),(11.4,1.4,1.38),39,bang=1,hit=(12.35,1.2,1.7)))
page('15',one(.26,'15a','S23',2.2,(10.7,-.15,1.40),(12.42,1.45,1.30),24),one(.42,'15b','S24',1.0),(.32,[(.5,p('15c','S24',4.05,(-.75,.02,1.22),(.02,-.06,.76),32)),(.5,p('15d','S24',4.4,(-1.05,-.55,1.50),(.05,.42,1.22),40))],-60))
page('16',one(.36,'16a','S25',.8),one(.64,'16b','S26',2.4,(11.45,-2.9,1.80),(11.40,1.4,1.92),42))
page('17',one(.34,'17a','S27',.2,(11.70,.26,2.19),(11.565,.80,2.125),44),one(.34,'17b','S27',.5,(11.70,.26,2.19),(11.565,.80,2.125),44),one(.32,'17c','S28',1.2,(12.08,-.55,1.88),(12.22,1.3,1.86),35))
page('18',(.32,[(.5,p('18a','S27',1.10,(11.80,.42,2.22),(11.58,.80,2.08),46)),(.5,p('18b','S28',2.6,(12.02,.05,1.86),(12.12,1.35,1.80),38))],60),one(.32,'18c','S29',.8),one(.36,'18d','S30',2.0))
page('19',one(.36,'19a','S31',.9,(11.6,-2.1,1.80),(11.1,1.3,1.90),30),one(.64,'19b','S31',1.28,(11.45,-3.9,1.35),(11.42,1.4,1.58),40,bang=1,hit=(12.45,1.45,1.3)),bleed=True)
page('20',one(.34,'20a','S31',3.1),one(.32,'20b','S32',1.0),one(.34,'20c','S32',2.8))
page('21',one(.40,'21a','S33',.8),one(.24,'21b','S34',.62,(11.30,.86,1.79),(10.36,1.34,1.80),46),one(.36,'21c','S34',1.3))
page('22',one(1,'22a','S34',2.78,(11.62,.72,1.60),(10.36,1.34,1.70),36,bang=1),bleed=True)
page('23',one(1,'23a','S35',3.,(0,-.10,2.05),(0,-.0601,0),50,outl=22),bleed=True)
for q in P.values():
    if q['s'] in('S22','S23'): q.setdefault('sky',0.); q.setdefault('bexp',2.4)      # daylight
P['0a']['look']='cover'; P['22a'].update(look='bang',cut=2.6,sexp=.32)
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
