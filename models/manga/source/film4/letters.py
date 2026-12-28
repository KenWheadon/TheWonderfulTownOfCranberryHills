"""ANGEL HAIR, draft 2: every word, sound and impact line, panel by panel. s Shrimp, e Chief Eel, c the clown, l the client, d Dennis the moth, w Eye Witness."""
import math
from PIL import Image,ImageDraw
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k); RAIN=lambda n,seed=1:('rain',n,dict(seed=seed))
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07,vert=True),**k}; return('sfx',at,t,size,k)
def bang(word,at,size,rot,ja,jat,js,n=130,r0=520,r1=2700,burst=130,gun='gun',**k):
    return [('focus','hit',r0,r1,n,dict(fill=K,seed=4,wd=17)),('burst',gun,burst*.42,burst*1.5,12,dict(core=R,w=6)),jp(jat,ja,js,seed=7),fx(at,word,size,rot=rot,**k)]
F=lambda col,at=(.5,.46),r0=700,n=130,**k:('focus',at,r0,3000,n,{**dict(fill=col,seed=6,wd=17),**k})      # speed lines on a flat ground
fall=lambda *I,**k:[('trail',f'u{i}',dict(tip=f'm{i}',rim=f'r{i}',seed=n,**{**dict(fill=Wh),**k})) for n,i in enumerate(I)]      # behind something that falls
land=lambda at=(.5,.40),r0=380,r1=600,sq=.62:[('ticks',at,r0,r1,34,dict(fill=K,wd=9,sq=sq)),('focus',at,r0*1.9,2200,70,dict(fill=K,seed=2,wd=10,sq=sq))]      # round something that has just landed
SPEED=lambda at,r0=420,n=110,**k:('focus',at,r0,2300,n,dict(fill=K,seed=5,wd=12,**k))
def sweat(*I):       # drops of sweat, drawn: x, y, length, lean in degrees
    def f(C,w,h,PT):
        for x,y,l,q in I:
            q=math.radians(q); P=[]
            for i in range(41): t=i/40*2*math.pi; u=(1-math.cos(t))/2; X=.42*l*math.sin(t)*u**1.3*1.25; Y=l*(u*1.5-.75); P.append((x*w+X*math.cos(q)-Y*math.sin(q),y*h+X*math.sin(q)+Y*math.cos(q)))
            P=[(a*C.k,b_*C.k) for a,b_ in P]; C.d.polygon(P,fill=Wh); C.d.line(P+P[:2],fill=K,width=int(7*C.k),joint='curve')
    return('fn',f)
def curl(C,x,y,L,seed=0,w=9,sw=1.):       # a curl of smoke, drawn: white with an ink edge
    P=[]
    for i in range(46): u=i/45; P.append((x+(math.sin(u*8+seed)*.13*u**1.1+math.sin(u*17+seed*2)*.02*u)*L*sw,y-u*L,w*(1-u)**.6*(.6+.9*u)+1.5))
    for c,e in((K,7),(Wh,0)):
        for (a,b_,r),(a2,b2,r2) in zip(P,P[1:]):
            for q in range(5): v=q/5; X=a+(a2-a)*v; Y=b_+(b2-b_)*v; r_=r+(r2-r)*v+e; C.d.ellipse([(X-r_)*C.k,(Y-r_)*C.k,(X+r_)*C.k,(Y+r_)*C.k],fill=c)
