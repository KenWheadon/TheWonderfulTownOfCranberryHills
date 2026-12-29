"""FARTY BOYS: every word, sound and impact line, panel by panel. Places are shares of the panel, or the name of a point in the picture.
The words of the song are Ken's. They run through the book on red ribbons with notes, in his order and with his commas. Everything that is spoken is in bubbles.
n the noisy man, k the officer (he), j the officer (she), s Shrimp Detective, l the librarian, q the mime, b bongos, c crisps."""
import math,random
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k); song=lambda at,t,size=84,**k:('song',at,t,size,k)
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07,vert=True),**k}; return('sfx',at,t,size,k)
RUSH=lambda at,r0=420,r1=2300,n=110,fill=K,**k:('focus',at,r0,r1,n,dict(fill=fill,**{'seed':5,'wd':12,**k}))
def shake(at,n=3,gap=26,l=190,flip=1,fill=K,w=7,ang=0):      # curved strokes beside something that moves up and down
    def go(C,W_,H_,PT):
        x0,y0=at[0]*W_,at[1]*H_
        for i in range(n):
            q=[]; h=l*(1-.22*i)
            for j in range(13): u=j/12*2-1; dx,dy=flip*(i*gap+18*(1-u*u)),u*h/2; c,s=math.cos(ang),math.sin(ang); q.append(((x0+dx*c-dy*s)*C.k,(y0+dx*s+dy*c)*C.k))
            C.d.line(q,fill=fill,width=int(w*C.k),joint='curve')
    return('fn',go)
