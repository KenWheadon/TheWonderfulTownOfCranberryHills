"""SERVED COLD: every word, sound and impact line, panel by panel. s Shrimp (red), m Melikoi (blue)."""
import math,random
from PIL import Image,ImageDraw
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255); B=(24,98,222)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k); RAIN=lambda n,seed=1:('rain',n,dict(seed=seed))
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07,vert=True),**k}; return('sfx',at,t,size,k)
def bang(word,at,size,rot,ja,jat,js,n=130,r0=330,r1=2300,burst=95,gun='gun',**k):
    return [('focus','hit',r0,r1,n,dict(fill=K,seed=4,wd=17))]+([('burst',gun,burst*.42,burst*1.5,12,dict(core=R,w=6))] if burst else [])+[jp(jat,ja,js,seed=7),fx(at,word,size,rot=rot,**k)]
SPEED=lambda at,r0=420,n=110,**k:('focus',at,r0,2300,n,dict(fill=K,seed=5,wd=12,**k))
def glare(eyes,r0,r1,n=16):        # light bursting out of his eyes
    return('fn',lambda C,w,h,PT:[C.burst((x*w,y*h),r0,r1,n,i+1,Wh,B,6) for i,(x,y) in enumerate(eyes)])
def stars(P_):       # happy sparkles
    def go(C,w,h,PT):
        for x,y,r in P_:
            x*=w;y*=h; q=[]
            for i in range(8): a=i*math.pi/4; k=r if i%2==0 else r*.22; q.append(((x+k*math.cos(a))*C.k,(y+k*math.sin(a))*C.k))
            C.d.polygon(q,fill=Wh); C.d.line(q+q[:2],fill=K,width=5*C.k,joint='curve')
    return('fn',go)
