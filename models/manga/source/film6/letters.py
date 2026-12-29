"""SECOND OPINION, draft 2: every word, sound and impact line, panel by panel. Draft 3 has the notes on draft 2 in it. s Shrimp, g Salandra, a doctor, b surgeon, f psychiatrist, r rocket scientist, h hot dog vendor."""
import math,random
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k); RAIN=lambda n,seed=1,**k:('rain',n,dict(seed=seed,**k))
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07,vert=True),**k}; return('sfx',at,t,size,k)
RUSH=lambda at,r0=420,r1=2300,n=110,fill=K,**k:('focus',at,r0,r1,n,dict(fill=fill,**{'seed':5,'wd':12,**k}))
TICK=lambda at,r0,r1,n=30,**k:('ticks',at,r0,r1,n,{'fill':K,'wd':9,'sq':.62,**k})
fall_=lambda i=0,**k:('trail',f'u{i}',dict(tip=f'm{i}',rim=f'r{i}',**k))      # speed lines behind something that falls
def stars(P_):       # happy sparkles
    def go(C,w,h,PT):
        for x,y,r in P_:
            x*=w;y*=h; q=[]
            for i in range(8): a=i*math.pi/4; k=r if i%2==0 else r*.22; q.append(((x+k*math.cos(a))*C.k,(y+k*math.sin(a))*C.k))
            C.d.polygon(q,fill=Wh); C.d.line(q+q[:2],fill=K,width=5*C.k,joint='curve')
    return('fn',go)
def good():       # a note scribbled on the page, with an arrow to the line on the monitor
    def go(C,w,h,PT):
        P_=[(.73*w,.70*h),(.70*w,.60*h),(.63*w,.54*h),(.555*w,.515*h)]; q=[]
        for i in range(31): u=i/30; c=[(1-u)**3,3*u*(1-u)**2,3*u*u*(1-u),u**3]; q.append((sum(a*p[0] for a,p in zip(c,P_))*C.k,sum(a*p[1] for a,p in zip(c,P_))*C.k))
        x,y=q[-1]; X,Y=q[-4]; a=math.atan2(y-Y,x-X); head=[(x+38*C.k*math.cos(a),y+38*C.k*math.sin(a)),(x+46*C.k*math.cos(a+2.4),y+46*C.k*math.sin(a+2.4)),(x+46*C.k*math.cos(a-2.4),y+46*C.k*math.sin(a-2.4))]
        for col,wd in((Wh,44),(R,20)):
            C.d.line(q,fill=col,width=int(wd*C.k),joint='curve'); C.d.line(head+head[:2],fill=col,width=int((wd-14 if col==R else wd-10)*C.k),joint='curve'); C.d.polygon(head,fill=R)
        C.sfx((.76*w,.80*h),"THAT'S GOOD",150,rot=-5,fill=R,edge=K,halo=Wh,seed=4,jit=.05)
    return('fn',go)
