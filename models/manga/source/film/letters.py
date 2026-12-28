"""Every word, sound and impact line, panel by panel. Places are shares of the panel, or the name of a point in the picture (s c l e = a mouth, gun, hit)."""
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k)
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07),**k}; return('sfx',at,t,size,k)
RAIN=lambda n=70,**k:('rain',n,k)
def bang(word,at,size,rot,ja,jat,js,n=130,r0=330,r1=2300,burst=95,cloud=0,lines=K,**k):
    return [('focus','hit',r0,r1,n,dict(fill=lines,seed=4,wd=17)),('burst','gun',burst*.42,burst*1.5,12,dict(core=R,w=6)),*([('cloud',('hit',.055,-.02),cloud,9,dict(seed=5))] if cloud else []),jp(jat,ja,js,vert=True,seed=7),fx(at,word,size,rot=rot,**k)]
L={
'1a':[RAIN(150,ln=(60,230)),cap((.045,.05),'THIS CITY NEVER SLEEPS.',size=58)],
'1b':[RAIN(60),cap((.07,.06),'I CHECKED.',size=50)],
'1c':[RAIN(60),cap((.50,.80),"THAT'S A CRIME.",size=54)],
'2a':[RAIN(170,ln=(80,300),w=(1.5,3.6)),b((.27,.115),"THE NAME'S\nSHRIMP.",'s',size=80,tail=.5),b((.70,.745),"I'M A DETECTIVE.",'s',size=70,tail=.35)],
'3a':[RAIN(110),jp((.91,.50),'シーン',120,vert=True,jit=.02,fill=K,edge=Wh,w1=.09)],
'3b':[RAIN(70),b((.26,.14),'A HYDRANT.','s',size=54)],
'3c':[RAIN(50),b((.50,.11),'JUST... STANDING\nTHERE.',size=46)],
'3d':[],
'4a':bang('BANG!',(.27,.80),330,8,'バン',(.90,.34),190),
'4b':[jp((.12,.45),'ドロッ',95,vert=True)],
'4c':[fx((.75,.80),'SPLORT',130,rot=6,fill=Wh)],
'4d':[RAIN(60),jp((.63,.20),'フッ',80,vert=False),b((.17,.24),'CASE CLOSED.','s',size=58)],
'5a':[RAIN(90),b((.80,.20),'EVENING,\nDETECTIVE!','c',size=66)],
'5b':[RAIN(50),b((.23,.13),'EVENING?','s',size=50)],
'5c':[RAIN(40)],
'5d':[b((.80,.80),"THAT'S WHAT THEY\nALL SAY.",'s',size=56,tail=.5)],
'6a':bang('BLAM!',(.28,.85),320,-6,'バン',(.93,.40),190),
'6b':[jp((.14,.50),'ズルッ',95,vert=True)],
'6c':[fx((.24,.16),'PLOP',130,rot=-8,fill=Wh)],
'6d':[RAIN(80),b((.72,.24),'TWO FOR TWO.','s',size=60)],
'7a':[cap((.04,.08),'MY OFFICE. LATER.',size=50)],
'7b':[cap((.05,.05),'THEN SHE WALKED IN.',size=58),cap((.40,.885),'AND WALKING IN... IS HOW IT STARTS.',size=52)],
'8a':[b((.27,.13),'DETECTIVE.','l',size=50),b((.72,.87),'SOMEBODY STOLE\nMY PEARLS.','l',size=48,tail=.4)],
'8b':[b((.50,.88),"YOU'RE WEARING\nPEARLS.",'s',size=48,tail=.4)],
'8c':[jp((.90,.5),'キラッ',95,vert=True)],
'8d':[b((.50,.89),'THESE ARE MY\nOTHER PEARLS.','l',size=48,tail=.35)],
'8e':[jp((.88,.36),'ゴゴゴ',105,vert=True,grow=.4)],
'9a':[b((.83,.78),'OTHER...','s',size=60,tail=.4)],
'9b':[b((.80,.60),'...PEARLS.','s',size=64),jp((.10,.26),'カチッ',100,vert=True)],
'9c':[('focus','l',420,1500,90,dict(sq=.8,seed=3,wd=8))],
'10a':bang('BANG!',(.40,.84),380,-5,'バン',(.52,.17),190),
'10b':[jp((.15,.35),'ズルズル',110,vert=True)],
'10c':[fx((.74,.84),'CLINK',140,rot=7,fill=Wh)],
'11a':[fx((.40,.24),'RRRING!',150,rot=-6)],
'11b':[b((.20,.36),'LOUD.','s',size=60)],
'11c':bang('BANG!',(.40,.83),165,4,'バン',(.92,.22),80,r0=230,burst=60,n=100),
'11d':[b((.72,.15),'BRIGHT.','s',size=50)],
'11e':bang('BANG!',(.52,.83),165,-5,'バン',(.88,.22),80,r0=200,burst=60,n=90),
'11f':[b((.24,.20),'FERN.','s',size=58)],
'11g':bang('BANG!',(.27,.80),220,5,'バン',(.93,.25),95,r0=250,burst=70),
'11h':[jp((.10,.40),'シーン',95,vert=True,jit=.02)],
'12a':[fx((.72,.30),'RRRING!',190,rot=5)],
'12b':[b((.24,.20),'TALK.','s',size=72)],
'12c':[b((.76,.30),'MY OFFICE.\nNOW.',(.44,.42),kind='phone',size=62)],
'13a':[b((.46,.12),'SHRIMP.','e',size=58,tail=.5),b((.80,.72),'TONIGHT YOU SHOT\nA HYDRANT, A CLOWN,\nAND THE CLIENT.','e',size=50,tail=.55)],
'13b':[b((.72,.85),'ALL SOLVED.','s',size=54,tail=.45)],
'13c':[jp((.86,.45),'シーン',110,vert=True,jit=.02)],
'13d':[b((.20,.30),'THAT IS...','e',size=58),b((.80,.42),'OUR BEST MONTH\nEVER.','e',size=58,tail=.45)],
'14a':[b((.21,.34),'BUT I HAVE TO\nTAKE YOUR BADGE.','e',size=56,tail=.5)],
'14b':[b((.24,.14),'TAKE?','s',size=60)],
'14c':[],
'14d':[b((.80,.76),"THAT'S THEFT.",'s',size=70,tail=.45)],
'15a':bang('BANG!',(.30,.86),380,5,'バン',(.50,.17),190),
'15b':[jp((.14,.35),'ズルズル',110,vert=True)],
'15c':[fx((.72,.86),'TINK',140,rot=-6,fill=Wh)],
'16a':[cap((.04,.07),'THEN I SAW HIM.',size=58)],
'16b':[cap((.06,.80),'HAT.',size=54)],'16c':[cap((.06,.80),'COAT.',size=54)],'16d':[cap((.06,.80),'GUN.',size=54)],
'16e':[cap((.74,.80),'SHRIMP.',size=70)],
'17a':[b((.74,.14),'DROP IT.','s',size=56)],
'17b':[b((.27,.14),'YOU DROP IT.','s',kind='mirror',size=54)],
'17c':bang('BLAM!',(.30,.84),330,-6,'ガシャン',(.93,.45),130),
'17d':[],
'17e':[b((.78,.87),'HE WAS\nFAST.','s',size=54)],
'18a':[],'18b':[jp((.13,.42),'ズルズルッ',105,vert=True),fx((.72,.88),'SLUUURP',120,rot=-5,fill=Wh)],
'18c':[jp((.12,.45),'モグモグ',90,vert=True)],
'18d':[b((.21,.26),'NEEDS GARLIC.','s',size=68,tail=.55)],
'19a':[],'19b':[jp((.86,.36),'！',170,vert=True,jit=0)],
'19c':[b((.83,.30),'AND YOU.','s',size=66,tail=.5)],
'19d':[b((.25,.11),"YOU'VE BEEN READING\nTHIS THE WHOLE TIME.",'s',size=60,tail=.5)],
'20a':[('burst','gun',120,420,15,dict(core=R,w=9,seed=5)),fx((.50,.86),'BANG!',700,rot=6),jp((.88,.16),'バァン',250,vert=True,edge=K,fill=R,halo=Wh)],'21a':[],'0a':[]}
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
    C.text(at(1000,2560),'From the mind of Ken Wheadon,\nthe wonderful town of Cranberry Hills','talk',62,K,gap=1.2); C.text(at(1000,2725),'Motion capture data from mocap.cs.cmu.edu,\ncreated with funding from NSF EIA-0196217.','talk',36,K,gap=1.25)
FX={'07':[door],'02':[title],'00':[cover],'21':[end]}
