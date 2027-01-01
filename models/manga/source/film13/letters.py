"""SMOKING GUN, chapter 13: every word, sound and impact line, panel by panel. s Shrimp Detective, f Mr. Finley, dad mum teen kid the crabs (p0 to p3 as heaps), e Dry Eye Eel."""
import math,random
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k)
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07,vert=True),**k}; return('sfx',at,t,size,k)
RUSH=lambda at,r0=420,r1=2300,n=110,fill=K,**k:('focus',at,r0,r1,n,dict(fill=fill,**{'seed':5,'wd':12,**k}))
TICK=lambda at,r0,r1,n=24,**k:('ticks',at,r0,r1,n,dict(fill=K,**{'wd':9,**k}))
def flash(z=150,streak=1,to=None,stop=0,fan=(0,)):
    """the shot: a line to where he aims, or through a point of the picture (to), and the star at the muzzle. stop=1: the line ends at that point, at what it hits. fan: one line for each shot, turned by so many degrees"""
    def f(C,w,h,PT):
        if 'gun' not in PT: return
        (x,y),(X,Y)=PT['gun'][:2],PT[to or 'aim'][:2]; D=math.hypot(X-x,Y-y) or 1; c,q=(X-x)/D,(Y-y)/D; c0,q0=c,q
        if streak:
          for o,wd,col in((0,15,Wh),(0,8,R)):
            for an in fan:
                L=D if stop else max(w,h)*1.6; an=math.radians(an); c,q=c0*math.cos(an)-q0*math.sin(an),q0*math.cos(an)+c0*math.sin(an); C.d.polygon([(v*C.k,u*C.k) for v,u in((x-q*wd,y+c*wd),(x+q*wd,y-c*wd),(x+c*L+q*wd*1.6,y+q*L-c*wd*1.6),(x+c*L-q*wd*1.6,y+q*L+c*wd*1.6))],fill=col)
        c,q=c0,q0; C.burst((x+c*z*.35,y+q*z*.35),z*.42,z*1.25,11,3,Wh,K,7,core=R)
    return('fn',f)
