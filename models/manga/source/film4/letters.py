"""ANGEL HAIR: every word, sound and impact line, panel by panel. s Shrimp, e Chief Eel, c the clown, l the client, d Dennis the moth, w Eye Witness."""
import math,random
from PIL import Image,ImageDraw
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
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
L={
'1a':[RAIN(90),cap((.045,.06),'SOME CASES\nCOME TO YOU.',size=60)],
'1b':[RAIN(45,2),cap((.07,.07),'THIS ONE...',size=52)],
'1c':[cap((.36,.86),'...WAS ALREADY HOME.',size=52)],
'2a':[b((.30,.11),'HONEY.',"s",size=58,tail=.4),b((.80,.14),"I'M HOME.",'s',size=62,tail=.5)],
'2b':[jp((.92,.42),'シーン',130,jit=.02)],
'3a':[cap((.05,.04),"SHE DIDN'T ANSWER.",size=66)],
'4a':[cap((.03,.06),'SHE WAS MAD.',size=54)],
'4b':[cap((.03,.06),'SO I GAVE HER SPACE.',size=54)],
'4c':[cap((.03,.06),'ELEVEN DAYS.',size=54)],
'5a':[b((.80,.76),"YOU'VE BARELY\nTOUCHED YOUR FOOD.",'s',size=54,tail=.5)],
'5b':[jp((.91,.40),'コロッ',110)],
'5c':[fx((.76,.28),'PLOP',150,rot=-6,fill=Wh)],
'6a':[],
'6b':[b((.70,.86),'WAIT...','s',size=54,tail=.4)],
'6c':[SPEED('s',560,130),b((.72,.88),"YOU'RE SPAGHETTI.",'s',size=80,tail=.45),jp((.92,.24),'ガーン',210)],
'7a':[],
'7b':[fx((.70,.20),'FLUMP',170,rot=8),jp((.12,.74),'ズルッ',110)],
'7c':[b((.66,.08),'SOMEBODY...','s',size=60,tail=.5),b((.30,.91),'...TURNED MY WIFE\nINTO SPAGHETTI.','s',size=64,tail=.5)],
'8a':[cap((.04,.06),'NO BULLET. NO POWDER.',size=54)],
'8b':[cap((.07,.05),'JUST TWO BURNS\nIN THE WALL.',size=50)],
'8c':[cap((.10,.86),'I NEVER THOUGHT\nABOUT THEM AGAIN.',size=50)],
'9a':[b((.80,.76),'WHAT KIND\nOF MONSTER...','s',size=58,tail=.5)],
'9b':[b((.27,.88),'...TURNS A PERSON\nINTO SPAGHETTI?','s',size=68,tail=.4)],
'10a':[b((.72,.10),'SHRIMP.','e',size=58,tail=.45)],
'10b':[b((.22,.26),'WHO DO\nWE KNOW...','e',size=54),b((.79,.76),'...THAT TURNS PEOPLE\nINTO SPAGHETTI?','e',size=54,tail=.5)],
'11a':[jp((.13,.42),'ウーン',100)],
'11b':[b((.74,.84),'NOBODY.','s',size=54,tail=.45)],
'11c':[b((.24,.30),'YOU TURNED ME\nINTO SPAGHETTI.','e',size=58,tail=.6)],
'11d':[b((.79,.76),"THIS ISN'T\nABOUT YOU, CHIEF.",'s',size=54,tail=.5)],
'12a':[cap((.045,.05),'I HAD ONE SUSPECT.',size=64)],
'12b':[b((.21,.20),'YOU WERE\nFOUND...','s',size=56),b((.76,.82),'...ON TOP OF MY WIFE.','s',size=58,tail=.45)],
'13a':[jp((.13,.36),'タラッ',110)],
'13b':[b((.70,.86),'TOUGH GUY.','s',size=56,tail=.4)],
'13c':[b((.72,.14),"DON'T LEAVE TOWN.",'s',size=58,tail=.5)],
'13d':[fx((.72,.34),'BONK',130,rot=6,fill=Wh),jp((.10,.44),'コロコロ',90)],
'14a':[cap((.04,.86),'BUT THERE WERE WITNESSES.',size=56)],
'14b':[SPEED('c',640,120),b((.50,.09),'DETECTIVE!','c',kind='shout',size=84,tail=.3),b((.24,.82),'I SAW\nWHO DID IT!','c',kind='shout',size=66,tail=.4),b((.80,.89),'IT WAS-','c',kind='shout',size=62,tail=.3)],
'15a':[b((.79,.74),'SHOUTING.','s',size=62,tail=.5)],
'15b':bang('BANG!',(.30,.84),330,-5,'バン',(.93,.24),170,r0=300),
'15c':[fx((.76,.26),'PLOP',140,rot=-6,fill=Wh)],
'16a':[b((.20,.16),'I SAW HIM,\nDETECTIVE.','l',size=40),jp((.92,.30),'ヒソヒソ',80)],
'16b':[b((.68,.86),'IT WAS-','l',size=36,tail=.5)],
'16c':[b((.66,.87),'WHISPERING.','s',size=56,tail=.45)],
'17a':bang('BANG!',(.32,.86),400,-5,'バン',(.92,.20),190,r0=320),
'17b':[fx((.80,.24),'PLOP',150,rot=6,fill=Wh)],
'18a':[b((.78,.12),'GOOD EVENING.','d',size=52,tail=.5),b((.22,.44),'I SAW HIM\nVERY CLEARLY.','d',size=50),b((.25,.88),'IT WAS-','d',size=50,tail=.4)],
'18b':[jp((.13,.40),'ジーッ',110,jit=.02)],
'18c':[b((.62,.87),'TOO NORMAL.','s',size=58,tail=.45)],
'19a':bang('BANG!',(.33,.84),320,5,'バン',(.93,.24),170,r0=300),
'19b':[cap((.04,.05),'THREE WITNESSES.',size=58),cap((.42,.88),'THREE PILES OF SPAGHETTI.',size=58)],
'20a':[cap((.04,.80),'SOMEBODY WAS SILENCING THEM.',size=56)],
'20b':[smoke('gun',.42,w=15),cap((.045,.04),'AND HE WAS CLOSE.',size=60),cap((.26,.90),'I COULD SMELL THE GUN SMOKE.',size=60)],
'21a':[RAIN(110,3),cap((.05,.045),'THEN I FOUND ONE MORE.',size=72),jp((.91,.30),'ゴゴゴゴ',190,grow=.3)],
'22a':[],
'22b':[fx((.24,.15),'FWOP',200,rot=-8),b((.80,.15),'I SAW...','w',size=60),b((.76,.89),'...EVERYTHING.','w',size=72,tail=.45),jp((.09,.50),'パチッ',130)],
'23a':[b((.42,.13),'NAME.','s',size=54,tail=.55),b((.60,.86),'WITNESS.','w',size=54,tail=.5)],
'23b':[b((.44,.13),'FIRST NAME.','s',size=54,tail=.55),b((.60,.86),'EYE.','w',size=54,tail=.5)],
'23c':[b((.20,.22),'STARING.','s',size=64,tail=.6),jp((.92,.30),'チャキッ',100)],
'24a':[fx((.30,.20),'CLICK.',130,rot=-5,fill=Wh)],
'24b':[fx((.30,.20),'CLICK.',130,rot=5,fill=Wh),fx((.68,.84),'CLICK.',130,rot=-5,fill=Wh)],
'24c':[jp((.90,.36),'……',100,jit=0)],
'24d':[b((.79,.76),'GO ON.','s',size=62,tail=.5)],
'25a':[b((.80,.28),'IT WAS...','w',size=58)],
'25b':[b((.80,.72),'...A SHRIMP.','w',size=64,tail=.5)],
'25c':[b((.75,.84),'IN A TRENCH COAT.','w',size=62,tail=.2),jp((.92,.28),'ドン',160)],
'26a':[b((.24,.13),'A SHRIMP.','s',size=76,tail=.55),b((.72,.50),'IN A\nTRENCH COAT.','s',size=76,tail=.5)],
'27a':[jp((.92,.46),'ジー',110,jit=.02)],'27b':[],'27c':[jp((.92,.46),'！？',120,jit=0)],
'28a':[jp((.90,.40),'ムムム',110,grow=.3)],
'28b':[b((.70,.90),'THAT COULD BE ANYBODY.','s',size=66,tail=.35)],
'29a':[],'0a':[]}
# places on whole pages are written for a 2000 x 2900 sheet; at() puts them on the print page
def title(C):
    C.sfx(at(1000,2440),'ANGEL HAIR',400,rot=-4,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2720),'A SHRIMP DETECTIVE MYSTERY','talk',66,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,330),'ANGEL HAIR',440,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,620),'A SHRIMP DETECTIVE MYSTERY','talk',78,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 4',size=74,dark=True)
def end(C):
    C.sfx(at(1000,560),'TO BE CONTINUED',215,rot=-3,fill=Wh,edge=K,halo=R,seed=3); (x0,y0),(x1,y1)=at(210,2460),at(1790,2800); C.d.rectangle([v*C.k for v in(x0,y0,x1,y1)],fill=Wh,outline=K,width=6*C.k)
    C.text(at(1000,2560),'From the mind of Ken Wheadon,\nthe wonderful town of Cranberry Hills','talk',62,K,gap=1.2); C.text(at(1000,2725),'Motion capture data from mocap.cs.cmu.edu,\ncreated with funding from NSF EIA-0196217.','talk',36,K,gap=1.25)
FX={'03':[title],'00':[cover],'29':[end]}
