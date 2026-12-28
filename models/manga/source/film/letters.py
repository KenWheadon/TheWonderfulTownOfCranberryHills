"""Every word, sound and impact line, panel by panel. Places are shares of the panel, or the name of a point in the picture (s c l e = a mouth, gun, hit)."""
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k)
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07),**k}; return('sfx',at,t,size,k)
RAIN=lambda n=70,**k:('rain',n,k)
def bang(word,at,size,rot,ja,jat,js,n=130,r0=330,r1=2300,burst=95,cloud=0,lines=K,**k):
    return [('focus','hit',r0,r1,n,dict(fill=lines,seed=4,wd=17)),('burst','gun',burst*.42,burst*1.5,12,dict(core=R,w=6)),*([('cloud',('hit',.055,-.02),cloud,9,dict(seed=5))] if cloud else []),jp(jat,ja,js,vert=True,seed=7),fx(at,word,size,rot=rot,**k)]
fall_=lambda i,**k:('trail',f'u{i}',dict(tip=f'm{i}',rim=f'r{i}',**k))      # speed lines behind something that falls
L={
'1a':[RAIN(190,ln=(60,260)),cap((.09,.09),'THIS CITY NEVER SLEEPS.',size=58)],
'1b':[RAIN(60),cap((.07,.80),'I CHECKED.',size=50)],
'1c':[RAIN(40),cap((.46,.80),"THAT'S A CRIME.",size=54)],
'2a':[RAIN(170,ln=(80,300),w=(1.5,3.6)),b((.27,.115),"THE NAME'S\nSHRIMP.",'s',size=80,tail=.5),b((.74,.70),"I'M A DETECTIVE.",'s',size=70,tail=.35)],
'3a':[RAIN(110),b((.30,.16),'A HYDRANT.','s',size=54)],
'3b':[RAIN(20)],
'3c':[RAIN(40),b((.24,.45),'JUST... STANDING\nTHERE.',size=50),jp((.90,.48),'シーン',95,vert=True,jit=.02)],
'3d':[],'3e':[jp((.80,.72),'スッ',100,vert=True)],
'4a':bang('BANG!',(.22,.84),300,8,'バン',(.60,.17),190,r0=520,r1=2600),
'4b':[('focus',(.5,.5),620,2400,110,dict(fill=Wh,seed=6,wd=13)),jp((.12,.42),'ドロッ',150,vert=True,edge=K),fx((.78,.86),'SPROING!',190,rot=-7)],
'5a':[jp((.13,.35),'ズルッ',110,vert=True)],
'5b':[*[fall_(i,fill=Wh,seed=i) for i in range(4)],jp((.86,.30),'ヒュー',125,vert=True)],
'5c':[('ticks',(.5,.40),360,560,34,dict(fill=K,wd=9,sq=.62)),('focus',(.5,.45),700,1700,70,dict(fill=K,seed=2,wd=10,sq=.6)),fx((.82,.76),'SPLORT!',170,rot=6)],
'5d':[RAIN(60),jp((.80,.20),'フッ',90,vert=False),b((.20,.26),'CASE CLOSED.','s',size=58)],
'6a':[RAIN(70),b((.24,.17),'EVENING,\nDETECTIVE!','c',size=70)],
'6b':[RAIN(50),b((.25,.16),'EVENING?','s',size=52)],
'6c':[RAIN(40)],
'6d':[b((.80,.78),"THAT'S WHAT THEY\nALL SAY.",'s',size=56,tail=.5)],
'7a':bang('BLAM!',(.25,.83),350,-7,'バン',(.90,.24),220,r0=560,r1=2800),
'7b':[('focus',(.5,.45),520,2100,120,dict(fill=K,seed=8,wd=13)),jp((.88,.42),'！？',190,vert=True,jit=0,fill=R)],
'8a':[('focus',(.5,.46),760,3000,150,dict(fill=K,seed=6,wd=20)),fx((.50,.905),'SHLORP!',430,rot=-5,fill=Wh,halo=K,edge=K),jp((.12,.24),'ドバァ',250,vert=True)],
'9a':[jp((.14,.40),'ズルズル',105,vert=True)],
'9b':[*[fall_(i,fill=Wh,seed=i) for i in(0,1,2,'t')],jp((.12,.34),'ヒュー',130,vert=True)],
'9c':[('ticks',(.5,.42),380,600,34,dict(fill=K,wd=9,sq=.6)),('focus',(.5,.45),720,1700,70,dict(fill=K,seed=2,wd=10,sq=.6)),fx((.18,.74),'PLOP!',185,rot=-8)],
'9d':[RAIN(80),b((.76,.22),'TWO FOR TWO.','s',size=60)],
'10a':[fx((.502,.40),'SHRIMP',118,fn='talk',fill=K,edge=None,halo=None,jit=0,rot=5,over=False),fx((.510,.56),'DETECTIVE',72,fn='talk',fill=K,edge=None,halo=None,jit=0,rot=5,over=False),cap((.10,.12),'MY OFFICE. LATER.',size=50)],
'10b':[cap((.10,.07),'THEN SHE WALKED IN.',size=58),cap((.36,.86),'AND WALKING IN... IS HOW IT STARTS.',size=52)],
'11a':[b((.27,.13),'DETECTIVE.','l',size=50),b((.46,.86),'SOMEBODY STOLE\nMY PEARLS.','l',size=48,tail=.4)],
'11b':[b((.55,.86),"YOU'RE WEARING\nPEARLS.",'s',size=48,tail=.4)],
'11c':[jp((.90,.45),'キラッ',95,vert=True)],
'11d':[b((.46,.88),'THESE ARE MY\nOTHER PEARLS.','l',size=48,tail=.35)],
'11e':[jp((.88,.40),'ゴゴゴ',120,vert=True,grow=.4)],
'12a':[b((.84,.72),'OTHER...','s',size=60,tail=.4)],
'12b':[b((.80,.12),'...PEARLS.','s',size=68),jp((.10,.30),'カチッ',130,vert=True)],
'12c':[('focus',(.5,.5),620,1500,90,dict(sq=.5,seed=3,wd=8))],
'13a':[('focus',(.5,.45),760,3000,150,dict(fill=Wh,seed=6,wd=18)),fx((.52,.10),'BANG!',470,rot=-5),fx((.55,.92),'FWUMP!',330,rot=4,fill=Wh,halo=K),jp((.11,.42),'バラバラ',190,vert=True)],
'14a':[jp((.20,.70),'ズルズル',120,vert=True)],
'14b':[*[fall_(i,fill=Wh,seed=i) for i in(0,1,2,'t')],jp((.80,.16),'ヒュー',130,vert=True)],
'14c':[('ticks',(.5,.50),330,520,30,dict(fill=K,wd=9,sq=.7)),('focus',(.5,.5),700,2200,80,dict(fill=K,seed=2,wd=10)),fx((.83,.80),'CLINK!',190,rot=7)],
'15a':[fx((.58,.17),'RRRING!',130,rot=-6),b((.20,.76),'LOUD.',size=58)],
'15b':[('focus',(.5,.5),330,1300,80,dict(fill=K,seed=3,wd=11)),fx((.22,.20),'BANG!',150,rot=4,fill=Wh,halo=K)],
'15c':[b((.22,.76),'BRIGHT.',size=58)],
'15d':[('focus',(.5,.5),330,1300,80,dict(fill=Wh,seed=4,wd=11)),fx((.78,.20),'BANG!',150,rot=-5)],
'15e':[b((.22,.20),'FERN.',size=58)],
'15f':[('focus',(.5,.5),330,1300,80,dict(fill=K,seed=5,wd=11)),fx((.22,.20),'BANG!',150,rot=5,fill=Wh,halo=K)],
'15g':[jp((.07,.45),'シーン',95,vert=True,jit=.02)],
'16a':[fx((.76,.26),'RRRING!',190,rot=5)],
'16b':[b((.22,.14),'TALK.','s',size=76)],
'16c':[b((.79,.32),'MY OFFICE.\nNOW.',(.50,.50),kind='phone',size=62)],
'17a':[b((.56,.10),'SHRIMP.','e',size=58,tail=.5),b((.78,.74),'TONIGHT YOU SHOT\nA HYDRANT, A CLOWN,\nAND THE CLIENT.','e',size=50,tail=.45)],
'17b':[b((.40,.86),'ALL SOLVED.','s',size=54,tail=.45)],
'17c':[jp((.88,.45),'シーン',110,vert=True,jit=.02)],
'17d':[b((.19,.30),'THAT IS...','e',size=58),b((.81,.48),'OUR BEST MONTH\nEVER.','e',size=58,tail=.45)],
'18a':[b((.23,.45),'BUT I HAVE TO\nTAKE YOUR BADGE.','e',size=56,tail=.5)],
'18b':[b((.24,.18),'TAKE?','s',size=60)],
'18c':[b((.72,.84),"THAT'S THEFT.",'s',size=62,tail=.45)],
'18d':bang('BANG!',(.24,.89),320,5,'バン',(.90,.30),220,r0=560,r1=2800),
'19a':[('focus',(.5,.45),760,3000,150,dict(fill=K,seed=6,wd=20)),fx((.52,.90),'SPLAAAT!',400,rot=-5,fill=Wh,halo=K),jp((.88,.22),'ドバァ',240,vert=True)],
'20a':[jp((.10,.45),'ズルズル',110,vert=True)],
'20b':[*[fall_(i,fill=Wh,seed=i) for i in(0,1,2,'t')],jp((.14,.20),'ヒュー',130,vert=True)],
'20c':[('ticks',(.5,.42),390,620,34,dict(fill=K,wd=9,sq=.8)),('focus',(.5,.45),760,2200,80,dict(fill=K,seed=2,wd=10)),fx((.60,.86),'TINK!',210,rot=-6)],
'21a':[cap((.04,.07),'THEN I SAW HIM.',size=58)],
'21b':[cap((.06,.78),'HAT.',size=54)],'21c':[cap((.10,.78),'COAT.',size=54)],'21d':[cap((.14,.78),'GUN.',size=54)],
'21e':[cap((.74,.80),'SHRIMP.',size=70)],
'22a':[b((.30,.17),'DROP IT.','s',size=62)],
'22b':[b((.72,.17),'YOU DROP IT.','s',kind='mirror',size=58)],
'22c':[('focus','hit',420,2600,130,dict(fill=K,seed=4,wd=16)),fx((.27,.86),'BLAM!',420,rot=-6),jp((.90,.62),'ガシャン',170,vert=True)],
'23a':[],
'23b':[b((.74,.84),'HE WAS\nFAST.','s',size=54)],
'23e':[b((.42,.12),'NOW FOR A TASTE\nOF THE CRIME.','s',size=58,tail=.5)],
'23c':[jp((.87,.30),'ズルズルッ',115,vert=True),fx((.50,.87),'SLUUURP!',170,rot=-5,fill=Wh)],
'23d':[b((.21,.26),'NEEDS GARLIC.','s',size=68,tail=.55)],
'24a':[],'24b':[jp((.88,.42),'！',170,vert=True,jit=0)],
'24c':[b((.84,.74),'AND YOU.','s',size=66,tail=.5)],
'24d':[b((.27,.11),"YOU'VE BEEN READING\nTHIS THE WHOLE TIME.",'s',size=60,tail=.5)],
'25a':[('burst','gun',120,420,15,dict(core=R,w=9,seed=5)),fx((.50,.86),'BANG!',700,rot=6),jp((.88,.16),'バァン',250,vert=True,edge=K,fill=R,halo=Wh)],'26a':[],'0a':[]}
# places on whole pages are written for a 2000 x 2900 sheet; at() puts them on the print page
def door(C):      # the lettering on the glass
    C.text(at(1000,430),'SHRIMP','talk',112,K); C.text(at(1000,530),'DETECTIVE','talk',68,K)
