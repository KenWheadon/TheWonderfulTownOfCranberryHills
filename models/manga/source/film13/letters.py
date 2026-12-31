"""SMOKING GUN, chapter 13: every word, sound and impact line, panel by panel. s Shrimp Detective, f Mr. Finley, dad mum teen kid the crabs (p0 to p3 as heaps), e Dry Eye Eel."""
import math,random
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k)
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07,vert=True),**k}; return('sfx',at,t,size,k)
RUSH=lambda at,r0=420,r1=2300,n=110,fill=K,**k:('focus',at,r0,r1,n,dict(fill=fill,**{'seed':5,'wd':12,**k}))
TICK=lambda at,r0,r1,n=24,**k:('ticks',at,r0,r1,n,dict(fill=K,**{'wd':9,**k}))
def flash(z=150,streak=1):
    """the shot: a line to where he aims, and the star at the muzzle"""
    def f(C,w,h,PT):
        if 'gun' not in PT: return
        (x,y),(X,Y)=PT['gun'][:2],PT['aim'][:2]; D=math.hypot(X-x,Y-y) or 1; c,q=(X-x)/D,(Y-y)/D; L=max(w,h)*1.6
        if streak:
            for o,wd,col in((0,15,Wh),(0,8,R)): C.d.polygon([(v*C.k,u*C.k) for v,u in((x-q*wd,y+c*wd),(x+q*wd,y-c*wd),(x+c*L+q*wd*1.6,y+q*L-c*wd*1.6),(x+c*L-q*wd*1.6,y+q*L+c*wd*1.6))],fill=col)
        C.burst((x+c*z*.35,y+q*z*.35),z*.42,z*1.25,11,3,Wh,K,7,core=R)
    return('fn',f)
