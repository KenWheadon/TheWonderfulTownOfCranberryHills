"""ROOT CAUSE, chapter 8: every word, sound and impact line, panel by panel. Most words are the film's; the ones that are new are listed in COMIC-README.md. s Shrimp, k first officer, j second officer, n the noisy man, g burglar, t the bullet tree."""
import math,random
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k); RAIN=lambda n,seed=1,**k:('rain',n,dict(seed=seed,**k))
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07,vert=True),**k}; return('sfx',at,t,size,k)
RUSH=lambda at,r0=420,r1=2300,n=110,fill=K,**k:('focus',at,r0,r1,n,dict(fill=fill,**{'seed':5,'wd':12,**k}))
TICK=lambda at,r0,r1,n=30,**k:('ticks',at,r0,r1,n,dict(fill=K,**{'wd':9,'sq':.62,**k}))
fall_=lambda i=0,**k:('trail',f'u{i}',dict(tip=f'm{i}',rim=f'r{i}',**k))      # speed lines behind something that falls
def tear(C,w,h,PT):      # the drop itself, with a point, where the film has a round one
    if 'm0' not in PT: return
    (x,y),(X,Y)=PT['m0'][:2],PT['r0'][:2]; r=math.hypot(X-x,Y-y)*.44; y+=r*.2; q=[(x,y-r*2.6)]+[(x+r*math.cos(a),y+r*math.sin(a)) for a in[math.radians(-28+236*i/40) for i in range(41)]]; q=[(a*C.k,b_*C.k) for a,b_ in q]; C.d.polygon(q,fill=Wh); C.d.line(q+q[:2],fill=K,width=int(max(3,r*.13)*C.k),joint='curve'); C.d.arc([(x-r*.62)*C.k,(y-r*.62)*C.k,(x+r*.62)*C.k,(y+r*.62)*C.k],20,100,fill=K,width=int(max(3,r*.10)*C.k))