SEE=lambda n=120,r0=560,fill=K:RUSH((.5,.5),r0,2400,n,fill,seed=6,wd=14)
L={
'0a':[],
# ---- the complaint
'1a':[cap((.09,.11),'HE WAS EXACTLY AS LOUD AS EVER.',size=62),b((.81,.42),'WOOOO!','n',kind='shout',size=70,tail=.5)],
'1b':[cap((.09,.80),'SO THE POLICE WENT TO SAY SOMETHING.',size=60),jp((.86,.36),'ドンドン',150,grow=.3)],
'2a':[b((.32,.13),'LOUDER!','n',kind='shout',size=150,tail=.35),fx((.36,.78),'BOOM!',400,rot=-7),fx((.62,.92),'CRASH!',420,rot=4),jp((.90,.42),'ジャーン',230,grow=.3)],
'3a':[b((.36,.16),"SIR, THERE'S BEEN A\nNOISE COMPLAINT!",'k',kind='shout',size=62,tail=.4)],
'3b':[jp((.91,.50),'ピタッ',110)],
'3c':[b((.21,.22),'BUT I WROTE\nA SONG!','n',size=70,tail=.4)],
'4a':[b((.70,.12),"IT'S CALLED,",'n',size=96,tail=.3)],
'5a':[jp((.92,.44),'シーン',120,jit=.02)],
'5b':[],
'5c':[],
'5d':[b((.24,.20),'ONE VERSE.','k',size=78,tail=.45)],
'6a':[fx((.20,.20),'CLICK.',130,rot=-8,fill=Wh),fx((.80,.16),'CLICK.',130,rot=6,fill=Wh),fx((.20,.52),'CLICK.',130,rot=5,fill=Wh),fx((.80,.50),'CLICK.',130,rot=-6,fill=Wh)],
'6b':[jp((.90,.40),'スゥゥ',150,grow=.4)],
# ---- first verse
'7a':[song((.50,.11),"I'M A FARTY BOY,",175,tip='n',tail=.4,rot=-4),fx((.24,.93),'BOOM!',300,rot=-7),fx((.80,.94),'TSSS!',240,rot=5,fill=Wh)],
'8a':[song((.50,.14),'YOU A FARTY BOY,',140,tip='n',rot=3)],
'8b':[jp((.90,.36),'……',150,jit=0,fill=K,edge=Wh)],
'9a':[song((.52,.14),"WE'RE ALL FARTY BOYS,",110,rot=-3)],
'9b':[song((.40,.14),'YEAH,',130,tip='n',rot=-5)],
'9c':[jp((.86,.40),'シーン',110,jit=.02)],
'10a':[song((.50,.16),'WE LIKE TO FARTY,',92,rot=-3),fx((.24,.80),'TAP',130,rot=-8),fx((.76,.78),'TAP',130,rot=7)],
'10b':[jp((.88,.42),'！？',150,fill=R,jit=0)],
'10c':[song((.46,.84),"WE'RE THE BOYS,",110,tip='n',rot=3)],
'11a':[RUSH('k',560,3000,150,Wh,seed=4,wd=20),fx((.50,.12),'WOO,',560,rot=-6,fill=Wh,halo=K,edge=K)],
'12a':[SEE(),jp((.90,.40),'ハッ',190)],
'12b':[],
'12c':[],
'13a':[song((.50,.80),"WE'RE THE BOYS,",92,rot=-2)],
'13b':[song((.50,.13),'FARTY',120,rot=-6,notes=0),fx((.50,.88),'BWOMP',110,rot=-6,fill=Wh)],
'13c':[song((.50,.13),'FARTY',120,rot=6,notes=0),fx((.50,.88),'BWOMP',110,rot=6,fill=Wh)],
'13d':[song((.50,.13),'FARTY',120,rot=-6,notes=0),fx((.50,.88),'BWOMP',110,rot=-6,fill=Wh)],
'13e':[song((.50,.86),'BOYS.',150,rot=-3)],
'14a':[jp((.64,.42),'シーン',130,jit=.02)],
'14b':[],
'14c':[b((.36,.86),'TWO VERSES.','k',size=70,tail=.4)],
# ---- second verse
'15a':[song((.44,.09),"I'M A FARTY BOY,",160,rot=-4,notes=1),song((.57,.215),'YOU A FARTY BOY,',160,rot=-4,seed=3,notes=-1),fx((.30,.93),'BOOM!',260,rot=-6),fx((.72,.94),'TSSS!',220,rot=5,fill=Wh)],
'16a':[song((.50,.86),"WE'RE ALL FARTY BOYS,",140,rot=-3)],
# the car: down, up, down
'16b':[song((.52,.13),'YEAH,',150,rot=-4),('ticks',(.47,.64),(200),(290),11,dict(sq=.62,span=(.35,2.79),wd=11,seed=3)),fx((.50,.88),'BWOMP!',150,rot=-6)],
'16c':[('trail',(.50,.62),dict(tip=(.50,.38),rim=(.86,.38),n=8,ghosts=0,seed=4,w=.55)),fx((.50,.16),'BOING!',185,rot=-8,fill=Wh)],
'16d':[('ticks',(.47,.64),(200),(290),11,dict(sq=.62,span=(.35,2.79),wd=11,seed=8)),fx((.50,.88),'BWOMP!',150,rot=5)],
'17a':[fx((.24,.24),'SLAP!',220,rot=-8)],
'17b':[song((.50,.13),'WE LIKE TO FARTY,',140,rot=-3)],
'18a':[RUSH((.5,.55),860,3000,150,seed=6,wd=20),song((.44,.085),"WE'RE THE BOYS,",170,rot=-4,notes=1),song((.74,.215),'WOO,',170,rot=-4,seed=4,notes=-1),fx((.30,.90),'BWOMP!',300,rot=-7),fx((.72,.95),'BWOMP!',250,rot=5)],
'19a':[song((.50,.12),"WE'RE THE BOYS,",150,rot=-3),fx((.18,.72),'BWOMP!',150,rot=-8,fill=Wh),fx((.82,.70),'BWOMP!',150,rot=8,fill=Wh)],
'19b':[song((.50,.86),'FARTY FARTY FARTY BOYS.',122,rot=3)],
# ---- Shrimp Detective arrives
'20a':[jp((.90,.44),'コツ コツ',90)],
'20b':[b((.28,.12),"THERE'S BEEN A\nNOISE COMPLAINT.",'s',size=78,tail=.4),fx((.26,.90),'BWOMP',130,rot=-6,fill=Wh)],
'21a':[b((.30,.12),'WE KNOW.','k',size=78,tail=.4),b((.68,.27),"WE'RE HANDLING IT.",'j',size=78,tail=.4),fx((.24,.90),'BWOMP',150,rot=-7),fx((.76,.92),'BWOMP',150,rot=6)],
'21b':[jp((.90,.40),'ジーッ',120,jit=.02)],
'22a':[],
'22b':[fx((.30,.16),'SWISH',150,rot=-8,fill=Wh),fx((.30,.88),'SWISH',150,rot=6,fill=Wh)],
'22c':[jp((.86,.30),'！',240,jit=0)],
# ---- third verse
'23a':[song((.44,.81),"I'M A FARTY BOY,",165,rot=-3,notes=1),song((.57,.92),'YOU A FARTY BOY,',165,rot=-3,seed=3,notes=-1)],
'24a':[song((.50,.80),"WE'RE ALL FARTY BOYS,",112,rot=-3)],
'24b':[song((.50,.13),'                ',100,rot=4)],
'24c':[song((.46,.17),'YEAH,',150,tip='j',rot=-5)],
'25a':[song((.40,.08),'WE LIKE TO FARTY,',140,rot=-3,notes=1),song((.58,.185),"WE'RE THE BOYS,",140,rot=-3,seed=3,notes=0),song((.80,.285),'WOO,',140,rot=-3,seed=4,notes=-1),fx((.20,.92),'BWOMP!',210,rot=-7),fx((.80,.93),'BWOMP!',210,rot=6)],
'26a':[song((.50,.86),"WE'RE THE BOYS,",130,tip='n',rot=3)],
'26b':[song((.50,.12),'FARTY',115,rot=-6,notes=0)],
'26c':[song((.50,.12),'FARTY',115,rot=6,notes=0),fx((.50,.90),'BWOMP',110,rot=-6,fill=Wh)],
'26d':[song((.50,.12),'FARTY',115,rot=-6,notes=0)],
'27a':[fx((.50,.14),'BOYS.',640,rot=-4),jp((.50,.875),'ドーン',330,rot=-5,vert=False)],
# ---- quiet
'28a':[jp((.93,.44),'シーン',130,jit=.02)],
'28b':[],
'28c':[],
'28d':[('cloud','toot',90,7,dict(over=True)),fx(('toot',-.10,-.20),'pffft.',150,rot=-6,fill=Wh)],
'29a':[],'29b':[],'29c':[],'29d':[],
'29e':[jp((.90,.44),'……',130,jit=0)],
'30a':[b((.33,.09),"I'D LIKE TO WITHDRAW",'s',size=88,tail=.25),b((.66,.19),'THE COMPLAINT.','s',size=100,tail=.3)],
'31a':[]}
# places on whole pages are written for a 2000 x 2900 sheet; at() puts them on the print page
def title(C):
    C.sfx(at(1000,2470),'FARTY BOYS',400,rot=-4,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2775),'A SHRIMP DETECTIVE BONUS COMIC','talk',66,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,290),'FARTY BOYS',415,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,590),'A SHRIMP DETECTIVE BONUS COMIC','talk',66,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'BONUS COMIC',size=74,dark=True)
def end(C):
    C.sfx(at(1000,480),'THE END',300,rot=-3,fill=Wh,edge=K,halo=R,seed=3); (x0,y0),(x1,y1)=at(210,2460),at(1790,2800); C.d.rectangle([v*C.k for v in(x0,y0,x1,y1)],fill=Wh,outline=K,width=6*C.k)
    C.text(at(1000,2560),'From the mind of Ken Wheadon,\nThe Wonderful Town of Cranberry Hills','talk',62,K,gap=1.2); C.text(at(1000,2725),'Motion capture data from mocap.cs.cmu.edu,\ncreated with funding from NSF EIA-0196217.','talk',36,K,gap=1.25)
FX={'04':[title],'00':[cover],'31':[end]}