SAY=lambda at,t,who,size=60,**k:b(at,t,who,**{'size':size,'tail':.4,**k})
SH=lambda at,t,who,size=70,**k:SAY(at,t,who,size,kind='shout',**k)
STAR=lambda k,z=60:('fn',lambda C,w,h,PT:C.burst((PT[k][0]+z*.55,PT[k][1]-z*.55),z*.20,z*1.1,4,3,Wh,K,5))
TR=lambda **k:('trail','b1',dict(tip='b0',rim='br',fill=K,n=5,ghosts=0))
L={
'1a':[cap((.09,.075),'IT WAS A QUIET MORNING.',size=64),('cloud',(.80,.36),70,8,3),('cloud',(.84,.30),100,9,5),('cloud',(.90,.225),140,9,7),cap((.36,.875),'THEN SOMETHING STARTED BURNING.',size=64)],
'2a':[cap((.09,.075),'IT WAS SOMEBODY.',size=64)],
'4a':[SAY((.30,.16),"SIR, YOU'RE ON FIRE.",'s',72)],
'4b':[SAY((.25,.20),"YOU'RE IN\nMY SPOT.",'f',72)],
'5b':[SAY((.30,.13),'THERE ARE LOTS OF SPOTS.','s',62)],
'5c':[SAY((.27,.22),"THIS ONE'S\nTHE CLOSEST.",'f',64)],
'6a':[SAY((.27,.24),'TIME FOR ANOTHER\nLOOP AROUND.','f',60)],
'6b':[SAY((.32,.12),'DOES IT HURT?','s',64),jp((.93,.42),'ブロロ',120)],
'6c':[SAY((.72,.20),"IT'S QUITE\nCOZY.",'f',66)],
'7a':[fx((.52,.84),'VROOOOM!',230,rot=-5)],
'7b':[jp((.90,.40),'シーン',110,jit=.02)],
'7c':[fx((.66,.86),'VRRRRRR!',210,rot=4)],
'8a':[fx((.42,.86),'SKRRRT!',280,rot=-6,fill=Wh)],
'8b':[SAY((.72,.20),'DID SOMEBODY\nSET YOU ON FIRE?','s',58)],
'8c':[SAY((.24,.24),'I DID.','f',72)],
'9a':[SAY((.72,.17),"WELL, THAT'S ARSON.",'s',64)],
'9b':[SAY((.27,.22),"AND YOU'RE\nIN MY SPOT.",'f',64)],
'9c':[SAY((.60,.85),"YOU'RE UNDER ARREST FOR\nSETTING YOURSELF ON FIRE.",'s',64)],
'10a':[SAY((.27,.22),'OH. ANOTHER\nLOOP AROUND.','f',66)],
'10b':[fx((.52,.87),'VROOOOM!',300,rot=-5)],
'11a':[jp((.92,.40),'ブロロロ',120)],
'11b':[fx((.76,.80),'CLICK.',120,rot=-5,fill=Wh)],
'11c':[fx((.32,.86),'VRRRRRR!',230,rot=-5)],
'12a':[flash(150),fx((.60,.86),'BANG!',430,rot=-6)],
'12b':[TR(),jp((.10,.40),'スッ',130)],
'13a':[fx((.27,.18),'SHLORP!',240,rot=-6)],
'13b':[jp((.90,.42),'・・・',170,jit=0)],
'14a':[fx((.30,.17),'SLUUU',260,rot=-6,fill=Wh)],
'14b':[RUSH('noodle',560,2500,130,K,wd=14),fx((.52,.90),'UUUURP!',400,rot=-5,grow=.25)],
'15a':[SAY((.26,.24),'MM, YUM...\nTHOSE NOODLES\nWERE SMOOTH.','f',62)],
'15b':[SH((.62,.17),"HEY, YOU CAN'T JUST\nEAT MY BULLETS!",'s',54)],
'15c':[SAY((.26,.22),"YOU'RE STILL\nIN MY SPOT.",'f',66)],
'16a':[fx((.78,.84),'FWOOP.',150,rot=-5,fill=Wh)],
'16b':[flash(150,0),fx((.44,.86),'BANG!',400,rot=-6)],
'17a':[fx((.26,.80),'SHLORP!',200,rot=-6)],
'17b':[fx((.27,.18),'SLUUURP!',200,rot=-5,fill=Wh)],
'17c':[SAY((.28,.17),"I'M GOING\nTO BE LATE.",'f',66)],
'18a':[fx((.40,.90),'SKRRRRRRT!',240,rot=-6,fill=Wh)],
'18b':[SH((.42,.17),'NO TIME TO PARK,\nJUST GOTTA DRIVE INSIDE!','f',56)],
'19a':[jp((.92,.36),'ブロロロ',120)],
'19b':[SAY((.36,.11),"FAMILY, I'VE GOT BAD NEWS.",'dad',62)],
'19c':[SAY((.72,.17),"WE CAN'T AFFORD\nANY FOOD.",'dad',62)],
'20a':[SAY((.50,.13),'WELL, WHAT ARE WE GOING TO EAT?','kid',64)],
'20b':[jp((.90,.42),'ギロッ',140)],
'21a':[flash(170),fx((.30,.11),'BANG!',300,rot=-9,seed=3),fx((.70,.20),'BANG!',340,rot=6,seed=5),fx((.30,.78),'BANG!',380,rot=-6,seed=7),fx((.66,.905),'BANG!',430,rot=5,seed=9)],
'22a':[RUSH('hit',620,2300,110,Wh,wd=13),fx((.27,.84),'SHLORP!',230,rot=-5)],
'22b':[fx((.27,.88),'SHLORP!',190,rot=-6),fx((.74,.88),'SHLORP!',200,rot=5,seed=4)],
'22c':[fx((.26,.20),'SHLOP.',150,rot=-5)],
'23a':[SAY((.44,.17),"WE'RE ALL FOOD.",'p0',92)],
'24a':[fx((.34,.17),'SLUUUURP!',230,rot=-5,fill=Wh)],
'24b':[SAY((.27,.16),'THAT LOOKS\nDELICIOUS.','f',62)],
'25a':[jp((.88,.22),'ギロッ',230)],
'26a':[fx((.76,.42),'SLURP.',110,rot=-4,fill=Wh)],
'26b':[SAY((.64,.86),'CHILD NEGLECT IS A CRIME.','s',68)],
'27a':[fx((.76,.80),'CLICK.',120,rot=-5,fill=Wh)],
'28a':[SAY((.42,.12),'YO, DRY EYE EEL, WHERE DID THAT FISH-HEADED\nBUSINESSMAN ON FIRE GO?','s',54)],
'28b':[SAY((.62,.86),'YOU KNOW, THE ONE\nIN THE GO-KART?','s',64)],
'29a':[jp((.90,.42),'・・・',170,jit=0)],
'29c':[jp((.90,.42),'ゴソゴソ',120)],
'30b':[SH((.62,.85),'OH MY GOD, IS THAT A GUN?!','s',62)],
'31a':[flash(160),fx((.56,.87),'BANG!',400,rot=-6)],
'31b':[RUSH('hit',760,2500,120,Wh,wd=14),fx((.60,.89),'SPLURP!',330,rot=-5)],
'32b':[SAY((.27,.17),'OH. EYE DROPS.','s',68)],
'33a':[fx((.24,.30),'PLIP.',150,rot=5,fill=Wh)],
'33b':[STAR('eye',75),STAR('eye2',75),SAY((.54,.87),'JUSTICE HAS NEVER BEEN CLEARER.','s',64)],
'34b':[jp((.90,.42),'・・・',170,jit=0)],
'35a':[SAY((.50,.13),'WELL, ENOUGH JUSTICE\nHAS BEEN SERVED TODAY.','s',84)]}
def title(C):
    C.sfx(at(1000,2430),'SMOKING GUN',345,rot=-3,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2730),'A SHRIMP DETECTIVE MYSTERY','talk',64,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,330),'SMOKING GUN',345,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,600),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 13',size=74,dark=True)
FX={'02':[title],'00':[cover]}