L={
'1a':[RAIN(190,ln=(60,260)),cap((.09,.09),"I'D CAUGHT THE SHRIMP",size=62)],
'1b':[RAIN(60,2),jp((.90,.40),'コツ コツ',105)],
'2a':[RUSH((.5,.46),760,3000,150,seed=6,wd=20),cap((.09,.065),'WHO TURNED MY WIFE',size=78),cap((.30,.118),'INTO SPAGHETTI.',size=78),jp((.12,.44),'ドバァ',230)],
'3a':[cap((.06,.12),'BUT MY WIFE...',size=62)],
'3b':[RAIN(110,3),cap((.09,.10),'...WAS STILL SPAGHETTI.',size=74)],
'5a':[cap((.05,.06),'SO I TOOK HER TO THE BEST DOCTOR IN THE CITY.',size=52)],
'5b':[jp((.14,.32),'ピトッ',115)],
'5c':[b((.62,.12),'BREATHE IN.','a',size=62,tail=.4)],
'6a':[jp((.91,.44),'シーン',135,jit=.02)],
'6b':[b((.22,.76),'...BREATHE IN.','a',size=60,tail=.4)],
'6c':[b((.78,.82),'SHE NORMALLY\nLOVES BREATHING.','s',size=58,tail=.45)],
'7a':[b((.23,.27),"IT'S SERIOUS,\nDETECTIVE.",'a',size=60,tail=.45)],
'7b':[b((.24,.13),'YOUR WIFE...','a',size=68,tail=.45),b((.31,.86),'...IS SPAGHETTI.','a',size=96,tail=.35),jp((.90,.33),'ガーン',210)],
'8a':[b((.80,.72),'HOW LONG\nHAS SHE GOT?','s',size=56,tail=.45)],
'8b':[b((.20,.24),'IN THE FRIDGE?','a',size=58,tail=.45)],
'8c':[b((.27,.16),'THREE TO FOUR DAYS.','a',size=66,tail=.4)],
'9a':[cap((.09,.10),'THEN I GOT HER THE BEST SURGEONS',size=60)],
'9b':[cap((.10,.16),'IN THE COUNTRY.',size=62),jp((.90,.36),'ピッ ピッ',115,jit=.02)],
'11a':[b((.76,.13),'WE DID EVERYTHING\nWE COULD.','b',size=58,tail=.5)],
'11b':[b((.60,.87),'AND?','s',size=64,tail=.4)],
'11c':[b((.50,.88),'THE MEATBALL...','b',size=56,tail=.4)],
'12a':[b((.24,.76),'...IS GOING\nTO MAKE IT.','b',size=64,tail=.45)],
'12b':[fx((.66,.12),'BEEP.',170,rot=-6,fill=Wh),fx((.84,.22),'BEEP.',170,rot=6,fill=Wh)],
'13a':[cap((.05,.05),'I TRIED THE BEST PSYCHIATRIST IN THE WORLD.',size=52)],
'13b':[b((.20,.16),'AND HOW LONG...','f',size=56,tail=.45),b((.25,.84),'...HAVE YOU FELT\nLIKE SPAGHETTI?','f',size=62,tail=.4)],
'14a':[jp((.92,.44),'シーン',105,jit=.02)],
'14b':[jp((.12,.40),'グラッ',130)],
'14c':[fall_(fill=Wh,n=9,w=1.2),jp((.14,.30),'ヒュー',150)],
'14d':[TICK('m0',210,360,24,sq=.8),fx((.50,.86),'BOMF.',200,rot=-6)],
'15a':[b((.18,.30),'GOOD.','f',size=62,tail=.4),b((.80,.74),'GOOD.','f',size=62,tail=.4)],
'15b':[b((.26,.12),'LET IT OUT.','f',size=78,tail=.45),jp((.91,.42),'ジーン',150)],
'16a':[b((.20,.74),"WHAT'D SHE SAY?",'s',size=54,tail=.45)],
'16b':[b((.21,.27),'SHE SAYS YOU\nNEVER LISTEN.','f',size=58,tail=.45)],
'17a':[cap((.05,.06),'THAT LEFT THE SMARTEST PERSON ON EARTH.',size=54),jp((.93,.44),'カッ カッ',90)],
'17b':[b((.25,.24),'MEDICINE MIGHT NOT\nBE ABLE TO HELP YOU,\nBUT...','r',size=56,tail=.45)],
'18a':[b((.25,.12),'THIS...','r',kind='shout',size=92,tail=.4),fx((.40,.76),'IS ROCKET',330,rot=-5),fx((.54,.89),'SCIENCE!',400,rot=-5)],
'19a':[b((.79,.24),'AND THAT\nTURNS HER BACK?','s',size=56,tail=.45)],
'19b':[b((.16,.66),'OH, NO!','r',size=66,tail=.45)],
'19c':[b((.24,.13),"BUT SHE'D BE...",'r',size=60,tail=.45),b((.66,.85),'IN SPACE!','r',kind='shout',size=104,tail=.35)],
'20a':[jp((.09,.36),'ゴゴゴゴ',150,grow=.3)],
'20b':[b((.50,.86),'THREE!','r',kind='shout',size=60,tail=.3)],'20c':[b((.50,.14),'TWO!',None,kind='shout',size=60)],'20d':[b((.48,.86),'ONE!',None,kind='shout',size=60)],
'21a':[fx((.52,.89),'FWOOOOSH!',360,rot=-5),jp((.89,.30),'ドドドド',240,grow=.3)],
'22a':[],
'23a':[jp((.76,.74),'フワ フワ',120,jit=.02)],
'23b':[],
'23c':[TICK((.5,.62),430,640,26,span=(3.3,6.1),sq=.8),fx((.30,.14),'FUMP.',170,rot=-6,fill=Wh)],
'23d':[b((.56,.12),'HOW IS SHE?','r',size=60,tail=.45)],
'24a':[],
'24b':[jp((.88,.36),'ズルズルッ',110),fx((.46,.86),'SLUUURP!',190,rot=-6,fill=Wh)],
'24c':[jp((.92,.46),'モグモグ',85)],
'24d':[b((.74,.86),'...AL DENTE.','s',size=78,tail=.4)],
'25a':[cap((.05,.05),'FORTY EXPERTS. FORTY DIPLOMAS.',size=60),cap((.55,.83),'AND ALL I MANAGED TO GET\nWAS A STUPID HOT DOG.',size=60)],
'25b':[b((.60,.14),'ONE HOT DOG.','s',size=58,tail=.45)],
'26a':[b((.22,.26),'MY WIFE?\nTHEY GAVE HER...','s',size=54,tail=.5)],
'26b':[b((.80,.14),'...FOUR DAYS.',(.98,.02),size=56,tail=.3)],
'26c':[jp((.90,.40),'……',95,jit=0)],
'26d':[fx((.34,.84),'CLACK!',150,rot=-7,fill=Wh)],
'27a':[b((.22,.22),'I TOOK HER\nTO SURGEONS.','s',size=54,tail=.5)],
'28a':[b((.26,.78),'I PUT HER\nIN SPACE!','s',kind='shout',size=84,tail=.4)],
'28b':[jp((.10,.45),'ゴゴゴ',170,grow=.4),jp((.90,.45),'ゴゴゴ',170,grow=.4)],
'29a':[RUSH((.5,.62),700,3000,150,seed=6,wd=20),fx((.50,.92),'POOF!',470,rot=-5,fill=Wh,halo=K,edge=K),jp((.12,.30),'ボワン',240)],
'30a':[b((.25,.20),'NOBODY CAN TURN\nSPAGHETTI BACK\nINTO A WIFE.','s',size=54,tail=.5)],
'30b':[b((.50,.86),'REALLY?','g',size=66,tail=.4)],
'30c':[b((.62,.84),'YEAH. NOBODY.','s',size=62,tail=.4)],
'30d':[b((.78,.82),"IT JUST\nCAN'T BE DONE.",'s',size=58,tail=.45)],
'31a':[stars([(.14,.34,95),(.88,.30,75),(.92,.56,54),(.09,.60,58),(.80,.14,48)]),b((.24,.09),'WELL...','g',size=82,tail=.45),b((.52,.90),"...THAT'S DARN UNFORTUNATE.",'g',size=84,tail=.3)],
'35a':[jp((.55,.30),'ジーッ',140,jit=.02)],
'35b':[b((.80,.22),'WHAT?','h',size=66,tail=.45)],
'36a':[b((.80,.30),"IT'S NOT\nROCKET SCIENCE.",'h',size=62,tail=.45)],
'36b':[b((.60,.87),"IT'S JUST SPAGHETTI.",'h',size=80,tail=.35)],
'moon':[],
'eye':[stars([(.36,.285,95),(.655,.50,80),(.245,.375,40)]),b((.40,.88),"I'M GOING TO FIX YOU,\nSALANDRA.",'s',size=84,tail=.35)],
'drip':[jp((.86,.30),'ポロッ',130)],
'fall':[fall_(fill=Wh,n=7,w=1.),jp((.86,.34),'ヒュー',130)],
'splash':[TICK('hit0',300,640,26,sq=.8,fill=Wh,wd=11),fx((.74,.88),'PLIP.',300,rot=-6,fill=Wh,halo=K,edge=K),stars([(.16,.24,70),(.86,.18,54),(.07,.44,40)])],
'sc1':[b((.44,.84),'SCALPEL.','b',size=58,tail=.3)],
'sc2':[jp((.90,.40),'スッ',120)],
'sc3':[fx((.80,.80),'SNIP!',210,rot=-7),jp((.09,.40),'スパッ',125)],
'fk1':[b((.46,.84),'FORK.','b',size=58,tail=.3)],
'fk2':[jp((.90,.40),'スッ',120)],
'fk3':[fx((.80,.84),'TWIRL.',190,rot=-7),jp((.09,.42),'クルクル',110)],
'pm1':[b((.52,.86),'PARMESAN.','b',size=58,tail=.3)],
'pm2':[jp((.62,.20),'ドン',150,fill=R,halo=Wh)],
'pm3':[fx((.27,.90),'GRATE! GRATE!',250,rot=-6),jp((.91,.30),'ゴリゴリ',190)],
'mon':[fx((.20,.14),'BEEP.',170,rot=-6,fill=Wh),good()],
'thank':[b((.22,.70),'THANK GOODNESS.','s',size=62,tail=.45)],
'best':[b((.74,.78),"THE MEATBALL'S\nHER BEST FEATURE.",'s',size=60,tail=.45)],
'ror1':[b((.20,.13),'LOOK AT THIS\nRORSCHACH.','f',size=66,tail=.45)],
'ror2':[jp((.92,.42),'シーン',130,jit=.02)],
'ror3':[b((.18,.22),'HUH.','f',size=66,tail=.45),b((.74,.82),"THAT'S AN\nINTERESTING ANSWER.",'f',size=58,tail=.4)],
'huh':[jp((.12,.24),'？',260,fill=R,jit=0),b((.76,.86),"THAT'LL BE $3,000.",(1.04,.70),size=74,tail=.5)],
'ven1':[b((.27,.15),'AND WHAT ABOUT\nFOR YOUR WIFE?','h',size=68,tail=.45)],
'ven2':[jp((.13,.74),'シーン',115,jit=.02)],
'ven3':[b((.52,.87),'MY GOODNESS.','s',size=58,tail=.4)],
'dig':[b((.19,.17),'THEY SAVED...',(-.02,.02),size=54,tail=.3),fx((.80,.84),'SHLUP!',200,rot=-7),jp((.92,.30),'ズボッ',125)],
'lift':[b((.79,.86),'...A MEATBALL.',(1.02,.98),size=54,tail=.3),jp((.09,.40),'ズルズル',130)],
'toss':[fx((.36,.91),'FWOOP!',430,rot=-6),jp((.91,.62),'ブワッ',250)],
'sq1':[jp((.90,.36),'ギュッ',175)],
'sq2':[fx((.42,.92),'SQUIIIRT!',400,rot=-5),jp((.92,.30),'ブチュー',190)],
'what':[b((.20,.15),'WHAT?','s',kind='shout',size=104,tail=.45),jp((.92,.34),'！？',210,fill=R,jit=0)],
'letgo':[jp((.12,.40),'ポロッ',190)],
'dog1':[fall_(fill=Wh,n=9,w=1.),jp((.84,.36),'ヒュー',150)],
'dog2':[TICK((.5,.52),420,640,34),RUSH((.5,.5),760,1900,70,seed=2,wd=10,sq=.7),fx((.20,.74),'PLOP!',200,rot=-8)],
'sal':[b((.80,.22),'SALANDRA?','s',size=66,tail=.45)],
'miss':[b((.17,.80),"I'VE MISSED YOU\nSO MUCH!",'g',size=62,tail=.45)],
'here':[b((.82,.82),"I CAN'T BELIEVE\nYOU'RE HERE!",'s',size=62,tail=.4)],
'hands':[],
'37a':[],'0a':[]}
# places on whole pages are written for a 2000 x 2900 sheet; at() puts them on the print page
def title(C):
    C.sfx(at(1000,2560),'SECOND OPINION',310,rot=-3,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2780),'A SHRIMP DETECTIVE MYSTERY','talk',64,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,320),'SECOND OPINION',305,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,560),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 6',size=74,dark=True)
def end(C):
    C.sfx(at(1000,560),'THE END',300,rot=-3,fill=Wh,edge=K,halo=R,seed=3); (x0,y0),(x1,y1)=at(210,2460),at(1790,2800); C.d.rectangle([v*C.k for v in(x0,y0,x1,y1)],fill=Wh,outline=K,width=6*C.k)
    C.text(at(1000,2560),'From the mind of Ken Wheadon,\nThe Wonderful Town of Cranberry Hills','talk',62,K,gap=1.2); C.text(at(1000,2725),'Motion capture data from mocap.cs.cmu.edu,\ncreated with funding from NSF EIA-0196217.','talk',36,K,gap=1.25)
FX={'03':[title],'00':[cover],'45':[end]}