THUMP=lambda at,z=190,**k:fx(at,'THUMP.',z,**{'rot':-5,**k})
L={
'0a':[],
# ---- 1. the noise
'1a':[fx((.56,.80),'WOOOO!',330,rot=-4),jp((.92,.30),'ドドドド',190,grow=.3),fx((.17,.20),'LOUDER!',170,rot=-9)],
'1b':[cap((.05,.17),'FIRST, I GOT MY HAT BACK.',size=54),fx((.80,.60),'CLICK.',150,rot=6,fill=Wh),cap((.56,.13),"THAT WAS THE EASY PART.",size=54)],
'2a':[b((.36,.12),"HE'S OUT OF BULLETS!",'k',kind='shout',size=58,tail=.4),b((.74,.88),'WHAT DO WE DO?','k',size=62,tail=.35),fx((.80,.27),'BOOM BOOM',110,rot=7,fill=Wh)],
'2b':[b((.24,.26),'WHAT?!','j',kind='shout',size=104,tail=.4)],
'3a':[b((.76,.76),"THERE'S ONLY ONE PLACE\nTO GET MORE.",'s',size=54,tail=.3)],
'3b':[b((.29,.12),'THE BULLET TREE.','s',size=84,tail=.4)],
'4a':[b((.22,.15),'THE BULLET TREE?','k',size=56,tail=.4),b((.68,.36),"THAT'S A FAIRY TALE!",'k',kind='shout',size=58,tail=.35)],
'4b':[b((.72,.17),"WHO'S GOT\nA HAIRY TAIL?",'j',size=68,tail=.4),jp((.08,.34),'ジーッ',120,jit=.02)],
'5a':[jp((.90,.24),'クルッ',140)],
'5b':[b((.25,.80),"IT'S NOT HAIRY.",'s',size=66,tail=.4)],
'6a':[b((.31,.12),"HOLD HIM OFF\nTILL I'M BACK.",(.02,.40),size=62,tail=.35),jp((.90,.34),'ペロン',150)],
'6b':[b((.27,.18),'WITH WHAT?','k',size=68,tail=.4)],
'7a':[b((.22,.20),'FREEZE!','k',kind='shout',size=84,tail=.4)],
'7b':[jp((.88,.42),'ヘニャ',140)],
'7c':[fx((.50,.86),'WOOOO!',200,rot=-4)],
# ---- 2. the street
'8a':[cap((.09,.075),"I'D NEVER WALKED THIS STREET...",size=60)],
'8b':[cap((.07,.12),'...WITHOUT SHOOTING SOMEBODY.',size=60),fx((.74,.64),'CRUNCH.',150,rot=6,fill=Wh)],
'9a':[jp((.09,.36),'コソ コソ',110)],
'9b':[b((.24,.14),'FREEZE.','s',size=74,tail=.4),jp((.90,.24),'ギクッ',130)],
'10a':[b((.74,.84),'BANG.','s',size=92,tail=.35)],
'10b':[jp((.88,.26),'……',95,jit=0)],
'10c':[jp((.88,.34),'ペタ ペタ',95)],
'11a':[b((.17,.32),'DID YOU JUST...','g',size=54,tail=.4),b((.80,.76),'...SAY BANG?','g',size=60,tail=.4)],
'11b':[b((.80,.66),'GIVE IT\nA MINUTE.','s',size=60,tail=.4)],
'11c':[cap((.05,.09),'A MINUTE LATER.',size=50),jp((.93,.48),'リーン',110,jit=.02)],
'11d':[b((.18,.50),"I'M...",'g',size=58,tail=.4),b((.80,.60),'...GONNA GO.','g',size=60,tail=.4)],
'12a':[jp((.10,.42),'タタタ',130)],
'12b':[b((.24,.13),'HEY, FELLAS!','g',kind='shout',size=76,tail=.4),fx((.56,.86),"HE'S OUT!",330,rot=-5)],
'13a':[cap((.09,.075),'THE CITY COULD LIVE WITHOUT ME...',size=62),cap((.48,.90),'...FOR ONE NIGHT.',size=62)],
# ---- 3. the woods
'14a':[cap((.09,.07),'NOBODY FINDS THE BULLET TREE.',size=62),cap((.09,.125),'YOU FIND TREES.',size=62),cap((.42,.905),'AND YOU ASK QUESTIONS.',size=62)],
'15a':[b((.24,.17),'YOU A BULLET TREE?','s',size=60,tail=.4)],
'15b':[jp((.90,.46),'シーン',120,jit=.02)],
'15c':[b((.74,.16),'HOW ABOUT YOU?','s',size=62,tail=.4)],
'16a':[b((.26,.12),'AND YOU, KID?','s',size=66,tail=.4)],
'16b':[jp((.90,.46),'シーン',105,jit=.02)],
'17a':[],
'17b':[cap((.05,.15),'FOUR HUNDRED TREES.',size=60),cap((.58,.86),'NOBODY TALKED.',size=60)],
'18a':[b((.76,.20),'OVER HERE,\nYOU IDIOT.',(.99,.52),size=66,tail=.5)],
'18b':[b((.36,.89),'ONE OF THEM CRACKED.','s',size=78,tail=.35)],
'19a':[b((.27,.10),'WELL, WELL.','t',size=78,tail=.4),b((.58,.91),'LOOK WHO NEEDS SOMETHING.','t',size=70,tail=.25)],
# ---- 4. the tree
'20a':[b((.20,.13),'TEN YEARS.','t',size=66,tail=.4),b((.78,.87),'NOT ONE LETTER.','t',size=70,tail=.4)],
'20b':[b((.25,.80),"I'M NOT\nA LETTER GUY.",'s',size=62,tail=.4)],
'21a':[b((.34,.20),'I USED TO BE DRIPPING\nWITH AMMUNITION.',(.98,.04),size=54,tail=.2)],
'21b':[fx((.62,.86),'PLIP.',140,rot=-6,fill=Wh)],
'21c':[b((.27,.13),'NOW LOOK AT ME.','t',size=66,tail=.4)],
'22a':[jp((.92,.44),'シワ シワ',90)],
'22b':[jp((.10,.30),'スッ',140)],
'22c':[fx((.46,.18),'PFFT.',180,rot=-6)],
'22d':[TICK((.5,.5),230,340,22),fx((.60,.18),'PLOP.',150,rot=6,fill=Wh)],
'23a':[b((.78,.74),'WHO DID THIS\nTO YOU?','s',size=62,tail=.4)],
'23b':[b((.20,.17),'HOW SHOULD\nI KNOW?','t',size=58,tail=.4),b((.79,.84),"IT'S IN MY ROOTS.",'t',size=60,tail=.4)],
'23c':[b((.74,.88),"I CAN'T BEND DOWN.",'t',size=62,tail=.4)],
'24a':[b((.66,.86),"I'LL GET TO THE BOTTOM OF THIS.",'s',size=58,tail=.4),jp((.90,.40),'ザック ザック',110)],
'24b':[b((.39,.21),'WIPE YOUR FEET!','t',kind='shout',size=78,tail=.4)],
# ---- 5. down
'25a':[cap((.09,.38),'I DUG PAST THE DIRT.',size=60),cap((.09,.62),'PAST THE ROCKS.',size=60),cap((.09,.885),'PAST LUNCH.',size=60)],
'26a':[THUMP((.24,.26),200)],
'26b':[b((.77,.18),'YOU HEAR THAT?','s',size=62,tail=.4),THUMP((.20,.86),130,fill=Wh)],
'26c':[b((.17,.20),"I'VE HEARD\nNOTHING ELSE",'t',size=60,tail=.4),b((.66,.835),'ALL NIGHT!','t',kind='shout',size=100,tail=.35)],
'27a':[b((.63,.895),"YOU'RE A POTTED PLANT.",'s',size=74,tail=.7),THUMP((.24,.42),190,fill=Wh)],
'28a':[b((.74,.76),"WE DON'T TALK ABOUT IT.",'t',size=54,tail=.4)],
'28b':[b((.30,.09),'IT WAS FULL OF WATER.',(.52,.0),size=62,tail=.3),b((.66,.22),'THEN THE NOISE STARTED.',(.80,.0),size=62,tail=.7),THUMP((.80,.42),180)],
'29a':[],
'29b':[jp((.90,.36),'ドン',170)],
'29c':[fx((.50,.86),'WOOOO!',150,rot=-5)],
'30a':[b((.73,.17),'THE NOISE SHAKES THE POT.',(.99,.70),size=52,tail=.3),THUMP((.22,.80),150)],
'30b':[b((.27,.15),'THE POT GOES DRY.',(.01,.50),size=56,tail=.3)],
'30c':[b((.70,.87),'THE TREE GOES DRY.',(.99,.60),size=56,tail=.3)],
'31a':[RUSH((.5,.45),700,3000,150,seed=6,wd=20),b((.36,.10),'IT WAS A NOISE COMPLAINT','s',size=72,tail=.45),fx((.51,.89),'THE WHOLE TIME.',240,rot=-4),jp((.89,.34),'ガーン',220)],
'32a':[b((.72,.12),"I CAN'T STOP HIM\nWITHOUT BULLETS.",'s',size=60,tail=.4)],
'32b':[b((.50,.85),"I CAN'T GROW BULLETS\nWITHOUT WATER.",'t',size=52,tail=.35)],
'32c':[b((.52,.14),'ONE DROP WOULD DO.',(.40,-.02),size=54,tail=.2)],
'33a':[b((.76,.26),'HAVE YOU TRIED CRYING?',(.70,.0),size=56,tail=.3)],
'33b':[jp((.91,.44),'ピクッ',110)],
'33c':[b((.27,.84),"I'M A DETECTIVE.",'s',size=74,tail=.4)],
'34a':[b((.72,.17),'THINK OF SOMETHING SAD.',(.60,.0),size=58,tail=.3),THUMP((.20,.80),120,fill=Wh)],
'34b':[b((.79,.74),'THAT MIME.','s',size=60,tail=.4)],
'34c':[cap((.05,.08),'LITERALLY ONE CHAPTER AGO.',size=52),jp((.90,.54),'シーン',120,jit=.02)],
'35a':[('fn',tear),b((.36,.90),'HE NEVER SAID GOODBYE.','s',size=74,tail=.35)],
'36a':[('trail','u0',dict(tip='m0',rim='r0',fill=Wh,n=5,ghosts=0)),('fn',tear),jp((.86,.44),'ポロッ',140)],
'36b':[fx((.70,.22),'PLINK.',190,rot=-6,fill=Wh)],
'36c':[fx((.26,.80),'PING!',230,rot=-6)],
# ---- 6. one
'37a':[('trail','u0',dict(tip='m0',rim='r0',fill=K,n=5)),jp((.88,.36),'ヒュー',140)],
'37b':[b((.79,.10),'ONE.',(.99,.02),size=64,tail=.25),b((.77,.24),"THAT'S ALL\nI'VE GOT.",(.99,.14),size=60,tail=.2),b((.70,.91),'SO MAKE IT COUNT.',(.99,.80),size=66,tail=.2)],
'38a':[b((.25,.18),'ONE.','s',size=84,tail=.4)],
'38b':[jp((.92,.46),'シーン',105,jit=.02)],
'38c':[b((.75,.88),'CLOSE ENOUGH.','t',size=66,tail=.4)],
'39a':[fx((.78,.74),'CLACK!',150,rot=-6,fill=Wh)],
'39b':[b((.74,.15),'WHERE ARE YOU GOING?','t',size=58,tail=.4)],
'39c':[b((.30,.88),"THERE'S BEEN\nA NOISE COMPLAINT.",'s',size=70,tail=.35)],
# ---- 7. one night
'40a':[fx((.24,.55),'DUN!',250,rot=-6)],
'40b':[fx((.77,.72),'DUN DUN!',210,rot=5)],
'40c':[fx((.50,.86),'DUN DUN DUUUN!',270,rot=-4)],
'41a':[b((.27,.11),'I WAS GONE...','s',size=76,tail=.45),b((.66,.30),'...ONE NIGHT.','s',size=92,tail=.4)]}
# places on whole pages are written for a 2000 x 2900 sheet; at() puts them on the print page
def title(C):
    C.sfx(at(1000,2540),'ROOT CAUSE',400,rot=-3,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2780),'A SHRIMP DETECTIVE MYSTERY','talk',64,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,320),'ROOT CAUSE',400,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,580),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 8',size=74,dark=True)
def end(C):
    (x0,y0),(x1,y1)=at(210,2590),at(1790,2860); C.d.rectangle([v*C.k for v in(x0,y0,x1,y1)],fill=Wh,outline=K,width=6*C.k)
    C.text(at(1000,2670),'From the mind of Ken Wheadon,\nThe Wonderful Town of Cranberry Hills','talk',52,K,gap=1.2); C.text(at(1000,2800),'Motion capture data from mocap.cs.cmu.edu,\ncreated with funding from NSF EIA-0196217.','talk',34,K,gap=1.25)
FX={'03':[title],'00':[cover],'41':[end]}