def smoke(at,L_,**k): return('fn',lambda C,w,h,PT:[curl(C,x*w if not isinstance(at,str) else PT[at][0],y*h if not isinstance(at,str) else PT[at][1],L_*h,i,**k) for i,(x,y) in enumerate(at if not isinstance(at,str) else [(0,0)])])
L={
'0a':[],
'1a':[RAIN(130),cap((.09,.10),'SOME CASES\nCOME TO YOU.',size=60)],
'1b':[RAIN(30,2),cap((.07,.74),'THIS ONE...',size=54)],
'1c':[cap((.34,.80),'...WAS ALREADY HOME.',size=52)],
'2a':[b((.36,.13),'HONEY.','s',size=60,tail=.45),b((.80,.17),"I'M HOME.",'s',size=64,tail=.5)],
'2b':[],
'2c':[jp((.86,.44),'シーン',130,jit=.02,fill=K,edge=Wh)],
'3a':[cap((.09,.08),"SHE DIDN'T ANSWER.",size=68)],
'4a':[cap((.60,.07),'IT WAS OBVIOUS\nSHE WAS MAD.',size=56)],
'4b':[cap((.04,.10),'SO I GAVE HER SPACE.',size=56)],
'4c':[cap((.04,.76),'ELEVEN DAYS, IN FACT.',size=56),cap((.565,.80),'BUT NOTHING CHANGED.',size=56)],
'5a':[b((.77,.84),"YOU'VE BARELY\nTOUCHED YOUR FOOD.",'s',size=56,tail=.55)],
'5b':[jp((.13,.40),'コロッ',110)],
'5c':[*fall(0),jp((.84,.36),'ヒュー',120)],
'5d':[*land((.5,.52),330,520),fx((.80,.72),'PLOP!',190,rot=-7)],
'6a':[b((.72,.52),'WAIT...','s',size=66,tail=.4)],
'6b':[b((.47,.83),"IT'S NOT LIKE YOU\nTO DROP A MEATBALL.",'s',size=54,tail=.4)],
'6c':[jp((.88,.40),'ジーッ',100,jit=.02,fill=K,edge=Wh)],
'6d':[SPEED('s',620,120),b((.66,.86),"YOU'RE SPAGHETTI.",'s',size=82,tail=.4),jp((.90,.26),'ガーン',220)],
'7a':[F(K,r0=560),jp((.13,.24),'ズルッ',150)],
'7b':[*fall('h','p',0,1),jp((.86,.26),'ヒュー',130)],
'7c':[*land((.5,.40)),fx((.80,.76),'FLUMP!',210,rot=-7)],
'8a':[b((.80,.74),'SOMEBODY...','s',size=62,tail=.5)],
'8b':[b((.71,.86),'...TURNED MY WIFE\nINTO SPAGHETTI.','s',size=70,tail=.45)],
'9a':[cap((.06,.07),'SO, WHAT IS IT?',size=56),cap((.36,.71),'THE ONLY EVIDENCE I COULD FIND:\nTWO BURN HOLES.',size=56)],
'9b':[cap((.07,.72),'BUT THIS CASE IS\nABOUT SPAGHETTI,',size=52)],
'9c':[cap((.16,.80),'NOT FAULTY WIRING.',size=52)],
'10a':[b((.79,.70),'WHAT KIND\nOF MONSTER...','s',size=54,tail=.4)],
'10b':[b((.28,.84),'...TURNS A PERSON\nINTO SPAGHETTI?','s',size=74,tail=.45)],
'11a':[b((.74,.12),'SHRIMP.','e',size=60,tail=.5)],
'11b':[b((.22,.24),'WHO DO\nWE KNOW...','e',size=60,tail=.5),b((.73,.86),'...THAT TURNS PEOPLE\nINTO SPAGHETTI?','e',size=60,tail=.45)],
'12a':[jp((.13,.42),'ウーン',100)],
'12b':[b((.76,.80),'NOBODY.','s',size=56,tail=.4)],
'12c':[b((.50,.84),'YOU TURNED ME\nINTO SPAGHETTI.','e',size=54,tail=.4)],
'12d':[F(K,r0=480),cap((.07,.06),'LITERALLY\nTWO DAYS AGO.',size=50)],
'12e':[b((.76,.76),"THIS ISN'T\nABOUT YOU, CHIEF.",'s',size=56,tail=.45)],
'13a':[cap((.10,.08),'I HAD ONE SUSPECT.',size=70)],
'14a':[b((.23,.24),'YOU WERE\nFOUND...','s',size=60,tail=.5)],
'14b':[b((.52,.84),'...ON TOP OF MY WIFE.','s',size=56,tail=.35)],
'14c':[jp((.47,.36),'シーン',110,jit=.02)],
'15a':[],
'15b':[],
'15c':[jp((.93,.46),'ジーッ',90,jit=.02)],
'15d':[sweat((.24,.40,80,-24),(.66,.27,96,14),(.86,.44,76,30),(.40,.27,56,-10)),jp((.13,.72),'タラッ',110)],
'15e':[sweat((.15,.30,96,-22),(.70,.24,80,20),(.86,.38,110,28),(.12,.50,70,-14)),jp((.88,.72),'ダラダラ',100)],
'16a':[b((.24,.18),'ALL RIGHT...','s',size=66,tail=.4),b((.74,.82),'...TOUGH GUY.','s',size=72,tail=.4)],
'16b':[b((.79,.52),"DON'T LEAVE TOWN.",'s',size=60,tail=.5)],
'17a':[jp((.12,.44),'グラッ',110)],
'17b':[*fall(0),jp((.74,.36),'ヒュー',120)],
'17c':[*land((.5,.52),300,480),fx((.76,.74),'BONK!',170,rot=7)],
'17d':[('trail','u0',dict(tip='m0',rim='r0',seed=3,fill=Wh)),jp((.12,.40),'コロコロ',130)],
'18a':[cap((.04,.80),'BUT THERE WERE WITNESSES.',size=56)],
'18b':[b((.42,.12),'DETECTIVE!','c',kind='shout',size=88,tail=.3),b((.34,.82),'I SAW\nWHO DID IT!','c',kind='shout',size=70,tail=.4)],
'18c':[b((.50,.84),'IT WAS-','c',kind='shout',size=66,tail=.3)],
'19a':[b((.78,.66),'SHOUTING.','s',size=62,tail=.4)],
'19b':bang('BANG!',(.28,.84),380,-7,'バン',(.90,.20),220),
'20a':[F(K,r0=760,n=150,wd=20),fx((.50,.905),'SPLOOSH!',400,rot=5,fill=Wh,halo=K),jp((.12,.24),'ドバァ',250)],
'21a':[F(K,r0=620,n=70,wd=10),jp((.14,.40),'ズルズル',110)],
'21b':[*fall(0,1,2,'t'),jp((.13,.32),'ヒュー',130)],
'21c':[*land(),fx((.20,.74),'PLOP!',210,rot=-8)],
'22a':[b((.24,.22),'I SAW HIM,\nDETECTIVE.','l',size=40,tail=.7)],
'22b':[jp((.13,.40),'ヒソヒソ',85)],
'22c':[b((.74,.80),'IT WAS-','l',size=34,tail=.4)],
'22d':[b((.73,.76),'WHISPERING.','s',size=62,tail=.4)],
'23a':bang('BLAM!',(.24,.72),290,-6,'バン',(.88,.28),170,gun=(.845,.77)),
'23b':[F(Wh,r0=760,n=150,wd=18),fx((.60,.90),'SHLUPP!',380,rot=-5,fill=Wh,halo=K),jp((.12,.26),'スパッ',220)],
'24a':[F(K,r0=620,n=90,wd=12),jp((.14,.40),'ズルズル',115)],
'24b':[*fall(0,1,2,'t'),jp((.85,.28),'ヒュー',130)],
'24c':[fx((.76,.22),'CLINK!',190,rot=6)],
'25a':[b((.27,.14),'GOOD EVENING.','d',size=58,tail=.8),b((.28,.80),'I SAW HIM\nVERY CLEARLY.','d',size=58,tail=.75)],
'25b':[b((.22,.74),'IT WAS-','d',size=58,tail=.4)],
'26a':[jp((.13,.42),'ジーッ',110,jit=.02)],
'26b':[],
'26c':[b((.70,.84),'TOO NORMAL.','s',size=76,tail=.35)],
'27a':bang('BANG!',(.77,.66),270,5,'バン',(.12,.34),150),
'27b':[F(K,r0=800,n=150,wd=20),fx((.46,.90),'FLOOMPH!',360,rot=4,fill=Wh,halo=K),jp((.90,.20),'バサァ',220)],
'28a':[F(Wh,r0=900,n=60,wd=9),jp((.90,.66),'ヒラヒラ',140)],
'28b':[*land(),fx((.80,.76),'SPLORT!',200,rot=6)],
'29a':[cap((.09,.09),'THREE WITNESSES.',size=66),cap((.36,.88),'THREE PILES OF SPAGHETTI.',size=62)],
'30a':[cap((.03,.72),'SOMEBODY WAS SILENCING THEM.',size=54)],
'30b':[smoke('gun',.40,w=20),cap((.045,.05),'AND HE WAS CLOSE.',size=60),cap((.30,.89),'I COULD SMELL THE GUN SMOKE.',size=58)],
'31a':[RAIN(150,3),cap((.09,.08),'LUCK WAS ON MY SIDE.',size=70),cap((.56,.86),'ONE MORE WITNESS.',size=70),jp((.90,.34),'ゴゴゴゴ',200,grow=.3)],
'32a':[],
'32b':[jp((.10,.45),'パチッ',100)],
'32c':[b((.24,.26),'I SAW...','w',size=70,tail=.45)],
'33a':[SPEED('w',980,120),fx((.30,.13),'FWOP!',430,rot=-8),b((.66,.88),'...EVERYTHING.','w',size=96,tail=.25)],
'34a':[b((.27,.20),'NAME.','s',size=56,tail=.5)],
'34b':[b((.66,.84),'WITNESS.','w',size=56,tail=.4)],
'34c':[b((.26,.18),'FIRST NAME.','s',size=56,tail=.5)],
'34d':[b((.68,.84),'EYE.','w',size=60,tail=.4)],
'34e':[b((.23,.20),'STARING.','s',size=72,tail=.5),jp((.90,.26),'チャキッ',140)],
'35a':[fx((.24,.24),'CLICK.',170,rot=-6,fill=Wh)],
'35b':[fx((.76,.22),'CLICK.',170,rot=6,fill=Wh),fx((.26,.80),'CLICK.',170,rot=-5,fill=Wh)],
'35c':[jp((.90,.42),'……',110,jit=0)],
'36a':[('fn',lambda C,w,h,PT:barrel(C,w,h))],
'36b':[b((.76,.78),'GO ON.','s',size=70,tail=.45)],
'37a':[b((.20,.30),'IT WAS...','w',size=62,tail=.4)],
'37b':[b((.24,.78),'...A SHRIMP.','w',size=66,tail=.35)],
'37c':[b((.68,.88),'IN A TRENCH COAT.','w',size=74,tail=.12),jp((.90,.22),'ドン',220)],
'38a':[b((.26,.15),'A SHRIMP.','s',size=84,tail=.85),b((.74,.66),'IN A\nTRENCH COAT.','s',size=84,tail=.4)],
'39a':[jp((.15,.82),'ジー',150,jit=.02)],
'39b':[jp((.80,.13),'！？',210,jit=0,fill=R)],
'40a':[jp((.50,.46),'ムムム',90,grow=.3)],
'40b':[b((.34,.88),'THAT COULD BE ANYBODY.','s',size=72,tail=.3)],
'41a':[]}
def barrel(C,w,h):
    """what the gun sees: a round hole with everything else black, and the grooves inside"""
    k=C.k; r=h*.47; n=Image.new('L',C.im.size,255); d=ImageDraw.Draw(n); d.ellipse([(w/2-r)*k,(h/2-r)*k,(w/2+r)*k,(h/2+r)*k],fill=0); C.im.paste(K,(0,0),n)
    for i,q in enumerate((1.07,1.17,1.32,1.55)):
        for a in range(0,360,60): C.d.arc([(w/2-r*q)*k,(h/2-r*q)*k,(w/2+r*q)*k,(h/2+r*q)*k],a+i*17,a+i*17+38,fill=Wh,width=int((9-2*i)*k))
# places on whole pages are written for a 2000 x 2900 sheet; at() puts them on the print page
def title(C):
    C.sfx(at(1000,2480),'ANGEL HAIR',390,rot=-4,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2745),'A SHRIMP DETECTIVE MYSTERY','talk',66,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,330),'ANGEL HAIR',430,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,620),'A SHRIMP DETECTIVE MYSTERY','talk',76,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 4',size=74,dark=True)
def end(C):
    C.sfx(at(1000,560),'TO BE CONTINUED',215,rot=-3,fill=Wh,edge=K,halo=R,seed=3); (x0,y0),(x1,y1)=at(210,2460),at(1790,2800); C.d.rectangle([v*C.k for v in(x0,y0,x1,y1)],fill=Wh,outline=K,width=6*C.k)
    C.text(at(1000,2560),'From the mind of Ken Wheadon,\nThe Wonderful Town of Cranberry Hills','talk',62,K,gap=1.2); C.text(at(1000,2725),'Motion capture data from mocap.cs.cmu.edu,\ncreated with funding from NSF EIA-0196217.','talk',36,K,gap=1.25)
FX={'03':[title],'00':[cover],'41':[end]}
