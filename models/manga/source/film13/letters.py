"""SMOKING GUN, chapter 13: every word, sound and impact line, panel by panel. s Shrimp Detective, f Mr. Finley, dad mum teen kid the crabs, e Dry Eye Eel, m Manhole Man."""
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
L={
'1a':[cap((.09,.075),'IT WAS A QUIET MORNING.',size=64),('cloud',(.80,.36),70,8,3),('cloud',(.84,.30),100,9,5),('cloud',(.90,.225),140,9,7),cap((.36,.875),'THEN SOMETHING STARTED BURNING.',size=64)],
'2a':[cap((.09,.075),'IT WAS SOMEBODY.',size=64)],
'3a':[SAY((.40,.13),"SIR. YOU'RE ON FIRE.",'s',66)],
'3b':[SAY((.25,.20),"YOU'RE IN\nMY SPOT.",'f',68)],
'3c':[cap((.06,.08),'IT WAS THE LAST PARKING SPACE IN TOWN.',size=58)],
'4a':[SAY((.44,.12),'DOES IT HURT?','s',62),SAY((.70,.86),"IT'S QUITE COZY.",'f',62)],
'4b':[SAY((.50,.82),'SOMEBODY SET\nYOU ON FIRE.','s',56)],
'4c':[SAY((.30,.20),'I DID.','f',66)],
'4d':[SAY((.75,.20),"THAT'S ARSON.",'s',72)],
'5a':[SAY((.60,.12),'ON WHAT?','f',62),SAY((.42,.86),'ON YOU.','s',62)],
'5b':[SAY((.68,.80),"YOU'RE UNDER ARREST\nFOR BEING ON FIRE.",'s',64)],
'5c':[SAY((.35,.84),'IS THIS ABOUT\nTHE GO-KART?','f',56)],
'5d':[SAY((.74,.82),'NO.','s',72)],
'6a':[flash(150),fx((.60,.86),'BANG!',430,rot=-6)],
'6b':[('trail','b1',dict(tip='b0',rim='br',fill=K,n=5,ghosts=0)),jp((.90,.30),'ヒュン',130)],
'7a':[fx((.27,.80),'FSSST.',210,rot=-6,fill=Wh)],
'7b':[jp((.90,.42),'!?',210,vert=False)],
'7c':[SAY((.26,.20),'WAS THAT\nFOR ME?','f',62)],
'8a':[RUSH((.40,.45),620,2400,110,K,wd=13),fx((.60,.85),'BANG!',430,rot=5)],
'8b':[jp((.10,.40),'スッ',130)],
'9a':[fx((.27,.18),'SHLORP.',200,rot=-6)],
'9b':[jp((.90,.42),'……',110,jit=0)],
'9c':[fx((.26,.80),'SLUUURP!',210,rot=-7,fill=Wh)],
'10a':[SAY((.27,.22),'SMOOTH.','f',74)],
'10b':[SAY((.72,.16),'THAT WAS EVIDENCE.','s',62)],
'10c':[fx((.76,.80),'FWOOP.',140,rot=-5,fill=Wh),SAY((.24,.18),"I'M LATE.",'f',72)],
'11a':[SAY((.25,.17),"YOU'RE IN\nMY WAY.",'f',72)],
'11b':[fx((.60,.87),'VROOOOM!',300,rot=-5)],
'12a':[SH((.28,.115),'PULL OVER!','s',88),SH((.72,.27),'WHERE?!','f',92),fx((.50,.90),'VRRRRRRRR!',270,rot=-4)],
'13a':[fx((.28,.83),'CLUNK!',210,rot=-6),SAY((.47,.60),'OW.',(.62,.97),58,tail=.8)],
'13b':[jp((.92,.42),'ブロロロ',130)],
'13c':[jp((.90,.40),'ゼェゼェ',130)],
'14a':[flash(150,0),fx((.45,.86),'BANG!',360,rot=-6)],
'14b':[('trail','b1',dict(tip='b0',rim='br',fill=K,n=5,ghosts=0)),SAY((.27,.13),'EXCUSE ME.','f',74),fx((.26,.88),'SKRRRT!',240,rot=-6,fill=Wh)],
'15a':[('trail','b1',dict(tip='b0',rim='br',fill=K,n=5,ghosts=0)),cap((.05,.08),'IT KEPT GOING.',size=56)],
'15b':[SAY((.36,.11),'FAMILY. I GOT BAD NEWS.','dad',62)],
'15c':[SAY((.74,.16),"THERE'S NO FOOD.",'dad',62)],
'16a':[('trail','b1',dict(tip='b0',rim='br',fill=K,n=5,ghosts=0)),SAY((.68,.13),'WHAT ARE WE GONNA EAT?','kid',58)],
'16b':[RUSH('hit',620,2300,110,Wh,wd=13),fx((.55,.13),'SHLORP!',330,rot=-5)],
'17a':[fx((.20,.30),'SHLORP!',170,rot=-6),fx((.46,.36),'SHLORP!',160,rot=5),fx((.71,.32),'SHLORP!',150,rot=-4),fx((.88,.40),'SHLOP.',100,rot=6),SAY((.62,.70),"DAD? THERE'S FOOD.",'p3',66),SAY((.24,.83),'...MINE.','p0',72)],
'18a':[SAY((.62,.14),"THAT'S ON HIM.",'s',66)],
'18b':[SH((.74,.17),'ANY SPOTS\nOPEN?','f',66)],
'18c':[jp((.90,.40),'ギロッ',140)],
'19a':[SAY((.72,.17),"HE'LL BE BACK.",'s',60)],
'19b':[fx((.25,.82),'CLUNK!',190,rot=-6),SAY((.90,.60),'OW.',(.74,.95),58,tail=.8)],
'19c':[flash(150,0),fx((.62,.86),'BANG!',360,rot=-6)],
'20a':[('trail','b1',dict(tip='b0',rim='br',fill=K,n=5,ghosts=0)),cap((.05,.08),"HE WAS THERE. THEN HE WASN'T.",size=54)],
'20b':[SAY((.26,.17),'FINALLY.\nEYE DROPS.','e',66)],
'20c':[jp((.90,.40),'プルプル',130)],
'21a':[('trail','b1',dict(tip='b0',rim='br',fill=K,n=5,ghosts=0))],
'21b':[RUSH('hit',760,2500,120,Wh,wd=14),fx((.50,.13),'SPLURP!',380,rot=-5)],
'22a':[fx((.81,.445),'PLIP.',130,rot=5,fill=Wh),SAY((.42,.80),'STILL DRY.','e',84)],
'23a':[SAY((.66,.14),'ALSO ON HIM.','s',66)],
'23b':[SAY((.30,.84),'TWO LEFT.','s',64)],
'23c':[SH((.27,.24),"I'VE BEEN\nROUND TWICE!",'f',62)],
'24a':[fx((.24,.80),'CLUNK!',170,rot=-6),SAY((.90,.62),'OW.',(.70,.97),58,tail=.8)],
'24b':[SAY((.74,.22),'EXCUSE ME.','m',62)],
'24c':[SAY((.62,.10),'THAT IS THE THIRD TIME TODAY.','m',60)],
'25a':[flash(150),fx((.40,.87),'BANG!',380,rot=-6)],
'25b':[RUSH((.42,.42),520,2100,90,K,wd=11),fx((.27,.37),'CLANG!',300,rot=-6)],
'26a':[RUSH('top',860,2600,120,K,wd=13),fx((.40,.90),'KA-CLONNNG!',290,rot=-5)],
'27a':[('trail','g0',dict(tip='g0',rim='gr',to='g1',fill=Wh,n=5,ghosts=0)) if 0 else jp((.77,.44),'ゴロゴロ',120),SAY((.62,.13),'MY HAT.','m',70)],
'27b':[jp((.08,.36),'ズズズ',150)],
'27c':[cap((.05,.84),'HE KEPT COMING.',size=58)],
'28a':[cap((.42,.07),'AND COMING.',size=58),jp((.92,.34),'ズズズズ',150)],
'28b':[fx((.52,.17),'POP!',300,rot=-6)],
'29a':[jp((.90,.38),'ヒュウウ',150)],
'29b':[SAY((.26,.20),'OH!','f',84)],
'29c':[SH((.45,.26),'A SPACE!','f',84)],
'30a':[RUSH((.52,.60),900,2600,120,K,wd=13),SH((.66,.13),'FINALLY!',(.53,.62),110,tail=.45)],
'31a':[('cloud',(.62,.66),60,8,3),('cloud',(.66,.52),85,8,5),('cloud',(.70,.34),110,9,7),SAY((.66,.12),'HE PARKED.','s',66)],
'31b':[SAY((.44,.09),'NOBODY PARKS IN THERE.','m',56),SAY((.48,.44),'HOW DEEP\nIS IT?','s',56),SAY((.66,.88),"I'M SEVEN METERS LONG.\nI'VE NEVER TOUCHED THE BOTTOM.",'m',52)],
'32a':[flash(150),SAY((.52,.12),"LET'S FIND OUT.",'s',62),fx((.72,.86),'BANG!',320,rot=-6)],
'32b':[jp((.48,.42),'シーン',130,jit=.02)],
'32c':[jp((.48,.42),'シーン……',110,jit=.02)],
'33a':[SAY((.27,.12),'NO SPLAT.','s',66),SAY((.74,.86),'NOPE.','m',66)],
'33b':[SAY((.72,.82),"WHAT'S DOWN THERE?",'s',62)],
'34a':[SAY((.27,.16),"NOBODY'S\nEVER ASKED.",'m',66)],
'34b':[cap((.05,.07),'A MAN WAS ON FIRE. NOBODY ASKED.',size=54),cap((.05,.87),'FOUR CRABS TURNED INTO LUNCH. NOBODY ASKED.',size=54)],
'35a':[SAY((.50,.80),'SOMEBODY SHOULD GET\nTO THE BOTTOM OF THIS.',(.19,.50),74,tail=.5)]}
def title(C):
    C.sfx(at(1000,2430),'SMOKING GUN',345,rot=-3,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2730),'A SHRIMP DETECTIVE MYSTERY','talk',64,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,330),'SMOKING GUN',345,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,600),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 13',size=74,dark=True)
FX={'02':[title],'00':[cover]}