SAY=lambda at,t,who,size=60,**k:b(at,t,who,**{'size':size,'tail':.4,**k})
SH=lambda at,t,who,size=70,**k:SAY(at,t,who,size,kind='shout',**k)
STAR=lambda k,z=60:('fn',lambda C,w,h,PT:C.burst((PT[k][0]+z*.55,PT[k][1]-z*.55),z*.20,z*1.1,4,3,Wh,K,5))
TR=lambda **k:('trail','b1',dict(tip='b0',rim='br',fill=K,n=5,ghosts=0))
L={
'1a':[cap((.09,.075),'IT WAS A QUIET MORNING.',size=64),('cloud',(.80,.36),70,8,3),('cloud',(.84,.30),100,9,5),('cloud',(.90,.225),140,9,7),cap((.36,.875),'THEN SOMEONE STARTED BURNING.',size=64)],
'3b':[SAY((.28,.18),"SIR, YOU'RE\nON FIRE.",'s',72)],
'3c':[SAY((.25,.22),"YOU'RE IN\nMY SPOT.",'f',72)],
'4a':[SAY((.30,.13),'THERE ARE LOTS OF SPOTS.','s',62)],
'4b':[SAY((.36,.13),"THIS ONE'S THE CLOSEST.",'f',62)],
'5a':[SAY((.27,.24),'TIME FOR ANOTHER\nLOOP AROUND.','f',60)],
'5b':[SAY((.32,.12),'DOES THE FIRE HURT?','s',62),jp((.93,.4735),'ブロロロ',120)],
'5c':[SAY((.72,.20),"IT'S QUITE\nCOZY.",'f',66)],
'6a':[fx((.52,.84),'VROOOOM!',230,rot=-5)],
'6b':[jp((.08,.40),'シーン',110,jit=.02)],
'6c':[fx((.66,.86),'VRRRRRR!',210,rot=4)],
'7a':[fx((.42,.86),'SKRRRT!',280,rot=-6,fill=Wh)],
'7b':[SAY((.72,.20),'DID SOMEBODY\nSET YOU ON FIRE?','s',58)],
'7c':[SAY((.24,.24),'I KIND\nOF DID.','f',72)],
'8a':[SAY((.70,.19),"WELL, THAT'S KIND OF ARSON.",'s',54)],
'8b':[SAY((.24,.22),"AND YOU'RE\nIN MY SPOT.",'f',68)],
'9a':[SAY((.54,.13),'YOU MIGHT HAVE HEARD WHAT I DO TO CRIMINALS.','s',54)],
'9b':[SAY((.64,.13),'SOUNDS LIKE ANOTHER LOOP AROUND TO ME.','f',56),fx((.52,.87),'VROOOOM!',300,rot=-5)],
'10a':[jp((.92,.40),'ブロロロ',120)],
'10b':[SAY((.83,.80),'THESE ARE MY\nLAST SEVEN.',None,60)],
'10c':[fx((.27,.90),'VRRRRRR!',180,rot=-5)],
'11a':[flash(150,to='cig',stop=1),fx((.40,.86),'BANG!',400,rot=-6)],
'11b':[TR(),jp((.07,.40),'スッ',120)],
'11c':[fx((.24,.74),'SHLORP!',220,rot=-6)],
'12a':[RUSH('noodle',760,2900,130,K,wd=14),fx((.50,.89),'SLUUUUUURP!',330,rot=-5,grow=.25)],
'13a':[SH((.34,.17),"HEY, YOU CAN'T JUST\nEAT MY BULLETS!",'s',62)],
'13b':[SAY((.25,.20),"I CAN IF\nI'M HUNGRY.",'f',72)],
'14a':[flash(110,to='cig',stop=1),fx((.40,.86),'BANG!',360,rot=-6)],
'14b':[TR()],
'14c':[RUSH('noodle',900,2900,120,K,wd=13),fx((.30,.86),'SLUUUURP!',300,rot=-5)],
'15a':[SAY((.29,.20),"THANKS FOR THE FOOD, BUT\nI'M GOING TO BE LATE.",'f',54)],
'15b':[('cloud',(.24,.80),62,8,3),('cloud',(.33,.90),84,9,5),('cloud',(.47,.94),58,8,7),('cloud',(.15,.74),40,8,4),fx((.70,.17),'SKRRRRRRT!',250,rot=-5,fill=Wh)],
'15c':[SH((.42,.19),'NO TIME TO PARK.\nGOTTA DRIVE INSIDE.','f',56)],
'16a':[SAY((.76,.15),'I JUST NEED\nA CLEAN SHOT.','s',58)],
'16b':[SAY((.76,.13),"DAD, I'M HUNGRY.",'kid',60)],
'16c':[SAY((.72,.19),"WELL, I'VE GOT BAD NEWS.\nWE DON'T GOT FOOD.",'dad',54)],
'17a':[SAY((.42,.13),'WHAT ARE WE GOING TO EAT?','teen',62)],
'17b':[jp((.93,.20),'ギロッ',130)],
'18a':[flash(170,fan=(-15,-5,5,15)),fx((.30,.11),'BANG!',300,rot=-9,seed=3),fx((.70,.20),'BANG!',340,rot=6,seed=5),fx((.30,.78),'BANG!',380,rot=-6,seed=7),fx((.66,.905),'BANG!',430,rot=5,seed=9)],
'19a':[RUSH('hit',620,2300,110,Wh,wd=13),fx((.27,.84),'SHLORP!',230,rot=-5)],
'19b':[fx((.27,.80),'SHLORP!',190,rot=-6),fx((.74,.80),'SHLORP!',200,rot=5,seed=4)],
'19c':[fx((.26,.26),'SHLOP.',150,rot=-5)],
'20a':[SAY((.44,.14),"WE'RE ALL FOOD.",'p0',84)],
'21a':[fx((.30,.17),'SLUUUURP!',220,rot=-5,fill=Wh)],
'21b':[SAY((.27,.16),'OOH, THEY\nLOOK DELICIOUS.','f',60)],
'22a':[jp((.88,.22),'ギロッ',230)],
'23a':[SAY((.34,.12),'FAMILY CANNIBALISM IS A CRIME.','s',58)],
'23b':[fx((.78,.20),'SLURP.',150,rot=-4,fill=Wh)],
'23c':[SAY((.74,.40),"BUT YOU'RE ALREADY\nSPAGHETTI. SO I GUESS\nTHAT'S FINE.",'s',52)],
'24a':[fx((.80,.66),'CLICK.',110,rot=-5,fill=Wh)],
'25a':[SAY((.42,.13),'DRY EYE EEL, DID YOU SEE WHERE THAT\nFISH-HEADED BUSINESSMAN WENT?','s',54)],
'25b':[b((.82,.24),'WHAT DID HE\nLOOK LIKE?',(.72,.52),size=58,tail=.4)],
'25c':[SAY((.74,.24),'HE WAS ON FIRE\nAND IN A GO-KART.','s',54)],
'26a':[jp((.90,.42),'・・・',170,jit=0)],
'26c':[jp((.90,.42),'ゴソゴソ',120)],
'27a':[SH((.50,.86),'HE HAS A GUN!','s',68)],
'27b':[flash(90,to='chest',stop=1),fx((.52,.88),'BANG!',330,rot=-6)],
'27c':[RUSH('hit',900,2900,120,Wh,wd=14),fx((.50,.93),'SPLURP!',250,rot=-5)],
'28b':[SAY((.27,.17),'OH, THEY WERE\nJUST EYE DROPS.','s',60)],
'29a':[fx((.15,.52),'PLIP.',150,rot=5,fill=Wh)],
'29b':[STAR('eye',75),STAR('eye2',75),SAY((.54,.87),'JUSTICE HAS NEVER BEEN CLEARER.','s',64)],
'30a':[SAY((.84,.34),'UH OH. OUT\nOF BULLETS.',None,58)],
'30b':[jp((.93,.42),'・・・',130,jit=0)],
'31a':[SAY((.50,.13),'WELL, ENOUGH JUSTICE HAS BEEN\nSERVED TODAY ANYWAY.','s',74)]}
def title(C):
    C.sfx(at(1000,2430),'SMOKING GUN',345,rot=-3,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2730),'A SHRIMP DETECTIVE MYSTERY','talk',64,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,330),'SMOKING GUN',345,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,600),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 13',size=74,dark=True)
FX={'02':[title],'00':[cover]}
