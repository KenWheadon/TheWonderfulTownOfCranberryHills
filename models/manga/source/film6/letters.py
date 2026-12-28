"""SECOND OPINION: every word, sound and impact line, panel by panel. s Shrimp, g Salandra, a doctor, b surgeon, f psychiatrist, r rocket scientist, h hot dog vendor."""
import math,random
from PIL import Image,ImageDraw
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255); B=(24,98,222)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k); RAIN=lambda n,seed=1:('rain',n,dict(seed=seed))
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07,vert=True),**k}; return('sfx',at,t,size,k)
def bang(word,at,size,rot,ja,jat,js,n=130,r0=330,r1=2300,burst=95,gun='gun',**k):
    return [('focus','hit',r0,r1,n,dict(fill=K,seed=4,wd=17))]+([('burst',gun,burst*.42,burst*1.5,12,dict(core=R,w=6))] if burst else [])+[jp(jat,ja,js,seed=7),fx(at,word,size,rot=rot,**k)]
SPEED=lambda at,r0=420,n=110,**k:('focus',at,r0,2300,n,dict(fill=K,seed=5,wd=12,**k))
def curl(C,x,y,L,seed=0,w=9,sw=1.):       # a curl of smoke, drawn: white with an ink edge
    P=[]
    for i in range(46): u=i/45; P.append((x+(math.sin(u*8+seed)*.13*u**1.1+math.sin(u*17+seed*2)*.02*u)*L*sw,y-u*L,w*(1-u)**.6*(.6+.9*u)+1.5))
    for c,e in((K,7),(Wh,0)):
        for (a,b_,r),(a2,b2,r2) in zip(P,P[1:]):
            for q in range(5): v=q/5; X=a+(a2-a)*v; Y=b_+(b2-b_)*v; r_=r+(r2-r)*v+e; C.d.ellipse([(X-r_)*C.k,(Y-r_)*C.k,(X+r_)*C.k,(Y+r_)*C.k],fill=c)
def smoke(at,L_,**k): return('fn',lambda C,w,h,PT:[curl(C,x*w if not isinstance(at,str) else PT[at][0],y*h if not isinstance(at,str) else PT[at][1],L_*h,i,**k) for i,(x,y) in enumerate(at if not isinstance(at,str) else [(0,0)])])
def stars(P_):       # happy sparkles
    def go(C,w,h,PT):
        for x,y,r in P_:
            x*=w;y*=h; q=[]
            for i in range(8): a=i*math.pi/4; k=r if i%2==0 else r*.22; q.append(((x+k*math.cos(a))*C.k,(y+k*math.sin(a))*C.k))
            C.d.polygon(q,fill=Wh); C.d.line(q+q[:2],fill=K,width=5*C.k,joint='curve')
    return('fn',go)
def poof(x,y,r):
    return('fn',lambda C,w,h,PT:C.cloud((x*w,y*h),r,9,3))
