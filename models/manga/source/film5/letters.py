"""SERVED COLD: every word, sound and impact line, panel by panel. s Shrimp (red), m Melikoi (blue)."""
import math,random
from PIL import Image,ImageDraw
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255); B=(24,98,222)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k); RAIN=lambda n,seed=1,**k:('rain',n,dict(seed=seed,**k))
fall_=lambda i,**k:('trail',f'u{i}',dict(tip=f'm{i}',rim=f'r{i}',**k))      # speed lines behind something that falls
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07,vert=True),**k}; return('sfx',at,t,size,k)
def bang(word,at,size,rot,ja,jat,js,n=130,r0=330,r1=2300,burst=95,gun='gun',**k):
    return [('focus','hit',r0,r1,n,dict(fill=K,seed=4,wd=17))]+([('burst',gun,burst*.42,burst*1.5,12,dict(core=R,w=6))] if burst else [])+[jp(jat,ja,js,seed=7),fx(at,word,size,rot=rot,**k)]
SPEED=lambda at,r0=420,n=110,**k:('focus',at,r0,2300,n,dict(fill=K,seed=5,wd=12,**k))
def stars(P_):       # happy sparkles
    def go(C,w,h,PT):
        for x,y,r in P_:
            x*=w;y*=h; q=[]
            for i in range(8): a=i*math.pi/4; k=r if i%2==0 else r*.22; q.append(((x+k*math.cos(a))*C.k,(y+k*math.sin(a))*C.k))
            C.d.polygon(q,fill=Wh); C.d.line(q+q[:2],fill=K,width=5*C.k,joint='curve')
    return('fn',go)
def tear(x,y0,y1,r):       # one tear, from (x,y0) down to a drop at (x,y1). Shares of the panel, r of its width
    def go(C,w,h,PT):
        X,A,B,q=x*w,y0*h,y1*h,r*w; e=lambda t:.13+.87*max(0,t)**2.6; n=30; T=[i/n for i in range(n+1)]
        side=[(q*e(t),A+(B-A)*t) for t in T]+[(q*math.cos(a),B+q*1.12*math.sin(a)) for a in(math.pi/2*i/16 for i in range(1,17))]
        P_=[((X+d)*C.k,y*C.k) for d,y in side]+[((X-d)*C.k,y*C.k) for d,y in side[::-1]]
        C.d.polygon(P_,fill=Wh); C.d.line(P_+P_[:2],fill=K,width=int(5*C.k),joint='curve')
        g=q*.62; C.d.arc([(X-g)*C.k,(B-g)*C.k,(X+g)*C.k,(B+g*1.15)*C.k],15,95,fill=K,width=int(5*C.k))
    return('fn',go)
