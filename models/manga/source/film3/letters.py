"""FINGER FOOD: every word, sound and impact line, panel by panel. Places are shares of the panel, or the name of a point in the picture. s Shrimp, h Spaghetti Hands, hx the same man when he still had hands."""
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k)
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07,vert=True),**k}; return('sfx',at,t,size,k)
RAIN=lambda n=70,**k:('rain',n,k)
def bang(word,at,size,rot,ja,jat,js,n=130,r0=330,r1=2300,burst=95,lines=K,**k):
    return [('focus','gun',r0,r1,n,dict(fill=lines,seed=4,wd=17)),('burst','gun',burst*.42,burst*1.5,12,dict(core=R,w=6)),jp(jat,ja,js,seed=7),fx(at,word,size,rot=rot,**k)]
fall_=lambda i,**k:('trail',f'u{i}',dict(tip=f'm{i}',rim=f'r{i}',**k))      # speed lines behind something that falls
RAYS=lambda at=(.5,.45),r0=700,n=130,fill=K,**k:('focus',at,r0,3000,n,dict(fill=fill,seed=6,wd=18,**k))
L={
'0a':[],
'1a':[RAIN(170,ln=(60,260)),cap((.10,.10),'SOMEBODY WAS\nROBBING THIS CITY.',size=58)],
'1b':[RAIN(40),cap((.10,.12),'AND LEAVING IT...',size=50)],
'1c':[cap((.40,.80),'...DAMP.',size=54)],
'2a':[b((.70,.13),'A HANDPRINT.','s',size=60,tail=.4),b((.26,.88),'LONG FINGERS.','s',size=56,tail=.3)],
'2b':[b((.40,.88),'NO BONES.',(1.1,.55),size=54,tail=.5)],
'2c':[jp((.14,.30),'ピトッ',110)],
'3a':[fx((.20,.74),'SLP',170,rot=-9),jp((.90,.42),'ペロッ',110)],
'3b':[b((.82,.74),'MARINARA.','s',size=60,tail=.4)],
'3c':[b((.19,.26),"THAT'S BLOOD...",'s',size=54,tail=.5),b((.81,.74),'...FOR PASTA.','s',size=58,tail=.45)],
'3d':[b((.78,.50),'GOOD EVENING,\nDETECTIVE.',(1.0,.70),size=58,tail=.8),jp((.09,.48),'ピクッ',90)],
'4a':[RAIN(170,ln=(80,300),w=(1.5,3.4))],
'5a':[RAIN(60),jp((.90,.35),'ダラン',150)],
'5b':[fall_(0,fill=Wh,seed=2),jp((.80,.30),'ポトッ',110)],
'5c':[('ticks','m0',120,230,18,dict(fill=K,wd=8,sq=.7)),fx((.70,.22),'PLOP!',150,rot=6)],
'5d':[b((.78,.24),"YOU DON'T\nREMEMBER ME.",'h',size=56,tail=.5)],
'6a':[RAIN(70),b((.24,.16),'HANDS UP.','s',size=76,tail=.5),jp((.90,.24),'チャキッ',140)],
'6b':[('focus',(.5,.55),520,2000,90,dict(fill=K,seed=5,wd=14)),fx((.24,.86),'SWOOSH!',130,rot=-6)],
'6c':[jp((.88,.34),'ペチャッ',130),fx((.30,.89),'FLOP!',180,rot=6)],
'7a':[b((.78,.80),"THEY'RE UP.",'h',size=58,tail=.45)],
'7b':[b((.82,.74),'HIGHER.','s',size=60,tail=.45)],
'7c':[('focus',(.5,.72),560,2400,110,dict(fill=K,seed=4,wd=13)),jp((.91,.30),'グググッ',150,grow=.3),b((.23,.82),'THIS IS AS HIGH\nAS THEY GO.','h',size=58,tail=.5)],
'8z':[b((.81,.72),'RESISTING.','s',size=66,tail=.45)],
'8a':bang('BANG!',(.27,.86),380,-6,'バン',(.90,.24),230,r0=560,r1=2800),
'9a':[('focus',(.5,.45),700,2400,80,dict(fill=K,seed=8,wd=10)),('trail','bu',dict(tip='b0',rim='br',fill=R,ghosts=0,n=9,w=3)),fx((.20,.80),'ZIP!',210,rot=-6),jp((.90,.72),'スカッ',150)],
'9b':[RAYS(r0=720),jp((.11,.38),'ドロッ',180),fx((.72,.88),'SPROING!',250,rot=-6,fill=Wh,halo=K)],
'10a':[*[fall_(i,fill=Wh,seed=i) for i in range(3)],jp((.80,.22),'ヒュー',120)],
'10b':[b((.80,.16),'!','h',size=84,tail=.4)],
'10c':[fx((.30,.88),'SLUUURP',260,rot=-4),jp((.92,.34),'ズルズルッ',130)],
'11a':[jp((.08,.40),'ムクッ',130)],
'11b':[b((.24,.18),'OH.','h',size=70,tail=.5),fx((.76,.86),'BLOOP!',170,rot=6)],
'11c':[b((.80,.26),'THANK YOU.','h',size=64,tail=.5)],
'12a':[('focus',(.5,.5),420,1500,80,dict(fill=K,seed=3,wd=11)),fx((.34,.90),'BANG!',170,rot=-6,fill=Wh,halo=K)],
'12b':[('focus',(.5,.5),420,1500,80,dict(fill=Wh,seed=4,wd=11)),fx((.64,.92),'BANG!',170,rot=5)],
'12c':[RAYS(r0=900),fx((.34,.87),'BLAM!',420,rot=-5),jp((.90,.24),'バァン',220)],
'13a':[fx((.40,.87),'SLUUUUURP',270,rot=-6),jp((.92,.34),'ズズズズ',150,grow=.4)],
'13b':[jp((.10,.40),'モコモコ',110)],
'13c':[jp((.86,.50),'…',150,jit=0)],
'14a':[cap((.085,.075),'IN HINDSIGHT...',size=72),cap((.44,.885),'...I WAS FEEDING HIM.',size=72),jp((.90,.56),'ゴゴゴゴ',200,grow=.3)],
'15a':[RAYS(r0=760,fill=Wh,over=False),fx((.40,.86),'GRAB!',560,rot=-7),jp((.545,.17),'ガシッ',250)],
'16a':[RAIN(60),jp((.10,.34),'フワッ',150)],
'16b':[jp((.88,.42),'プラーン',130)],
'17a':[b((.27,.24),'TEN YEARS AGO,','h',size=62,tail=.5)],
'17b':[b((.72,.84),'YOU SHOT\nMY HANDS!','h',kind='shout',size=88,tail=.4)],
'18a':[b((.24,.26),'I WAS A\nCONCERT PIANIST!','h',size=58,tail=.5)],
'18b':[b((.79,.22),'WHAT WAS\nTHE CHARGE?','s',size=60,tail=.5)],
'18c':[jp((.12,.45),'シーン',95,jit=.02)],
'18d':[b((.70,.84),'WAVING.','h',size=54,tail=.45)],
'19a':[cap((.09,.10),'TEN YEARS AGO.',size=58),b((.24,.40),'HELLO!','hx',size=86,tail=.5)],
'19b':bang('BANG!',(.24,.87),320,6,'バン',(.60,.24),190,r0=520,r1=2600),
'20a':[RAYS(r0=640),fx((.60,.20),'SPLURT!',360,rot=-5,fill=Wh,halo=K),jp((.10,.34),'ドロッ',200)],
'20b':[jp((.90,.42),'ダラン',120)],
'21a':[fx((.24,.84),'SPLAT!',230,rot=-7),fx((.76,.16),'SPLUT!',190,rot=6),jp((.92,.62),'ベチャッ',120)],
'21b':[fx((.26,.20),'PLINK',130,rot=-6,fill=Wh),fx((.74,.82),'PLONK',130,rot=5,fill=Wh)],
'21c':[],
'22a':[b((.18,.30),'IT WAS A\nBIG WAVE.','s',size=60,tail=.5)],
'22b':[jp((.09,.42),'ジャキッ',170),b((.70,.12),'AND NOW, DETECTIVE,','h',size=62,tail=.4),b((.66,.87),"IT'S YOUR TURN!",'h',kind='shout',size=72,tail=.4)],
'23a':[jp((.92,.40),'ググッ',130)],
'23b':[jp((.08,.40),'フニャ',130),fx((.78,.82),'BLORP',150,rot=-6,fill=Wh)],
'23c':[b((.30,.14),'COME ON.','h',size=56,tail=.45)],
'23d':[b((.62,.86),'COME ON!','h',kind='shout',size=66,tail=.4)],
'24a':[b((.20,.26),'TAKE YOUR TIME.','s',size=58,tail=.5)],
'24b':[jp((.09,.48),'ハァ…',100,jit=.02)],
'24c':[b((.74,.18),'COULD YOU...','h',size=62,tail=.5)],
'25a':[b((.22,.24),'LIKE THIS.','s',size=68,tail=.5)],
'25b':bang('BLAM!',(.30,.88),480,-6,'バァン',(.90,.24),240,r0=620,r1=3000),
'26a':[RAYS(r0=820,n=150),fx((.52,.90),'SHLORRRP!',400,rot=-5,fill=Wh,halo=K),jp((.89,.22),'ドバァ',240)],
'27a':[jp((.80,.24),'ズルズル',130)],
'27b':[*[fall_(i,fill=Wh,seed=i) for i in range(3)],jp((.86,.28),'ヒュー',130)],
'27c':[('ticks',(.5,.40),380,580,34,dict(fill=K,wd=9,sq=.62)),('focus',(.5,.45),720,1800,70,dict(fill=K,seed=2,wd=10,sq=.6)),fx((.82,.76),'PLOP!',190,rot=6)],
'27d':[jp((.10,.42),'シーン',100,jit=.02)],
'28a':[jp((.92,.42),'モゾッ',110)],
'28b':[('focus',(.5,.55),620,2600,110,dict(fill=K,seed=8,wd=14)),fx((.22,.78),'POP!',260,rot=-8),jp((.90,.62),'ニョキッ',130),b((.24,.12),'HANDS!',(.40,.62),size=78,tail=.55),b((.72,.17),'I HAVE HANDS!',(.58,.62),kind='shout',size=66,tail=.5)],
'29a':[b((.50,.12),'HELLO!',(.50,.56),size=90,tail=.55),jp((.08,.36),'フリフリ',130),jp((.92,.36),'フリフリ',130,seed=5)],
'29b':[],
'29c':[b((.77,.78),'WAVING.','s',size=70,tail=.45)],
'30a':[('burst','gun',120,420,15,dict(core=R,w=9,seed=5)),fx((.50,.86),'BANG!',700,rot=6),jp((.88,.16),'バァン',250,edge=K,fill=R,halo=Wh)],
'31a':[]}
# places on whole pages are written for a 2000 x 2900 sheet; at() puts them on the print page
def title(C):
    C.sfx(at(1000,2500),'FINGER FOOD',330,rot=-4,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2745),'A SHRIMP DETECTIVE MYSTERY','talk',66,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,300),'FINGER FOOD',385,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,620),'A SHRIMP DETECTIVE MYSTERY','talk',78,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 3',size=74,dark=True)
def end(C):
    C.sfx(at(1000,560),'THE END',300,rot=-3,fill=Wh,edge=K,halo=R,seed=3); (x0,y0),(x1,y1)=at(210,2460),at(1790,2800); C.d.rectangle([v*C.k for v in(x0,y0,x1,y1)],fill=Wh,outline=K,width=6*C.k)
    C.text(at(1000,2560),'From the mind of Ken Wheadon,\nThe Wonderful Town of Cranberry Hills','talk',62,K,gap=1.2); C.text(at(1000,2725),'Motion capture data from mocap.cs.cmu.edu,\ncreated with funding from NSF EIA-0196217.','talk',36,K,gap=1.25)
FX={'04':[title],'00':[cover],'31':[end]}