L={
'1a':[RAIN(90),cap((.045,.05),'A SHRIMP.',size=60),cap((.09,.155),'IN A TRENCH COAT.',size=60)],
'1b':[RAIN(50,2),cap((.05,.80),"I'D BEEN HUNTING HIM\nFOR NINETEEN DAYS.",size=58)],
'2a':[cap((.05,.04),'HE COULD BE ANYWHERE.',size=74)],
'3a':[b((.20,.16),'FOUND HIM.','s',size=60,tail=.5)],
'3b':bang('BANG!',(.24,.84),300,-5,'バン',(.93,.24),170,r0=330),
'3c':[fx((.78,.26),'PLOP',140,rot=-6,fill=Wh)],
'4a':[b((.60,.88),'WRONG\nSHRIMP.','s',size=48,tail=.4)],
'4b':[b((.70,.88),'AHEM.','m',size=52,tail=.4)],
'4c':[b((.24,.84),'IT WAS ME.','m',size=84,tail=.45),jp((.92,.24),'ドン',210)],
'5a':[b((.18,.24),'QUIET.','s',size=56,tail=.5),b((.80,.80),"I'M HUNTING.",'s',size=56,tail=.45)],
'5b':[SPEED('m',520,110),b((.215,.16),'IT WAS ME!','m',kind='shout',size=66,tail=.4),b((.82,.18),'I DID IT!','m',kind='shout',size=66,tail=.4),b((.72,.87),'I TURNED HER\nINTO SPAGHETTI!','m',kind='shout',size=60,tail=.35)],
'5c':[b((.20,.78),'WITH MY\nEYES!','m',kind='shout',size=70,tail=.4),jp((.93,.34),'クワッ',110)],
'6a':[b((.18,.82),'GET IN LINE.','s',size=64,tail=.45)],
'6b':[jp((.90,.30),'ガーン',190)],
'7a':[jp((.92,.44),'カッ',150)],
'7b':[fx((.74,.86),'ZZZAP!',250,rot=-5,fill=B),jp((.07,.40),'ビビビ',130)],
'7c':[fx((.40,.60),'FLUMP',140,rot=-6,fill=Wh)],
'8a':[fx((.30,.86),'SLURP',130,rot=-8,fill=Wh)],
'8b':[b((.60,.88),'SAME RECIPE...','s',size=46,tail=.4)],
'8c':[b((.26,.86),'...AS MY WIFE.','s',size=70,tail=.45)],
'9a':[b((.78,.80),'OH, FOR...','m',size=58,tail=.5)],
'9b':[b((.32,.08),'HERE.','m',size=56,tail=.72),b((.62,.90),'MY ADDRESS.','m',size=52,tail=.3)],
'9c':[b((.55,.90),'COME\nHUNT ME.','m',size=60,tail=.4)],
'10a':[],
'10b':[b((.22,.80),'A LEAD.','s',size=68,tail=.45)],
'11a':[cap((.04,.06),'NINETEEN DAYS OF POLICE WORK.',size=58)],
'11b':[cap((.04,.05),'AND FINALLY...',size=58),cap((.50,.90),'...I HAD HIS ADDRESS.',size=58)],
'12a':[jp((.10,.40),'ゴゴゴゴ',150,grow=.3)],
'12b':[jp((.93,.42),'ズラッ',170)],
'13a':[jp((.93,.34),'ジーッ',120,jit=.02)],
'13b':[b((.80,.78),'HANDSOME.','s',size=62,tail=.5)],
'13c':[b((.24,.20),'DETECTIVE SHRIMP.','m',size=58,tail=.5),jp((.93,.46),'スッ',130)],
'14a':[b((.22,.16),'AT LAST...','m',size=62,tail=.45),b((.78,.86),'...WE MEET.','m',size=80,tail=.45),jp((.93,.28),'ドン',190)],
'14b':[b((.60,.88),'MELIKOI.','s',size=54,tail=.4)],
'14c':[stars([(.14,.16,70),(.86,.12,54),(.90,.42,38),(.10,.46,40)]),b((.54,.89),'YOU KNOW\nMY NAME!','m',size=56,tail=.4)],
'15a':[b((.20,.14),"IT'S ON THE CARD.",'s',size=62,tail=.5)],
'15b':[jp((.90,.34),'シーン',120,jit=.02)],
'16a':[b((.25,.80),'YOU TURNED MY WIFE\nINTO SPAGHETTI.','s',size=60,tail=.45)],
'16b':[b((.78,.87),'WHY?','s',size=96,tail=.45)],
'17a':[b((.78,.32),'BECAUSE\nOF YOU!','m',kind='shout',size=62,tail=.4)],
'17b':[b((.22,.70),'THE HAT!','m',kind='shout',size=70,tail=.4)],
'17c':[b((.78,.34),'THE COAT!','m',kind='shout',size=70,tail=.4)],
'17d':[b((.22,.70),'THE VOICE!','m',kind='shout',size=70,tail=.4)],
'18a':[SPEED('m',760,140),b((.30,.11),'YOU ARE SO...','m',kind='shout',size=88,tail=.35),b((.76,.24),'DAMN...','m',kind='shout',size=104,tail=.3),fx((.50,.86),'COOL!',560,rot=-5,fill=B,halo=Wh)],
'19a':[b((.80,.76),'GO ON.','s',size=62,tail=.5)],
'19b':[b((.73,.80),'I BOUGHT\nTHE SAME HAT!','m',kind='shout',size=62,tail=.4)],
'19c':[b((.80,.76),"TAG'S STILL ON.",'s',size=58,tail=.5)],
'20a':[cap((.04,.10),'THE NIGHT WAS WET.',size=58)],
'20b':[cap((.04,.12),'LIKE...',size=58),cap((.64,.72),'...WATER.',size=58)],
'20c':[b((.80,.74),'I CAN HEAR YOU.','s',size=54,tail=.5)],
'20d':[b((.21,.22),"THAT'S\nNARRATION!",'m',kind='shout',size=60,tail=.4),b((.67,.84),"YOU'RE NOT SUPPOSED\nTO HEAR IT!",'m',kind='shout',size=54,tail=.35)],
'21a':[b((.24,.78),'NOBODY SHOULD\nBE ALLOWED TO BE\nTHAT COOL.','m',size=56,tail=.45)],
'21b':[b((.24,.10),"IT'S...",'m',size=64,tail=.4),b((.72,.90),'...A CRIME.','m',size=88,tail=.4),jp((.92,.34),'ゴゴゴ',170,grow=.3)],
'22a':[jp((.93,.44),'ピクッ',110)],
'22b':[b((.24,.10),"THAT'S...",'s',size=66,tail=.45),b((.70,.90),'...MY LINE.','s',size=88,tail=.4),jp((.92,.40),'チャキッ',130)],
'23a':[('focus',(.50,.42),620,2400,150,dict(fill=K,seed=4,wd=17)),fx((.27,.12),'BANG!',400,rot=-6),fx((.68,.86),'ZZZAP!',400,rot=-5,fill=B),jp((.92,.24),'ドドド',190)],
'24a':[b((.30,.84),'NYAAAAAAAH!','m',kind='shout',size=80,tail=.3)],
'24b':[fx((.17,.16),'BANG.',150,rot=-5,fill=Wh),fx((.21,.30),'BANG.',150,rot=4,fill=Wh),fx((.17,.44),'BANG.',150,rot=-4,fill=Wh),jp((.92,.32),'モコモコ',150,grow=.2)],
'25a':[],
'25b':[jp((.88,.30),'スチャッ',90)],
'25c':[b((.75,.80),"IT'S BRIGHT IN HERE.",'s',size=62,tail=.45)],
'25d':[b((.20,.24),'SUNGLASSES?','m',size=60,tail=.4),b((.24,.82),'AT NIGHT?','m',kind='shout',size=64,tail=.4)],
'26a':[fx((.52,.86),'FLUMP',150,rot=-4,fill=Wh)],
'26b':[fx((.24,.14),'PING!',260,rot=-6,fill=Wh),fx((.70,.86),'ZZZAP!',280,rot=-4,fill=B),jp((.93,.30),'キーン',150)],
'27a':[b((.22,.82),'OH...','m',size=60,tail=.4),b((.80,.14),'THAT IS SO...','m',size=60,tail=.4)],
'27b':[b((.20,.14),'DAMN...','m',size=72,tail=.4),b((.76,.87),'...COOL.','m',size=88,tail=.4)],
'28a':[SPEED('hit',520,110),jp((.92,.26),'ドロッ',150)],
'28b':[fx((.76,.20),'PLOP',170,rot=-6,fill=Wh)],
'29a':[jp((.92,.42),'シーン',110,jit=.02)],
'29b':[b((.76,.88),'I KNOW.','s',size=100,tail=.4)],
'30a':[],'0a':[]}
# places on whole pages are written for a 2000 x 2900 sheet; at() puts them on the print page
def title(C):
    C.sfx(at(1000,2440),'SERVED COLD',360,rot=-4,fill=B,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2720),'A SHRIMP DETECTIVE MYSTERY','talk',66,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,280),'SERVED COLD',390,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,620),'A SHRIMP DETECTIVE MYSTERY','talk',78,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 5',size=74,dark=True)
def end(C):
    C.sfx(at(1000,560),'THE END',300,rot=-3,fill=Wh,edge=K,halo=R,seed=3); (x0,y0),(x1,y1)=at(210,2460),at(1790,2800); C.d.rectangle([v*C.k for v in(x0,y0,x1,y1)],fill=Wh,outline=K,width=6*C.k)
    C.text(at(1000,2560),'From the mind of Ken Wheadon,\nthe wonderful town of Cranberry Hills','talk',62,K,gap=1.2); C.text(at(1000,2725),'Motion capture data from mocap.cs.cmu.edu,\ncreated with funding from NSF EIA-0196217.','talk',36,K,gap=1.25)
FX={'02':[title],'00':[cover],'30':[end]}