L={
# ---- the street
'1a':[RAIN(190,ln=(60,260)),cap((.09,.09),'A SHRIMP.',size=62),cap((.13,.19),'IN A TRENCH COAT.',size=62)],
'1b':[RAIN(60),cap((.07,.76),"I'D BEEN HUNTING HIM\nFOR NINETEEN DAYS.",size=50)],
'1c':[RAIN(30)],
'2a':[RAIN(170,ln=(80,300),w=(1.5,3.6)),cap((.10,.09),'HE COULD BE ANYWHERE.',size=78)],
'3a':[RAIN(110)],
'3b':[RAIN(20),b((.82,.20),'FOUND HIM.','s',size=60,tail=.5)],
'3c':[RAIN(40),jp((.13,.30),'シーン',130,jit=.02)],
'3d':[jp((.88,.80),'スッ',130)],
'4a':bang('BANG!',(.24,.84),310,8,'バン',(.62,.17),190,r0=520,r1=2600),
'4b':[('focus',(.5,.5),620,2400,110,dict(fill=Wh,seed=6,wd=13)),jp((.11,.42),'ドロッ',160),fx((.74,.86),'SPROING!',200,rot=-7)],
'5a':[jp((.14,.40),'ズルッ',120)],
'5b':[*[fall_(i,fill=Wh,seed=i) for i in(0,1,2,'t')],jp((.86,.32),'ヒュー',130)],
'5c':[('ticks',(.5,.36),420,660,36,dict(fill=K,wd=9,sq=.62)),('focus',(.5,.42),800,2100,80,dict(fill=K,seed=2,wd=10,sq=.7)),fx((.80,.80),'PLOP!',220,rot=6)],
'6a':[b((.24,.78),'WRONG SHRIMP.','s',size=58,tail=.45)],
'6b':[b((.80,.76),'AHEM.','m',size=62,tail=.5)],
'6c':[],
'6d':[jp((.90,.72),'ジーッ',110,jit=.02)],
'7a':[RAIN(150,ln=(80,300)),b((.30,.75),'IT WAS ME.','m',size=100,tail=.4),jp((.86,.26),'ドン',260)],
'8a':[b((.20,.24),'QUIET.','s',size=58,tail=.5),b((.78,.76),"I'M HUNTING.",'s',size=58,tail=.45)],
'8b':[SPEED('m',420,110),b((.40,.13),'IT WAS ME!','m',kind='shout',size=62,tail=.4)],
'8c':[SPEED('m',420,110),b((.56,.86),'I DID IT!','m',kind='shout',size=62,tail=.4)],
'8d':[SPEED('m',620,130),b((.35,.80),'I TURNED HER\nINTO SPAGHETTI!','m',kind='shout',size=66,tail=.35)],
'9a':[('focus','m',560,2400,120,dict(fill=K,seed=5,wd=12)),b((.24,.78),'WITH MY\nEYES!','m',kind='shout',size=84,tail=.4),jp((.90,.36),'クワッ',130)],
'9b':[b((.73,.82),'GET IN LINE.','s',size=80,tail=.45)],
'10a':[('focus',(.5,.5),560,2200,120,dict(fill=K,seed=8,wd=13)),jp((.88,.42),'ガーン',150)],
'10b':[jp((.12,.44),'カッ',160)],
'10c':[fx((.40,.86),'ZZZAP!',290,rot=-6,fill=B),jp((.90,.28),'ビビビ',140)],
'11a':[('focus',(.55,.60),700,3000,150,dict(fill=Wh,seed=6,wd=18)),fx((.50,.915),'SPROING!',360,rot=-5,fill=Wh,halo=K),jp((.12,.62),'ドバァ',230)],
'12a':[jp((.14,.40),'ズルズル',105)],
'12b':[*[fall_(i,fill=Wh,seed=i) for i in range(3)],jp((.86,.30),'ヒュー',125)],
'12c':[fx((.26,.80),'SPLORT!',190,rot=-6),jp((.90,.30),'ホカホカ',95)],
'13a':[],
'13b':[jp((.88,.34),'ズルズルッ',110),fx((.36,.86),'SLURP!',150,rot=-5,fill=Wh)],
'13c':[b((.76,.76),'SAME RECIPE...','s',size=58,tail=.45)],
'13d':[b((.32,.84),'...AS MY WIFE.','s',size=80,tail=.45)],
'14a':[b((.80,.76),'OH, FOR...','m',size=62,tail=.5)],
'14b':[b((.24,.10),'HERE.','m',size=72,tail=.5),b((.56,.90),'MY ADDRESS.','m',size=58,tail=.25)],
'14c':[b((.56,.86),'COME\nHUNT ME.','m',size=66,tail=.4)],
'15a':[],
'15b':[b((.80,.80),'A LEAD.','s',size=78,tail=.5)],
# ---- his office
'16a':[cap((.10,.12),'NINETEEN DAYS OF POLICE WORK.',size=60)],
'16b':[cap((.08,.07),'AND FINALLY...',size=60),cap((.44,.83),'...I HAD HIS ADDRESS.',size=60)],
'17a':[],'17b':[jp((.11,.40),'ゴゴゴゴ',190,grow=.3)],
'18a':[jp((.90,.40),'ジーッ',130,jit=.02)],
'18b':[b((.80,.78),'HANDSOME.','s',size=68,tail=.5)],
'18c':[b((.235,.13),'SHRIMP DETECTIVE.','m',size=60,tail=.5),jp((.90,.46),'スッ',140)],
'19a':[b((.80,.74),'AT LAST...','m',size=64,tail=.45)],
'19b':[b((.72,.82),'...WE MEET.','m',size=100,tail=.4),jp((.14,.30),'ドン',240)],
'20a':[b((.52,.87),'MELIKOI.','s',size=60,tail=.4)],
'20b':[stars([(.16,.14,70),(.84,.12,54),(.88,.40,38),(.12,.44,40)]),b((.52,.87),'YOU KNOW\nMY NAME!','m',size=60,tail=.4)],
'20c':[b((.20,.52),"IT'S ON THE CARD.",'s',size=64,tail=.5)],
'20d':[jp((.88,.44),'シーン',130,jit=.02)],
'21a':[b((.28,.80),'YOU TURNED MY WIFE\nINTO SPAGHETTI.','s',size=64,tail=.45)],
'21b':[b((.72,.84),'WHY?','s',size=130,tail=.45)],
'22a':[SPEED('m',420,100),b((.76,.30),'BECAUSE\nOF YOU!','m',kind='shout',size=70,tail=.4)],
'22b':[b((.36,.84),'THE HAT!',kind='shout',size=70)],
'22c':[b((.60,.17),'THE COAT!',kind='shout',size=70)],
'22d':[b((.38,.83),'THE VOICE!',kind='shout',size=70)],
'22e':[SPEED('m',420,100)],
'23a':[('focus',('m',0,0),620,3200,170,dict(fill=Wh,seed=6,wd=18)),b((.30,.12),'YOU ARE SO...','m',kind='shout',size=96,tail=.35),b((.74,.24),'DAMN...','m',kind='shout',size=112,tail=.3),fx((.50,.84),'COOL!',640,rot=-5,fill=B,halo=Wh)],
'24a':[b((.80,.76),'GO ON.','s',size=66,tail=.5)],
'24b':[b((.72,.82),'I BOUGHT\nTHE SAME HAT!','m',kind='shout',size=72,tail=.4)],
'24c':[jp((.86,.30),'プラン',95)],
'24d':[b((.58,.80),"TAG'S\nSTILL ON.",'s',size=60,tail=.45)],
'25a':[cap((.05,.10),'THE NIGHT WAS WET.',size=58)],
'25b':[cap((.05,.14),'LIKE...',size=58),cap((.72,.62),'...WATER.',size=58)],
'25c':[b((.22,.70),'I CAN HEAR YOU.','s',size=60,tail=.5)],
'25d':[b((.23,.24),"THAT'S\nNARRATION!",'m',kind='shout',size=62,tail=.4),b((.68,.84),"YOU'RE NOT SUPPOSED\nTO HEAR IT!",'m',kind='shout',size=56,tail=.35)],
'26a':[b((.25,.72),'NOBODY SHOULD\nBE ALLOWED TO BE\nTHAT COOL.','m',size=58,tail=.45)],
'26b':[b((.24,.12),"IT'S...",'m',size=70,tail=.4),b((.70,.80),'...A CRIME.','m',size=100,tail=.4),jp((.89,.30),'ゴゴゴ',190,grow=.3)],
'27a':[jp((.90,.46),'ピクッ',100)],
'27b':[jp((.88,.36),'スッ',150)],
'27c':[b((.25,.12),"THAT'S...",'s',size=70,tail=.45),b((.72,.88),'...MY LINE.','s',size=96,tail=.4),jp((.90,.34),'チャキッ',140)],
'28a':[('focus','hit',430,3000,150,dict(fill=K,seed=4,wd=17)),('burst','gun',44,160,12,dict(core=R,w=6)),fx((.27,.13),'BANG!',430,rot=-6),fx((.66,.87),'ZZZAP!',430,rot=-5,fill=B),jp((.89,.22),'ドドド',210)],
'29a':[b((.30,.82),'NYAAAAAAAH!','m',kind='shout',size=90,tail=.3)],
'29b':[fx((.20,.12),'BANG.',170,rot=-5,fill=Wh),jp((.89,.30),'モコモコ',160,grow=.2)],
'30a':[fx((.22,.14),'BANG.',190,rot=-5,fill=Wh),fx((.25,.84),'BANG.',190,rot=4,fill=Wh),jp((.89,.24),'ゴゴゴゴ',190,grow=.3)],
'30b':[jp((.88,.46),'…',150,jit=0)],
'31a':[],
'31b':[jp((.87,.34),'スチャッ',105)],
'31c':[b((.72,.84),"IT'S BRIGHT IN HERE.",'s',size=66,tail=.45)],
'31d':[b((.24,.26),'SUNGLASSES?','m',size=66,tail=.4),b((.26,.80),'AT NIGHT?','m',kind='shout',size=74,tail=.4)],
'32a':[fx((.70,.84),'FLUMP!',240,rot=-4,fill=Wh),jp((.91,.40),'ドサッ',130)],
'32b':[fx((.28,.14),'PING!',330,rot=-6,fill=Wh),jp((.10,.76),'キーン',170)],
'33a':[b((.17,.78),'OH...','m',size=66,tail=.4),b((.80,.24),'THAT IS SO...','m',size=64,tail=.4)],
'33b':[b((.23,.12),'DAMN...','m',size=84,tail=.4),b((.72,.86),'...COOL.','m',size=110,tail=.4)],
'34a':[('focus',(.5,.45),760,3000,150,dict(fill=K,seed=6,wd=20)),fx((.50,.905),'SHLORP!',430,rot=-5,fill=Wh,halo=K,edge=K),jp((.12,.24),'ドバァ',250)],
'35a':[jp((.13,.44),'ズルズル',115)],
'35b':[*[fall_(i,fill=Wh,seed=i) for i in(0,1,2,'t')],jp((.86,.62),'ヒュー',130)],
'35c':[('ticks',(.5,.34),400,640,34,dict(fill=K,wd=9,sq=.62)),('focus',(.5,.42),800,2100,80,dict(fill=K,seed=2,wd=10,sq=.7)),fx((.20,.78),'PLOP!',220,rot=-6)],
'36a':[jp((.90,.44),'シーン',130,jit=.02)],
'36c':[],
'36b':[tear(.757,.372,.450,.0195),b((.79,.80),'I PAID\nFORTY.','s',size=110,tail=.35)],
'37a':[],'0a':[]}
# places on whole pages are written for a 2000 x 2900 sheet; at() puts them on the print page
def title(C):
    C.sfx(at(1000,2540),'SERVED COLD',330,rot=-4,fill=B,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2775),'A SHRIMP DETECTIVE MYSTERY','talk',66,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,280),'SERVED COLD',390,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,620),'A SHRIMP DETECTIVE MYSTERY','talk',78,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 5',size=74,dark=True)
def end(C):
    C.sfx(at(1000,560),'THE END',300,rot=-3,fill=Wh,edge=K,halo=R,seed=3); (x0,y0),(x1,y1)=at(210,2460),at(1790,2800); C.d.rectangle([v*C.k for v in(x0,y0,x1,y1)],fill=Wh,outline=K,width=6*C.k)
    C.text(at(1000,2560),'From the mind of Ken Wheadon,\nThe Wonderful Town of Cranberry Hills','talk',62,K,gap=1.2); C.text(at(1000,2725),'Motion capture data from mocap.cs.cmu.edu,\ncreated with funding from NSF EIA-0196217.','talk',36,K,gap=1.25)
FX={'02':[title],'00':[cover],'37':[end]}
