"""BANK RUN, chapter 20: every word, sound and drawn line, panel by panel. The tools are chapter 19's. s Shrimp Detective, w Salandra, b Brenda the teller, t the man in the taco shoes, n Nana"""
import math,random,numpy as np
from letters19b import *
def steps_(*K_):
    """dust at the feet, and strokes behind it"""
    def f(C,w,h,PT):
        for k in K_:
            if k in PT:
                x,y=PT[k][:2]
                for dx,r in((-70,34),(0,46),(74,30)): C.d.ellipse([(x+dx-r)*C.k,(y-r*.6)*C.k,(x+dx+r)*C.k,(y+r*.7)*C.k],fill=Wh,outline=K,width=max(2,int(6*C.k)))
    return('fn',f)
def shiver_(key,n=3,r=150):
    def f(C,w,h,PT):
        if key not in PT: return
        x,y=PT[key][:2]
        for s in(-1,1):
            for i in range(n): R_=r+46*i; a=0 if s>0 else 180; C.d.arc([(x-R_*1.5)*C.k,(y-R_)*C.k,(x+R_*1.5)*C.k,(y+R_)*C.k],a-26,a+26,fill=K,width=max(2,int(9*C.k)))
    return('fn',f)
TH=lambda x,y,z=200,r=-6:fx((x,y),'THUD',z,rot=r)
L={
'0a':[],
'1a':[cap((.085,.07),'THE CARD WAS DEAD.',size=70),cap((.085,.135),'SOMEBODY HAD TO TELL THE BANK.',size=70)],
'2a':[SAY((.21,.385),"IT'S A LONG LINE.",'w',58)],
'2b':[SAY((.72,.16),"I'VE SEEN PEOPLE\nCROSS IT.",'s',60)],
'3a':[SAY((.26,.25),'NEXT.','b',72)],
'3b':[SAY((.20,.17),'THIS IS\nOUR CARD.','s',56),SAY((.77,.20),"IT'S EXPIRED.",'b',56)],
'3c':[SAY((.24,.24),'I WAS THERE.','s',58)],
'4a':[SAY((.27,.16),"WE'D LIKE OUR\nSAVINGS, PLEASE.",'w',58)],
'4b':[SAY((.26,.20),'YOUR SAVINGS\nARE KEPT WARM.','b',62)],
'5a':[SAY((.62,.085),'ALL FOUR HUNDRED OF THEM.','b',66)],
'6a':[SAY((.28,.17),"IT'S YOUR SALARY, DEAR.\nTHE CHIEF PAYS IN BURGERS.",'w',50)],
'6b':[SAY((.27,.20),'I THOUGHT\nTHOSE WERE\nLUNCH.','s',60)],
'7a':[SAY((.71,.17),'TEN DOLLARS EACH. YOU HAVE\nFOUR THOUSAND DOLLARS.','b',50)],
'7b':[SAY((.25,.17),"THAT'S A COUCH.",'w',58),SAY((.76,.17),"THAT'S A COUCH\nWITH A LAMP.",'s',56)],
'8a':[],'8b':[],'8c':[],
'9a':[],
'10a':[SAY((.27,.16),"WELL. IT CAN'T\nGO ANY LOWER.",'w',58)],
'10b':[fx((.5,.17),'PHEW',210,rot=-3)],
'11a':[],
'12a':[SAY((.72,.20),'IT CAN\nDO THAT?','s',66)],
'12b':[SAY((.27,.20),"IT'S NEW.",'b',66)],
'13a':[SAY((.32,.16),'FOUR HUNDRED BURGERS AT\nMINUS TEN DOLLARS.','b',52,**{}) if 0 else SAY((.66,.14),'FOUR HUNDRED BURGERS\nAT MINUS TEN DOLLARS.','b',52)],
'13b':[SAY((.27,.24),"YOU DON'T HAVE\nFOUR THOUSAND\nDOLLARS.",'b',56)],
'13c':[SAY((.26,.26),'YOU HAVE IT THE\nOTHER WAY.','b',58)],
'14a':[SAY((.73,.17),'WHAT IF\nWE EAT THEM?','s',60)],
'14b':[SAY((.66,.16),"THAT'S DESTROYING MONEY.\nTHAT'S A CRIME.",'b',52)],
'15a':[],
'15b':[SAY((.73,.17),"I'M FINE.\nI'M IN TACOS.",'t',58)],
'15c':[SAY((.27,.25),'ALSO TACOS.','b',62)],
'16a':[YELL((.50,.14),"IT'S A RUN ON THE BANK!",'n',66)],
'16b':[fx((.32,.15),'MY MONEY!',130,rot=-5),fx((.66,.90),'MY LUNCH!',110,rot=4)],
'17a':[shiver_('f'),fx((.74,.22),'CREAK',190,rot=6)],
'17b':[SAY((.27,.17),'DID THE BANK\nJUST STAND UP?','w',56)],
'18a':[],
'19a':[cap((.085,.07),'SO THE BANK RAN.',size=78),TH(.80,.91,250,-8),TH(.20,.86,180,5)],
'20a':[YELL((.27,.13),'COME BACK!','n',78),YELL((.74,.22),"THAT'S MY\nMONEY!",'t',70)],
'21a':[SAY((.68,.15),'PLEASE HOLD ON\nTO THE ROPE.','b',56)],
'21b':[SAY((.26,.20),'NEXT.','b',72)],
'22a':[SAY((.70,.13),'FLEEING THE SCENE\nIS A CRIME.','s',56)],
'22b':[SAY((.25,.15),"IT'S A BUILDING,\nDEAR.",'w',56),SAY((.76,.15),"NOBODY'S ABOVE\nTHE LAW.",'s',56)],
'23a':[SAY((.73,.14),'BANK! FREEZE!','s',66)],
'23b':[TH(.22,.22,190,-7),TH(.76,.18,160,6)],
'24a':[fx((.50,.15),'BANG!',430,rot=-7),hit(120)],
'25a':[fx((.24,.24),'SHLORP',150,rot=-5)],
'25b':[fx((.15,.84),'THUD',150,rot=-6),fx((.84,.84),'SLAP',150,rot=5)],
'25c':[SAY((.26,.18),"IT'S LIMPING.",'w',58)],
'26a':[fx((.16,.86),'THUD',110,rot=-5),fx((.84,.86),'SLAP',90,rot=5)],
'26b':[fx((.70,.84),'THOOM',300,rot=-5)],
'27a':[cap((.085,.07),'IT TURNED ITSELF IN.',size=78)],
'28a':[YELL((.50,.13),'WE WANT OUR MONEY!','n',66)],
'28b':[fx((.24,.22),'CLUNK',190,rot=-5)],
'29a':[fx((.50,.12),'FWUMP',380,rot=-4)],
'30a':[],'30b':[],
'31a':[fx((.24,.22),'STAMP',190,rot=-6)],
'31b':[SAY((.73,.15),"BUT I DON'T\nHAVE IT.",'s',62)],
'32a':[SAY((.70,.15),"THAT'S HOW WE KNOW\nIT'S YOURS.",'b',56)],
'32b':[SAY((.26,.20),"YOU'LL WANT\nA JOB, HON.",'b',62)],
'33a':[SAY((.73,.20),'I HAVE A JOB.','s',66)],
'33b':[SAY((.26,.22),'IT PAYS IN\nBURGERS.','b',64)],
'34a':[SAY((.25,.14),'AT LEAST WE\nSTILL HAVE THE RUG.','w',54)],
'34b':[SAY((.73,.19),"DON'T SAY THAT\nOUT LOUD.",'s',60)],
'35a':[BOX('-$4,000',112,(.60,.868))],
}
from trim import at as AT
def cover(C): C.sfx(AT(1000,370),'BANK RUN',470,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(AT(1000,665),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(AT(90,2620),'CHAPTER 20',size=74,dark=True)
FX={'00':[cover]}
