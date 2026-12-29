"""FRESH PASTA: every word, sound and impact line, panel by panel. m the blue shrimp whose eyes glow (the boy, or Mom at the fridge), o Mom, p the photographer, j the janitor."""
import math
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255); B=(24,98,222)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k)
fall_=lambda i,**k:('trail',f'u{i}',dict(tip=f'm{i}',rim=f'r{i}',**k))      # speed lines behind something that falls
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07,vert=True),**k}; return('sfx',at,t,size,k)
SPEED=lambda at,r0=420,n=110,**k:('focus',at,r0,2300,n,dict(dict(fill=K,seed=5,wd=12),**k))
PLOP=lambda at=(.5,.36):[('ticks',at,420,660,36,dict(fill=K,wd=9,sq=.62)),('focus',(.5,.42),800,2100,80,dict(fill=K,seed=2,wd=10,sq=.7))]
def finder(C,w,h,PT):      # what the photographer sees: the corners of the viewfinder and a cross in the middle
    m,l,t=.085*w,.15*w,int(11*C.k)
    for sx,x in((1,m),(-1,w-m)):
        for sy,y in((1,m*1.35),(-1,h-m*1.35)):
            for q,wd in((K,t*2),(Wh,t)): C.d.line([((x+sx*l)*C.k,y*C.k),(x*C.k,y*C.k),(x*C.k,(y+sy*l)*C.k)],fill=q,width=wd,joint='curve')