def title(C):
    C.sfx(at(1000,2540),'AL DENTE',330,rot=0,fill=R,edge=K,halo=Wh,seed=5,jit=.06); C.text(at(1000,2770),'A SHRIMP DETECTIVE MYSTERY','talk',66,Wh,stroke=9,sfill=K)
def cover(C):
    C.sfx(at(1000,330),'AL DENTE',500,rot=3,fill=Wh,edge=K,halo=R,seed=5,jit=.07); C.text(at(1000,640),'A SHRIMP DETECTIVE MYSTERY','talk',78,Wh,stroke=12,sfill=K)
    C.caption(at(90,2650),'EVERYTHING IS A CRIME.',size=74,dark=True)
def end(C):
    C.sfx(at(1000,560),'THE END',300,rot=-3,fill=Wh,edge=K,halo=R,seed=3); (x0,y0),(x1,y1)=at(210,2460),at(1790,2800); C.d.rectangle([v*C.k for v in(x0,y0,x1,y1)],fill=Wh,outline=K,width=6*C.k)
    C.text(at(1000,2560),'From the mind of Ken Wheadon,\nThe Wonderful Town of Cranberry Hills','talk',62,K,gap=1.2); C.text(at(1000,2725),'Motion capture data from mocap.cs.cmu.edu,\ncreated with funding from NSF EIA-0196217.','talk',36,K,gap=1.25)
FX={'02':[title],'00':[cover],'26':[end]}
