"""SERVED COLD, chapter 5: pages, panels and cameras. Page size and margins come from trim.py (7 x 10 in print, with bleed). A panel without a camera of its own uses the film's."""
from trim import PW,PH,SAFE as MG,FOOT,GT
PRINT=True
P={}
def p(id,s,t,at=None,look=None,lens=None,**k):
    c={a:b for a,b in(('at',at),('look',look),('lens',lens)) if b is not None}; P[id]=dict(s=s,t=t,**({'cam':c} if c else {}),**k); return id
PAGES=[]
def only(bpy,R):       # the cover: the two of them, on nothing
    k={o.name for a in R.A.values() for o in a.p.parts.values()}
    for o in bpy.data.objects:
        if o.type in('MESH','CURVE','FONT') and o.name not in k: o.animation_data_clear(); o.hide_render=True
def page(name,*rows,bg='white',bleed=False): PAGES.append(dict(name=name,rows=rows,bg=bg,bleed=bleed))
one=lambda h,*a,**k:(h,[(1,p(*a,**k))],0)
def two(h,a,b,sl=0,w=.5): return(h,[(w,p(*a[0],**a[1])),(1-w,p(*b[0],**b[1]))],sl)
q_=lambda *a,**k:(a,k)
page('00',one(1,'0a','S02',1.9,(12.0,.72,1.66),(9.95,1.42,1.60),40,fn=only,solid=1,drop=('vo',)),bleed=True)
page('01',one(.56,'1a','S01',4.2,(12.9,-1.3,.70),(9.0,1.62,1.55),30),one(.44,'1b','S01',5.6,(12.4,.35,1.55),(10.0,1.55,1.62),40),bg='black')
page('02',one(1,'2a','S02',1.8,(12.05,.40,1.70),(9.75,1.46,1.62),50),bleed=True)
page('03',one(.36,'3a','S03',1.8),one(.38,'3b','S04',.86,(10.9,-2.9,1.25),(10.75,1.4,1.20),29,bang=1,hit=(12.2,1.35,.62),sexp=.7),one(.26,'3c','S04',2.6,(13.2,-.75,.95),(12.0,1.35,.42),36))
page('04',two(.34,q_('4a','S05',.6,(11.40,.70,1.74),(10.24,1.36,1.70),44),q_('4b','S05',2.4,(10.02,.62,1.74),(8.72,1.43,1.72),42),60),one(.66,'4c','S06',1.4))
page('05',one(.28,'5a','S07',1.0),one(.42,'5b','S08',1.7),one(.30,'5c','S08',5.0,(9.72,.86,1.80),(8.73,1.43,1.80),40))
page('06',one(.46,'6a','S09',.9),one(.54,'6b','S09',1.7,(10.02,.62,1.74),(8.72,1.43,1.72),46,drop=('hero',),set=dict(cam=dict(focus='m'))))
page('07',one(.26,'7a','S10',.72,(9.50,1.62,1.26),(8.84,1.45,1.86),25),one(.44,'7b','S10',1.09,(10.4,-2.0,1.50),(9.52,1.7,1.24),34),one(.30,'7c','S10',3.0,(9.95,-2.1,1.70),(9.55,1.8,1.06),29))
page('08',two(.42,q_('8a','S11',1.1,(11.30,2.50,1.74),(10.34,1.52,1.68),44),q_('8b','S11',3.0),-60),one(.58,'8c','S11',4.7))
page('09',one(.30,'9a','S12',.7),two(.70,q_('9b','S12',2.4),q_('9c','S12',4.3,(9.95,.75,1.74),(8.76,1.42,1.66),40),60))
page('10',one(.62,'10a','S13',1.4),one(.38,'10b','S07',.9,(11.45,.66,1.76),(10.22,1.37,1.72),42,drop=('m',)))
page('11',one(.44,'11a','S14',.9),one(.56,'11b','S14',4.4,(1.42,-4.15,1.62),(.92,-2.8,1.54),30),bg='black')
page('12',one(.60,'12a','S15',2.4,(1.70,-2.42,1.85),(-.25,2.2,1.50),25,hide=('tail',)),one(.40,'12b','S15',.8,(.05,-.55,1.93),(.0,2.7,1.95),25,drop=('hero',)),bleed=True)
page('13',one(.40,'13a','S16',.7),one(.26,'13b','S16',1.6,(.85,1.20,1.72),(-.40,1.95,1.72),40),one(.34,'13c','S17',.35))
page('14',one(.50,'14a','S17',3.6),two(.50,q_('14b','S18',.9),q_('14c','S19',1.0),60))
page('15',one(.58,'15a','S20',1.0),one(.42,'15b','S20',2.3,(.42,-.02,1.62),(.02,1.44,1.62),36,drop=('hero','card','vo'),set=dict(cam=dict(focus='m'))))
page('16',one(.42,'16a','S21',1.8),one(.58,'16b','S21',3.4,(-.02,-.30,1.68),(.34,-1.04,1.69),40))
page('17',one(.25,'17a','S22',.5),one(.25,'17b','S22',1.5,(.36,.10,1.74),(.0,1.44,1.78),44),one(.25,'17c','S22',2.4),one(.25,'17d','S22',3.3,(.30,.20,1.60),(.0,1.44,1.64),46))
page('18',one(1,'18a','S22',6.1,(.40,-.10,1.50),(.02,1.46,1.66),32),bleed=True)
page('19',one(.30,'19a','S23',1.4),one(.42,'19b','S24',1.2),one(.28,'19c','S25',.9))
page('20',one(.26,'20a','S26',1.6),one(.22,'20b','S26',3.5,(-1.15,-.40,1.66),(-1.48,.92,1.68),42),one(.20,'20c','S27',.8),one(.32,'20d','S28',1.4))
page('21',one(.36,'21a','S29',1.4),one(.64,'21b','S29',4.95,(.16,.50,1.62),(.0,1.30,1.655),38),bg='black')
page('22',one(.24,'22a','S30',.15,(.0,.10,1.68),(.33,-1.04,1.735),52),one(.76,'22b','S30',2.5))
page('23',one(1,'23a','S31',1.5,(3.95,-.10,1.42),(-.1,.22,1.34),36),bleed=True)
page('24',one(.38,'24a','S32',1.0),one(.62,'24b','S33',2.3,pl=.5))
page('25',two(.34,q_('25a','S34',1.0),q_('25b','S34',1.6),0),one(.34,'25c','S34',2.9,(-.02,.02,1.67),(.32,-1.04,1.69),38),one(.32,'25d','S35',.9))
page('26',one(.36,'26a','S36',.75,pl=.5),one(.64,'26b','S36',2.1,(3.6,-.55,1.50),(.0,.20,1.36),30))
page('27',one(.48,'27a','S37',1.4),one(.52,'27b','S37',4.0,(-.40,.30,1.60),(.02,1.42,1.66),36))
page('28',one(.52,'28a','S38',.62,(2.9,-.90,1.50),(-.10,1.0,1.18),30),one(.48,'28b','S38',2.9,(1.5,.30,1.60),(.0,1.5,.80),27))
page('29',one(.34,'29a','S39',.5),one(.66,'29b','S39',1.8,(-.10,.10,1.65),(.33,-1.04,1.69),40),bg='black')
page('30',one(1,'30a','S40',3.,(0,-.10,2.05),(0,-.0201,0),50,outl=22),bleed=True)
for q in P.values(): q.setdefault('tone',{'outfit_toigo_male_double-breasted_suit.001':.20})
P['0a']['look']='cover'; P['0a']['bgc']=(24,98,222)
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