L={
'0a':[],
# ---- the kitchen, morning
'1a':[cap((.05,.07),'WHEN I WAS SEVEN,',size=62)],
'1b':[cap((.47,.80),'I HAD ONE RULE.',size=62)],
'2a':[b((.28,.12),'PICTURE DAY.','o',size=74,tail=.4),b((.70,.20),"DON'T STARE\nAT ANYTHING.",'o',size=84,tail=.35)],
'3a':[],
'3b':[jp((.90,.36),'ジーッ',110,jit=.02)],
'3c':[b((.40,.13),"YOU'RE STARING.",'o',size=56,tail=.45)],
'3d':[b((.75,.86),"I'M NOT STARING.",'m',size=66,tail=.4)],
'4a':[b((.74,.84),"I'M LOOKING.",'m',size=76,tail=.35)],
'4b':[SPEED('m',560,120),jp((.88,.32),'ゴゴゴ',190,grow=.3)],
'5a':[fx((.27,.16),'ZZZAP!',300,rot=-6,fill=B),jp((.90,.26),'ビビビ',140)],
'5b':[('focus',(.5,.5),620,2400,110,dict(fill=Wh,seed=6,wd=13)),fx((.70,.86),'SPROING!',210,rot=-6),jp((.10,.40),'ドロッ',160)],
'6a':[*PLOP(),fx((.80,.80),'PLOP!',220,rot=6)],
'6b':[b((.66,.14),"THAT'S LUNCH, THEN.",'o',size=78,tail=.4)],
# ---- picture day
'7a':[b((.80,.22),'NEXT.','p',size=110,tail=.4)],
'8a':[],
'8b':[jp((.24,.72),'ドン',190)],
'8c':[b((.30,.13),'LOOK AT THE CAMERA.','p',size=68,tail=.4)],
'9a':[cap((.05,.09),'I LOOKED AT THE FLOOR.',size=58)],
'9b':[cap((.05,.86),'I LOOKED AT THE CEILING.',size=58)],
'10a':[b((.23,.24),'UP HERE, BUDDY.\nAT THE CAMERA.','p',size=60,tail=.4)],
'10b':[b((.44,.86),'LOOK AT THE BIRDIE!','p',kind='shout',size=52,tail=.4)],
'10c':[('focus',(.5,.5),380,2200,110,dict(fill=K,seed=8,wd=14)),fx((.50,.14),'SQUEAK!',170,rot=-6,fill=Wh)],
'11a':[cap((.05,.05),'I LOOKED AT THE WALL.',size=62),fx((.76,.20),'SQUEAK!',190,rot=7,fill=Wh),fx((.80,.36),'SQUEAK!',150,rot=-5,fill=Wh),cap((.05,.90),'IT WAS A VERY GOOD WALL.',size=62)],
'12a':[b((.21,.26),'LOOK AT IT.','p',size=58,tail=.45)],
'12b':[b((.20,.20),'LOOK AT IT.','p',size=70,tail=.45)],
'12c':[SPEED('p',640,120),b((.27,.13),'LOOK AT IT!','p',kind='shout',size=96,tail=.4)],
'13a':[('focus','m',760,3000,150,dict(fill=Wh,seed=6,wd=18)),cap((.10,.86),'SO I LOOKED AT IT.',size=96),jp((.88,.22),'ゴゴゴゴ',220,grow=.3)],
'14a':[fx((.34,.86),'ZZZAP!',300,rot=-5,fill=B),jp((.92,.24),'ビビビ',140)],
'14b':[('focus',(.5,.4),640,2600,120,dict(fill=K,seed=6,wd=15)),fx((.74,.86),'SPROING!',230,rot=-6),jp((.11,.36),'ドバァ',200)],
'15a':[jp((.13,.30),'ズルッ',130)],
'15b':[*[fall_(i,fill=Wh,seed=i) for i in range(3)],jp((.87,.30),'ヒュー',130)],
'15c':[fx((.22,.20),'PLOP!',240,rot=-6)],
'16a':[jp((.10,.40),'シーン',130,jit=.02)],
'16b':[b((.28,.82),'THAT WAS A RENTAL.','p',size=78,tail=.45)],
'17a':[jp((.92,.30),'ゴシゴシ',110)],
'17b':[b((.28,.14),'I RENTED TWO.','p',size=78,tail=.4)],
'18a':[b((.23,.20),'OKAY. MAYBE JUST\nCLOSE YOUR EYES.','p',size=60,tail=.4)],
'18b':[],
'18c':[fx((.70,.86),'SHUT.',120,rot=-5,fill=Wh)],
'19a':[('fn',finder),b((.33,.10),'PERFECT.',size=88),b((.68,.90),'HOLD IT.',size=88)],
'20a':[('focus','hit',300,2600,150,dict(fill=Wh,seed=4,wd=20)),('burst','hit',110,420,14,dict(w=6)),fx((.26,.82),'FLASH!',270,rot=-6,fill=Wh,halo=K,edge=K)],
'20b':[SPEED('m',620,150),fx((.24,.18),'POP!',230,rot=-7),jp((.90,.36),'カッ',190)],
'21a':[('focus',(.5,.42),620,3000,150,dict(fill=K,seed=4,wd=17)),fx((.52,.87),'ZZZAP!',430,rot=-5,fill=B),jp((.90,.20),'ビビビ',200)],
'22a':[('focus',(.5,.35),760,3000,150,dict(fill=K,seed=6,wd=20)),fx((.50,.905),'SHLORP!',430,rot=-5,halo=Wh),jp((.12,.24),'ドバァ',250)],
'23a':[jp((.13,.40),'ズルズル',115)],
'23b':[*[fall_(i,seed=i) for i in(0,1,2,'t')],jp((.86,.60),'ヒュー',130)],
'23c':[fx((.80,.84),'PLOP!',220,rot=5),cap((.04,.84),'THE CAMERA WAS FINE.',size=58)],
'24a':[],
'24b':[fx((.30,.86),'SLURP!',140,rot=-5,fill=Wh)],
'24c':[b((.44,.86),"MMM. OH, THAT'S GOOD.",'j',size=52,tail=.4)],
'24d':[b((.76,.20),'TASTES LIKE\nFETTUCCINE.','j',size=66,tail=.4),b((.80,.80),'ON RICE.','j',size=72,tail=.35)],
# ---- that night
'25a':[cap((.10,.16),'THAT NIGHT.',size=62)],
'25b':[],
'26a':[],
'26b':[b((.24,.24),"OH. IT'S LOVELY.",'m',size=66,tail=.4)],
'26c':[SPEED('m',560,120),jp((.90,.34),'ゴゴゴ',170,grow=.3)],
'27a':[fx((.44,.84),'ZZZAP!',270,rot=-5,fill=B)],
'27b':[('focus',(.5,.5),560,2400,110,dict(fill=Wh,seed=6,wd=13)),fx((.52,.88),'SPROING!',170,rot=-6)],
'27c':[fx((.50,.16),'PLOP!',170,rot=5)],
'28a':[b((.27,.10),"YOU'RE STARING.",'o',size=76,tail=.4),b((.62,.22),'I WAS JUST LOOKING.','m',size=92,tail=.35)],
'29a':[]}
# places on whole pages are written for a 2000 x 2900 sheet; at() puts them on the print page
def title(C):
    C.sfx(at(1000,2540),'FRESH PASTA',340,rot=-4,fill=B,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2775),'A SHRIMP DETECTIVE BONUS COMIC','talk',66,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,280),'FRESH PASTA',400,rot=-3,fill=Wh,edge=K,halo=B,seed=9,jit=.07); C.text(at(1000,620),'MELIKOI, AGED SEVEN','talk',78,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'BONUS COMIC',size=74,dark=True)
def end(C):
    C.sfx(at(1000,480),'THE END',300,rot=-3,fill=Wh,edge=K,halo=R,seed=3); (x0,y0),(x1,y1)=at(210,2460),at(1790,2800); C.d.rectangle([v*C.k for v in(x0,y0,x1,y1)],fill=Wh,outline=K,width=6*C.k)
    C.text(at(1000,2560),'From the mind of Ken Wheadon,\nThe Wonderful Town of Cranberry Hills','talk',62,K,gap=1.2); C.text(at(1000,2725),'Motion capture data from mocap.cs.cmu.edu,\ncreated with funding from NSF EIA-0196217.','talk',36,K,gap=1.25)
FX={'02':[title],'00':[cover],'29':[end]}
