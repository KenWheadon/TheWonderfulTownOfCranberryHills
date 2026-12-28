"""SECOND OPINION, chapter 6: pages, panels and cameras. Page size and margins come from trim.py (7 x 10 in print, with bleed). A panel without a camera of its own uses the film's."""
from trim import PW,PH,SAFE as MG,FOOT,GT
PRINT=True
P={}
def p(id,s,t,at=None,look=None,lens=None,**k):
    c={a:b for a,b in(('at',at),('look',look),('lens',lens)) if b is not None}; P[id]=dict(s=s,t=t,**({'cam':c} if c else {}),**k); return id
PAGES=[]
def only(bpy,R):       # the cover: him and his bowl, on nothing
    k={o.name for a in R.A.values() for o in a.p.parts.values()}
    def up(o):
        while o.parent: o=o.parent
        return o.name
    for o in bpy.data.objects:
        if o.type in('MESH','CURVE','FONT') and o.name not in k and not up(o).startswith('bowl'): o.animation_data_clear(); o.hide_render=True
def page(name,*rows,bg='white',bleed=False): PAGES.append(dict(name=name,rows=rows,bg=bg,bleed=bleed))
one=lambda h,*a,**k:(h,[(1,p(*a,**k))],0)
def two(h,a,b,sl=0,w=.5): return(h,[(w,p(*a[0],**a[1])),(1-w,p(*b[0],**b[1]))],sl)
q_=lambda *a,**k:(a,k)
page('00',one(1,'0a','S02',2.6,(11.75,.42,1.62),(10.32,1.36,1.42),36,fn=only,solid=1,drop=('vo',)),bleed=True)
page('01',one(.58,'1a','S01',2.9),one(.42,'1b','S02',.7),bg='black')
page('02',one(1,'2a','S02',2.7,(11.75,.35,1.70),(10.34,1.38,1.33),37),bleed=True)
page('03',one(.62,'3a','S03',1.3),one(.38,'3b','S03',2.6,(11.36,.88,1.78),(10.66,1.38,1.36),40,drop=('vo',)))
page('04',one(.58,'4a','S04',2.0),one(.42,'4b','S05',.9))
page('05',one(1/3,'5a','S05',2.1,(.52,-.62,1.44),(.02,1.02,1.245),29),one(1/3,'5b','S05',3.5,(.52,-.62,1.44),(.02,1.02,1.245),29),one(1/3,'5c','S06',.9))
page('06',one(.38,'6a','S07',1.4),one(.62,'6b','S07',4.0,(-.42,-.05,1.58),(.10,1.32,1.60),44))
page('07',one(.32,'7a','S08',1.2),one(.32,'7b','S09',.7),one(.36,'7c','S09',2.8,(-.40,.05,1.58),(.10,1.32,1.60),46))
page('08',one(1,'8a','S10',2.0,(.45,-2.7,1.72),(0,.9,1.34),38),bleed=True)
page('09',*[one(1/3,'9'+k,s,1.3,(-.16,-.22,1.44),(-.13,1.0,1.31),48) for k,s in zip('abc',('S11','S12','S13'))])
page('10',one(.44,'10a','S14',1.8),two(.56,q_('10b','S15',.9),q_('10c','S16',.9),60))
page('11',one(.38,'11a','S16',2.4),one(.62,'11b','S17',1.2))
page('12',one(.56,'12a','S18',2.0),one(.44,'12b','S19',2.3))
page('13',two(.34,q_('13a','S20',.6),q_('13b','S20',1.62),0),one(.66,'13c','S21',1.7,(.10,.42,1.50),(.95,1.50,1.24),34))
page('14',one(.25,'14a','S22',.8),one(.25,'14b','S23',1.0),one(.25,'14c','S24',.3),one(.25,'14d','S24',1.15))
page('15',one(.60,'15a','S25',2.0),one(.40,'15b','S26',1.2))
page('16',one(1,'16a','S26',4.2,(-.30,.05,1.56),(.36,1.6,1.72),30),bleed=True)
page('17',one(.30,'17a','S27',1.1,(.42,.10,1.62),(-.66,1.30,1.43),28),one(.28,'17b','S28',.7),one(.42,'17c','S28',2.7))
page('18',one(.60,'18a','S29',1.7,(-.75,-7.4,1.15),(-.25,0,2.55),29),one(.40,'18b','S30',.9))
page('19',one(1,'19a','S31',1.7,(-.95,-7.8,.70),(-.35,0,3.65),24),bleed=True)
page('20',one(1,'20a','S32',1.8,(-.05,-1.75,.28),(.03,0,.24),36,stars=420),bleed=True)
page('21',one(.52,'21a','S33',.7,(.45,-7.3,1.05),(.15,-3.2,2.15),30),one(.48,'21b','S33',3.4,(.40,-5.7,1.45),(.16,-3.2,1.42),34))
page('22',one(.30,'22a','S34',.9),one(.28,'22b','S34',2.3),one(.42,'22c','S34',3.3,(.36,-4.55,1.62),(-.24,-3.28,1.60),38))
page('23',one(.60,'23a','S35',3.4),one(.40,'23b','S36',1.75))
page('24',one(.33,'24a','S37',1.2),one(.33,'24b','S37',3.4),two(.34,q_('24c','S38',1.0),q_('24d','S38',2.05),0))
page('25',one(.33,'25a','S39',1.3),one(.33,'25b','S39',3.2),one(.34,'25c','S40',1.1))
page('26',one(.42,'26a','S41',1.3),one(.58,'26b','S41',2.4))
page('27',one(.42,'27a','S42',1.4),one(.28,'27b','S42',3.3),one(.30,'27c','S42',4.4))
page('28',one(1,'28a','S43',2.4,(11.0,.10,1.66),(10.17,1.18,1.56),34),bleed=True)
P['2a']['cuts']=P['28a']['cuts']=(.16,.28,.44,.74)      # keeps an even tone on the lit pavement
page('29',one(.48,'29a','S43',4.3),one(.52,'29b','S44',.95))
page('30',one(.42,'30a','S44',2.2),one(.58,'30b','S44',4.6,(10.05,.42,1.66),(11.28,.54,1.64),38))
page('31',one(.5,'31a','S45',.6,(10.62,-2.0,1.62),(10.62,1.1,1.54),38),one(.5,'31b','S45',2.2,(10.62,-1.75,1.64),(10.62,1.1,1.58),46))
page('32',one(.26,'32a','S46',.9),one(.28,'32b','S46',2.2),one(.46,'32c','S46',4.3,(10.56,.88,1.66),(10.70,2.12,1.66),38))
page('33',one(1,'33a','S47',3.,(0,-.10,2.05),(0,-.0201,0),50,outl=22),bleed=True)
P['0a']['look']='cover'
for q in P.values():
    if q['s'] in('S33','S34'): q['sky']=0.
    if q['s'] in('S29','S31'): q['stars']=140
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
