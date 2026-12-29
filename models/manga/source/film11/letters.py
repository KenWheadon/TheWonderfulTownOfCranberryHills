"""JOY RIDE, chapter 11: every word, sound and impact line, panel by panel. s Shrimp Detective, w Salandra, o whoever runs the ride."""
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
L={
'1a':[cap((.09,.09),'LAST MONTH, MY WIFE WAS SPAGHETTI.',size=64),cap((.09,.83),'SHE TOOK IT WELL.',size=64),cap((.40,.89),'STILL, I OWED HER A NIGHT OUT.',size=64)],
'2a':[],
'3a':[SAY((.21,.15),'ONE NICE EVENING.','w',64)],
'3b':[SAY((.24,.20),'NO CLUES.\nNO SHOOTING.','w',62),SAY((.78,.80),'NO CRIMES.','w',76)],
'3c':[SAY((.25,.82),'NO CRIMES.','s',70)],
'4a':[SAY((.76,.80),'PROMISE?','w',74)],
'4b':[SAY((.24,.18),'I PROMISE.','s',74)],
'4c':[jp((.90,.42),'チラッ',150)],
'5a':[cap((.09,.075),"FIRST, THE FERRIS WHEEL.",size=64)],
'6a':[SAY((.27,.13),'ENJOY THE RIDE, FOLKS.','o',60)],
'6b':[],
'6c':[fx((.80,.84),'CLUNK.',160,rot=-6,fill=Wh)],
'7a':[SAY((.27,.13),'WHAT A VIEW!','w',68)],
'7b':[SAY((.25,.15),'ARE YOU LOOKING, DEAR?','w',58)],
'7c':[SAY((.77,.82),"I'M LOOKING.",'s',66)],
'8a':[cap((.05,.08),'IT WENT UP.',size=62),jp((.92,.42),'ギギギ',110)],
'8b':[cap((.05,.08),'IT CAME DOWN.',size=62)],
'8c':[cap((.05,.08),'IT WENT UP AGAIN.',size=62)],
'9a':[SAY((.40,.10),'HOW LONG HAS THIS THING BEEN HERE?','s',56),SAY((.80,.26),'SINCE MAY.','o',58)],
'9b':[SAY((.23,.20),'JUST GOING\nAROUND.','o',60),SAY((.78,.82),'NO PLACE TO BE.','o',60)],
'9c':[jp((.90,.40),'ピクッ',130)],
'10a':[SAY((.76,.14),"THAT'S LOITERING.",'s',66),SAY((.22,.86),'SHRIMP.','w',66)],
'10b':[SAY((.70,.10),"AND THAT'S...",'s',84)],
'11a':[('fn',flash(150)[1]),SAY((.24,.11),'...A CRIME.','s',74),fx((.62,.84),'BANG!',330,rot=-6)],
'11b':[jp((.90,.36),'!?',220,vert=False),jp((.12,.40),'ギクッ',130)],
'12a':[RUSH((.52,.45),760,2600,120,Wh,wd=14),fx((.50,.11),'SHLORP!',400,rot=-5)],
'13a':[fx((.26,.18),'FLOP.',190,rot=-6,fill=Wh)],
'13b':[fx((.24,.82),'CLACK!',170,rot=-5)],
'14a':[fx((.50,.88),'WHIRRRRR!',250,rot=-5)],
'14b':[SAY((.23,.15),'YOU PROMISED.','w',66),SAY((.74,.86),'HE WAS LOITERING.','s',62)],
'15a':[('trail','u0',dict(tip='m0',rim='r0',fill=Wh,n=5,ghosts=2)),fx((.78,.22),'PING!',230,rot=8,fill=Wh)],
'15b':[fx((.27,.82),'CRACK!',290,rot=-6)],
'16a':[fx((.50,.88),'RUMBLE RUMBLE',250,rot=-4),jp((.90,.30),'ゴロゴロ',200,grow=.25)],
'17a':[fx((.30,.84),'CRUNCH!',300,rot=-6)],
'17b':[SAY((.26,.88),'I CAN SEE OUR HOUSE.','w',62)],
'18a':[('cloud',(.10,.70),260,9,2),('cloud',(.90,.68),290,9,4),('cloud',(.62,.80),230,9,6),('cloud',(.32,.82),250,9,8),RUSH((.5,.55),900,2600,130,Wh,wd=16),fx((.50,.15),'CRASH!',520,rot=-6)],
'19a':[jp((.92,.40),'シーン',130,jit=.02),fx((.24,.80),'CLICK.',120,rot=-5,fill=Wh)],
'19b':[SAY((.23,.13),'THAT WAS LOVELY.','w',62),SAY((.22,.88),'ROLLER COASTER?','w',62)],
'20a':[cap((.09,.075),'THEN, THE ROLLER COASTER.',size=64)],
'21a':[SAY((.36,.10),'WALLETS, PHONES AND\nJEWELRY IN THE BOX!','o',58,kind='shout')],
'21b':[],
'21c':[jp((.91,.42),'ピクッ',130)],
'22a':[SAY((.27,.17),'HANDS UP,\nEVERYBODY!','o',70,kind='shout')],
'22b':[SAY((.25,.10),'WHEEE!','w',72,kind='shout')],
'23a':[fx((.24,.60),'CLACK CLACK CLACK',130,rot=-22,fill=Wh)],
'23b':[SAY((.73,.13),'HE TOOK THEIR WALLETS.','s',56),SAY((.70,.89),'THEN HE SAID "HANDS UP."','s',56)],
'24a':[jp((.92,.32),'シーン',140,jit=.02)],
'24b':[SAY((.74,.12),"THAT'S A ROBBERY.",'s',62),SAY((.29,.89),"IT'S A ROLLER COASTER.",'w',58)],
'25a':[SAY((.24,.78),"AND THAT'S...",'s',66)],
'25b':[SAY((.76,.78),"PLEASE DON'T.",'w',66)],
'25c':[jp((.90,.36),'スッ',150)],
'26a':[('fn',flash(150)[1]),SAY((.70,.10),'...A CRIME!','s',92,kind='shout'),fx((.52,.87),'BANG!',470,rot=-6),jp((.10,.42),'ゴオオオ',190,grow=.3)],
'27a':[RUSH((.5,.5),620,2300,110,Wh,wd=13),fx((.50,.14),'SPLURP!',330,rot=-5)],
'27b':[fx((.24,.80),'CLACK!',180,rot=-5)],
'28a':[fx((.55,.84),'ZOOOOOM!',270,rot=-6)],
'28b':[SAY((.24,.10),'WHEEEEE!','w',84,kind='shout'),SAY((.72,.88),'IT WAS A ROBBERY.','s',62)],
'29a':[jp((.90,.30),'!!',210,vert=False)],
'29b':[SAY((.78,.24),'OH.','w',70)],
'29c':[SAY((.78,.24),'OH.','s',70)],
'30a':[SAY((.40,.14),'WHEEEEEEE!','w',92,kind='shout')],
'31a':[('trail','u0',dict(tip='m0',rim='r0',fill=Wh,n=7,ghosts=0)),fx((.27,.84),'FLUMP!',290,rot=-6)],
'31b':[SAY((.27,.12),'TWO RIDES. TWO CRIMES.','w',56),SAY((.75,.87),"IT'S A BAD PARK.",'s',62)],
'32a':[cap((.09,.075),'LAST, A NICE QUIET GAME.',size=64)],
'33a':[SAY((.24,.15),'I WANT HIM.',(-.01,.40),66,tail=.4)],
'33b':[jp((.80,.14),'キラッ',130,vert=False)],
'33c':[SAY((.24,.12),'NO CRIMES.\nJUST A GAME.','w',56),SAY((.74,.88),'JUST A GAME.','s',62)],
'34a':[SAY((.70,.13),'FIVE BUCKS,','o',62)],
'34b':[SAY((.52,.86),'AND ONE OF THESE LITTLE GUYS GOES HOME!',(.99,.86),52,tail=.2)],
'34c':[SAY((.50,.86),"AND IF I\nDON'T PAY?",'s',54)],
'34d':[SAY((.52,.86),'NOBODY\nGOES HOME.','o',56)],
'35a':[SAY((.26,.82),"THAT'S KIDNAPPING.",'s',62)],
'35b':[jp((.88,.42),'……',110,jit=0)],
'35c':[SAY((.66,.10),"AND THAT'S A CRIME.",'s',70)],
'36a':[fx((.25,.78),'BANG!',230,rot=-6)],
'36b':[fx((.74,.24),'BANG!',270,rot=5)],
'36c':[fx((.24,.18),'BANG!',330,rot=-5)],
'37a':[fx((.50,.085),'DING DING DING!',250,rot=-3),SAY((.50,.915),'IT SAID "EVERYTHING."',(.02,.95),80,tail=.2)],
'38a':[('trail','u0',dict(tip='m0',rim='r0',fill=Wh,n=7,ghosts=0)),fx((.24,.14),'WINNER!',210,rot=-6)],
'38b':[fx((.76,.17),'FWUMP.',190,rot=6,fill=Wh)],
'38c':[SAY((.27,.80),'PERFECT.','s',78)],
'39a':[SAY((.25,.12),"OH, HE'S GOT A LABEL.",'w',56)],
'39b':[],
'39c':[SAY((.26,.80),'OH, MY\nGOODNESS.','w',64)],
'40a':[SAY((.52,.11),'I THINK THIS WAS MADE WITH CHILD LABOR.','w',54)],
'40b':[jp((.90,.44),'ピクッ',130)],
'40c':[SAY((.25,.12),"AND THAT'S...",'s',76)],
'41a':[SAY((.34,.095),'...A CRIME.','w',110,tail=.45)],
'42a':[('fn',flash(170)[1]),fx((.52,.84),'BANG!',430,rot=-6)],
'42b':[jp((.88,.32),'!?',260,vert=False)],
'43a':[RUSH((.55,.48),900,2600,130,Wh,wd=16),fx((.52,.89),'SHLORP!',430,rot=-5)],
'44a':[('cloud',(.735,.560),62,8,3),('cloud',(.800,.535),88,8,5),('cloud',(.885,.500),120,9,7),jp((.12,.36),'キュン',210,fill=R,edge=K,halo=Wh,w2=.06)]}
def title(C):
    C.sfx(at(1000,2470),'JOY RIDE',520,rot=-3,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2780),'A SHRIMP DETECTIVE MYSTERY','talk',64,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,330),'JOY RIDE',520,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,640),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 11',size=74,dark=True)
FX={'02':[title],'00':[cover]}
