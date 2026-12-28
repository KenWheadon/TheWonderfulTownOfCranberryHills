"""The mark: a cheerful tourist. And a stand-in for the detective until the real one is in the building."""
import crowd as CR, folk as FO, people as Q, troupe as TR
from people import cloth, mat
def mark():
    h=FO.Folk(dict(CR.base,shape={**Q.shape('caucasian',.35,'average','average',.3),'head/head-round':.5,'nose/nose-scale-vert-incr':.3,'ears/l-ear-wing-incr':.6,'ears/r-ear-wing-incr':.6,'mouth/mouth-scale-horiz-incr':.4},skin='skin_young_caucasian_male.jpg',eye_colour='eyes_blue.png',eyebrows='eyebrows_eyebrow002',hair='hair_short03',base={'mouth-corner-puller':.3,'eye-left-opened-up':.25,'eye-right-opened-up':.25,'eyebrows-left-inner-up':.3,'eyebrows-right-inner-up':.3},
        dress=[('outfit_male_casualsuit04',cloth((.80,.42,.05),normal=1.2),None),('shoes_shoes05',None,None)],hide=__import__('cast').under_collar)); CR.finish(h); TR.slim(h); CR.specs(h,mat('SpecK',(.012,.010,.010),.25),.0215,.0021,.8); return h
