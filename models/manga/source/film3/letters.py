"""FINGER FOOD: every word, sound and impact line, panel by panel. s Shrimp, h Spaghetti Hands, hx the same man when he still had hands."""
import math,random
from PIL import Image,ImageDraw
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k); RAIN=lambda n,seed=1:('rain',n,dict(seed=seed))
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07,vert=True),**k}; return('sfx',at,t,size,k)
def bang(word,at,size,rot,ja,jat,js,n=130,r0=330,r1=2300,burst=95,gun='gun',**k):
    return [('focus','hit',r0,r1,n,dict(fill=K,seed=4,wd=17))]+([('burst',gun,burst*.42,burst*1.5,12,dict(core=R,w=6))] if burst else [])+[jp(jat,ja,js,seed=7),fx(at,word,size,rot=rot,**k)]
SPEED=lambda at,r0=420,n=110,**k:('focus',at,r0,2300,n,dict(fill=K,seed=5,wd=12,**k))
L={
'1a':[RAIN(90),cap((.045,.06),'SOMEBODY WAS\nROBBING THIS CITY.',size=58)],
'1b':[RAIN(45,2),cap((.07,.07),'AND LEAVING IT...',size=50)],
'1c':[cap((.60,.86),'...DAMP.',size=50)],
'2a':[b((.62,.13),'A HANDPRINT.','s',size=56),b((.52,.87),'LONG FINGERS.','s',size=52,tail=.35)],
'2b':[b((.62,.87),'NO BONES.',(1.12,.55),size=50,tail=.55)],
'2c':[jp((.40,.40),'ピトッ',95)],
'2d':[fx((.17,.70),'SLP',150,rot=-9),jp((.91,.36),'ペロッ',110)],
'3a':[b((.80,.76),'MARINARA.','s',size=60,tail=.5)],
'3b':[b((.17,.20),"THAT'S BLOOD...",'s',size=52,tail=.5),b((.83,.82),'...FOR PASTA.','s',size=56,tail=.45)],
'3c':[b((.80,.40),'GOOD EVENING,\nDETECTIVE.',(1.06,.62),size=58,tail=.8),jp((.10,.35),'ピクッ',90)],
'4a':[RAIN(110,3)],
'5a':[jp((.09,.36),'ダラン',150),fx((.86,.80),'DRIP',110,rot=6,fill=Wh)],
'5b':[b((.77,.20),"YOU DON'T\nREMEMBER ME.",'h',size=50)],
'5c':[fx((.32,.22),'PLOP',110,rot=-7,fill=Wh)],
'5d':[b((.20,.24),'HANDS UP.','s',size=66),jp((.93,.30),'チャキッ',90)],
'6a':[fx((.80,.17),'FLOP',250,rot=8),jp((.90,.56),'ペチャッ',150)],
'6b':[b((.74,.84),"THEY'RE UP.",'h',size=54,tail=.45)],
'6c':[b((.72,.84),'HIGHER.','s',size=56,tail=.45)],
'7a':[SPEED('h',560,110),jp((.91,.26),'グググッ',150,grow=.3),b((.24,.83),'THIS IS AS HIGH\nAS THEY GO.','h',size=56,tail=.5)],
'7b':[b((.76,.80),'RESISTING.','s',size=66,tail=.45)],
'8a':bang('BANG!',(.36,.84),360,-5,'バン',(.93,.22),180,r0=300),
'8b':[b((.80,.20),'!','h',size=70)],
'8c':[fx((.70,.80),'SPLORT',130,rot=-6,fill=Wh)],
'9a':[fx((.68,.84),'SLUUURP',230,rot=-4),jp((.94,.32),'ズルズルッ',110)],
'9b':[jp((.90,.36),'ムクッ',120)],
'9c':[b((.74,.17),'OH.','h',size=58)],
'9d':[b((.80,.24),'THANK YOU.','h',size=62,tail=.6)],
'10a':[('burst',(.24,.24),50,175,12,dict(core=R,w=6,seed=3)),fx((.40,.82),'BANG!',190,rot=-7)],
'10b':[('burst',(.24,.24),50,175,12,dict(core=R,w=6,seed=6)),fx((.62,.82),'BANG!',190,rot=6)],
'10c':bang('BLAM!',(.30,.82),300,-4,'バァン',(.94,.30),130,r0=420),
'10d':[fx((.33,.86),'SLUUUUURP',220,rot=-3),jp((.94,.38),'ズズズズ',120,grow=.4)],
'11a':[cap((.05,.045),'IN HINDSIGHT...',size=70),cap((.42,.925),'...I WAS FEEDING HIM.',size=70),jp((.925,.685),'ゴゴゴゴ',205,grow=.3)],
'12a':[fx((.24,.85),'GRAB!',230,rot=-6),jp((.92,.30),'ガシッ',140)],
'12b':[b((.73,.13),'TEN YEARS AGO,','h',size=60),b((.70,.86),'YOU SHOT\nMY HANDS!','h',kind='shout',size=70,tail=.4)],
'13a':[b((.80,.76),'I WAS A\nCONCERT PIANIST!','h',size=58,tail=.5)],
'13b':[b((.79,.24),'WHAT WAS\nTHE CHARGE?','s',size=58)],
'13c':[jp((.13,.40),'シーン',95,jit=.02)],
'13d':[b((.70,.85),'WAVING.','h',size=52,tail=.45)],
'14a':[cap((.045,.07),'TEN YEARS AGO.',size=54),b((.20,.46),'HELLO!','hx',size=74)],
'14b':bang('BANG!',(.36,.84),340,5,'バン',(.93,.24),180,r0=300),
'15a':[jp((.90,.38),'ダラン',110)],
'15b':[fx((.23,.80),'SPLAT',230,rot=-7),fx((.78,.86),'SPLUT',180,rot=6),jp((.93,.32),'ベチャッ',130)],
'15c':[fx((.36,.20),'PLINK',120,rot=-6,fill=Wh),fx((.72,.80),'PLONK',120,rot=5,fill=Wh)],
'15d':[],
'16a':[b((.80,.24),'IT WAS A\nBIG WAVE.','s',size=60)],
'16b':[b((.72,.11),'AND NOW, DETECTIVE,','h',size=56),b((.70,.86),"IT'S YOUR TURN!",'h',kind='shout',size=60,tail=.45),jp((.07,.34),'ジャキッ',130)],
'17a':[jp((.92,.36),'ググッ',130)],
'17b':[jp((.92,.36),'フニャ',130),fx((.20,.80),'BLORP',130,rot=-6,fill=Wh)],
'17c':[b((.82,.15),'COME ON.','h',size=54),b((.83,.82),'COME ON!','h',kind='shout',size=60,tail=.45)],
'18a':[jp((.12,.40),'フニャ',95),fx((.70,.84),'BLORP',100,rot=5,fill=Wh)],
'18b':[jp((.88,.36),'ハァ…',100,jit=.02)],
'18c':[b((.80,.24),'TAKE YOUR TIME.','s',size=58)],
'18d':[b((.80,.22),'COULD YOU...','h',size=60)],
'19a':[b((.64,.20),'LIKE THIS.','s',size=66)],
'19b':bang('BLAM!',(.62,.86),460,-4,'バァン',(.93,.20),200,r0=420),
'20a':[fx((.74,.84),'PLOP',130,rot=-5,fill=Wh)],
'20b':[fx((.20,.24),'POP!',170,rot=-9),jp((.92,.36),'ニョキッ',105)],
'20c':[b((.17,.20),'HANDS!',(.42,.74),size=62,tail=.7),b((.72,.22),'I HAVE HANDS!',(.58,.74),kind='shout',size=54,tail=.6)],
'21a':[b((.50,.15),'HELLO!',(.50,.62),size=76,tail=.6),jp((.07,.40),'フリフリ',110),jp((.93,.40),'フリフリ',110,seed=5)],
'21b':[],
'21c':[b((.80,.76),'WAVING.','s',size=66,tail=.45)],
'22a':[('burst','gun',120,420,15,dict(core=R,w=9,seed=5)),fx((.50,.86),'BANG!',700,rot=6),jp((.88,.16),'バァン',250,edge=K,fill=R,halo=Wh)],
'23a':[],'0a':[]}
# places on whole pages are written for a 2000 x 2900 sheet; at() puts them on the print page
def title(C):
    C.sfx(at(1000,2420),'FINGER FOOD',350,rot=-4,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2700),'A SHRIMP DETECTIVE MYSTERY','talk',66,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,282),'FINGER FOOD',385,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,610),'A SHRIMP DETECTIVE MYSTERY','talk',78,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 3',size=74,dark=True)
def end(C):
    C.sfx(at(1000,560),'THE END',300,rot=-3,fill=Wh,edge=K,halo=R,seed=3); (x0,y0),(x1,y1)=at(210,2460),at(1790,2800); C.d.rectangle([v*C.k for v in(x0,y0,x1,y1)],fill=Wh,outline=K,width=6*C.k)
    C.text(at(1000,2560),'From the mind of Ken Wheadon,\nthe wonderful town of Cranberry Hills','talk',62,K,gap=1.2); C.text(at(1000,2725),'Motion capture data from mocap.cs.cmu.edu,\ncreated with funding from NSF EIA-0196217.','talk',36,K,gap=1.25)
FX={'04':[title],'00':[cover],'23':[end]}