L={
'1a':[RAIN(90),cap((.045,.05),"I'D CAUGHT THE SHRIMP",size=58),cap((.09,.145),'WHO TURNED MY WIFE INTO SPAGHETTI.',size=58)],
'1b':[RAIN(45,2),cap((.05,.82),'BUT MY WIFE...',size=58)],
'2a':[cap((.05,.04),'...WAS STILL SPAGHETTI.',size=74)],
'3a':[b((.27,.86),"I'M GOING TO FIX YOU,\nSALANDRA.",'s',size=60,tail=.45)],
'3b':[jp((.92,.42),'シーン',130,jit=.02)],
'4a':[cap((.04,.05),'SO I TOOK HER TO THE BEST DOCTOR IN THE CITY.',size=54)],
'4b':[b((.20,.20),'BREATHE IN.','a',size=60,tail=.45)],
'5a':[jp((.92,.40),'シーン',120,jit=.02)],
'5b':[b((.20,.22),'...BREATHE IN.','a',size=58,tail=.45)],
'5c':[b((.78,.78),'SHE DOES THIS.','s',size=56,tail=.45)],
'6a':[b((.22,.24),"IT'S SERIOUS,\nDETECTIVE.",'a',size=58,tail=.45)],
'6b':[b((.23,.13),'YOUR WIFE...','a',size=64,tail=.45),b((.73,.89),'...IS SPAGHETTI.','a',size=86,tail=.4),jp((.93,.30),'ガーン',180)],
'7a':[b((.76,.80),'HOW LONG\nHAS SHE GOT?','s',size=58,tail=.45)],
'7b':[b((.22,.24),'IN THE FRIDGE?','a',size=56,tail=.45)],
'7c':[b((.72,.84),'THREE TO FOUR DAYS.','a',size=60,tail=.45)],
'8a':[cap((.05,.04),'THEN I GOT HER THE BEST SURGEONS',size=66),cap((.32,.10),'IN THE COUNTRY.',size=66),jp((.92,.24),'ピッ　ピッ',110,jit=.02)],
'9a':[b((.80,.24),'SCALPEL.','b',size=60,tail=.45),jp((.08,.44),'スッ',100)],
'9b':[b((.80,.24),'FORK.','b',size=60,tail=.45),jp((.08,.44),'スッ',100)],
'9c':[b((.80,.24),'PARMESAN.','b',size=60,tail=.45),jp((.08,.44),'スッ',100)],
'10a':[b((.74,.17),'WE DID EVERYTHING\nWE COULD.','b',size=56,tail=.5)],
'10b':[b((.62,.88),'AND?','s',size=60,tail=.4)],
'10c':[b((.42,.89),'THE MEATBALL...','b',size=52,tail=.4)],
'11a':[b((.24,.80),'...IS GOING\nTO MAKE IT.','b',size=62,tail=.45)],
'11b':[fx((.62,.13),'BEEP.',120,rot=-4,fill=Wh),fx((.82,.22),'BEEP.',120,rot=4,fill=Wh)],
'12a':[cap((.04,.05),'I TRIED THE BEST PSYCHIATRIST IN THE WORLD.',size=54)],
'12b':[b((.20,.20),'AND HOW LONG...','f',size=54,tail=.45),b((.23,.82),'...HAVE YOU FELT\nLIKE SPAGHETTI?','f',size=58,tail=.45)],
'13a':[jp((.90,.42),'シーン',100,jit=.02)],
'13b':[jp((.90,.40),'ポロッ',110)],
'13c':[b((.20,.12),'GOOD.','f',size=60,tail=.45),b((.18,.36),'GOOD.','f',size=60,tail=.45),b((.72,.90),'LET IT OUT.','f',size=68,tail=.45)],
'14a':[b((.22,.76),'WHAT DID SHE SAY?','s',size=52,tail=.5)],
'14b':[b((.22,.24),'SHE SAYS YOU\nNEVER LISTEN.','f',size=56,tail=.5)],
'14c':[jp((.92,.42),'ボー',110,jit=.02)],
'14d':[b((.24,.74),'...WHAT?','s',size=60,tail=.5)],
'15a':[cap((.04,.05),'THAT LEFT THE SMARTEST PERSON ON EARTH.',size=54),jp((.93,.24),'カッカッ',90)],
'15b':[b((.21,.22),"MEDICINE CAN'T\nHELP HER,\nDETECTIVE!",'r',size=52,tail=.45)],
'16a':[b((.24,.10),'THIS...','r',kind='shout',size=90,tail=.4),fx((.40,.72),'IS ROCKET',300,rot=-5),fx((.52,.87),'SCIENCE!',380,rot=-5)],
'17a':[b((.77,.20),'AND THAT\nTURNS HER BACK?','s',size=54,tail=.45)],
'17b':[b((.22,.30),'OH, NO!','r',size=66,tail=.45)],
'17c':[b((.22,.18),"BUT SHE'D BE...",'r',size=56,tail=.45),b((.715,.84),'IN SPACE!','r',kind='shout',size=88,tail=.35)],
'18a':[b((.17,.11),'THREE!','r',kind='shout',size=62,tail=.15),b((.27,.26),'TWO!','r',kind='shout',size=62,tail=.25),b((.36,.41),'ONE!','r',kind='shout',size=62,tail=.6)],
'18b':[jp((.09,.46),'ゴゴゴゴ',150,grow=.3)],
'19a':[fx((.47,.88),'FWOOOOSH!',330,rot=-5),jp((.90,.36),'ドドドド',210,grow=.3)],
'20a':[],
'21a':[jp((.92,.40),'フワフワ',110,jit=.02)],
'21b':[b((.80,.14),'HOW IS SHE?','r',size=62,tail=.45)],
'22a':[fx((.80,.72),'SLURP',150,rot=-7,fill=Wh)],
'22b':[jp((.90,.44),'モグモグ',90)],
'22c':[b((.76,.84),'...AL DENTE.','s',size=70,tail=.45)],
'23a':[cap((.04,.05),'FORTY EXPERTS. FORTY DIPLOMAS.',size=58),cap((.60,.90),'I GOT A HOT DOG.',size=58)],
'23b':[b((.43,.12),'ONE HOT DOG.','s',size=54,tail=.45)],
'24a':[b((.21,.20),'I TOOK HER\nTO A DOCTOR.','s',size=52,tail=.5)],
'24b':[b((.21,.20),'HE GAVE HER\nFOUR DAYS.','s',size=52,tail=.5)],
'24c':[jp((.90,.40),'……',90,jit=0)],
'24d':[fx((.24,.80),'CLACK',110,rot=-6,fill=Wh)],
'25a':[b((.21,.20),'I TOOK HER\nTO SURGEONS.','s',size=52,tail=.5)],
'25b':[b((.22,.20),'THEY SAVED...','s',size=52,tail=.5),b((.84,.84),'...A MEATBALL.','s',size=52,tail=.4)],
'25c':[fx((.78,.24),'SQUIRT',150,rot=6,fill=Wh)],
'26a':[b((.22,.18),'I PUT HER\nIN SPACE!','s',kind='shout',size=62,tail=.45)],
'26b':[poof(.27,.52,300),fx((.27,.52),'POOF',210,rot=-6,fill=Wh)],
'27a':[b((.23,.17),'NOBODY CAN TURN\nSPAGHETTI BACK\nINTO A WIFE.','s',size=50,tail=.55)],
'27b':[b((.83,.80),'NOBODY.','s',size=58,tail=.45)],
'27c':[b((.83,.80),"IT CAN'T\nBE DONE.",'s',size=54,tail=.45)],
'28a':[stars([(.14,.30,90),(.88,.24,70),(.92,.52,50),(.09,.56,54),(.80,.12,44)]),b((.24,.08),'OH...','g',size=78,tail=.5),b((.60,.91),'SHRIMP DETECTIVE!','g',size=92,tail=.35)],
'29a':[b((.24,.84),"I'VE MISSED YOU\nSO MUCH!",'g',size=64,tail=.45)],
'29b':[b((.22,.15),'WHAT?','s',size=74,tail=.5),jp((.92,.60),'ポトッ',130)],
'30a':[b((.76,.20),'SALANDRA?','s',size=64,tail=.45)],
'30b':[b((.72,.88),"I CAN'T BELIEVE\nYOU'RE HERE!",'s',size=70,tail=.45)],
'31a':[],
'31b':[jp((.93,.34),'ジーッ',120,jit=.02)],
'32a':[b((.78,.30),'WHAT?','h',size=60,tail=.5)],
'32b':[b((.78,.78),"IT'S NOT\nROCKET SCIENCE.",'h',size=56,tail=.5)],
'32c':[b((.70,.88),"IT'S JUST SPAGHETTI.",'h',size=70,tail=.45)],
'33a':[],'0a':[]}
# places on whole pages are written for a 2000 x 2900 sheet; at() puts them on the print page
def title(C):
    C.sfx(at(1000,2440),'SECOND OPINION',296,rot=-4,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2700),'A SHRIMP DETECTIVE MYSTERY','talk',66,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,275),'SECOND OPINION',296,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,580),'A SHRIMP DETECTIVE MYSTERY','talk',78,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 6',size=74,dark=True)
def end(C):
    C.sfx(at(1000,560),'THE END',300,rot=-3,fill=Wh,edge=K,halo=R,seed=3); (x0,y0),(x1,y1)=at(210,2460),at(1790,2800); C.d.rectangle([v*C.k for v in(x0,y0,x1,y1)],fill=Wh,outline=K,width=6*C.k)
    C.text(at(1000,2560),'From the mind of Ken Wheadon,\nthe wonderful town of Cranberry Hills','talk',62,K,gap=1.2); C.text(at(1000,2725),'Motion capture data from mocap.cs.cmu.edu,\ncreated with funding from NSF EIA-0196217.','talk',36,K,gap=1.25)
FX={'02':[title],'00':[cover],'33':[end]}
