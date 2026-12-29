"""NOISE COMPLAINT, chapter 7: every word, sound and impact line, panel by panel. Places are shares of the panel, or the name of a point in the picture.
s Shrimp Detective, b bongos, c chips, l librarian, q mime, u loud look, h loud shirt, p bread, e elbows, k j the officers, n the noisy man."""
import math,random
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k); RAIN=lambda n,seed=1,**k:('rain',n,dict(seed=seed,**k))
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07,vert=True),**k}; return('sfx',at,t,size,k)
RUSH=lambda at,r0=420,r1=2300,n=110,fill=K,**k:('focus',at,r0,r1,n,dict(fill=fill,**{'seed':5,'wd':12,**k}))
TICK=lambda at,r0,r1,n=30,**k:('ticks',at,r0,r1,n,dict(fill=K,**{'wd':9,'sq':.62,**k}))
def star(r=95): return('burst','gun',r*.42,r*1.5,12,dict(core=R,w=6))
fall_=lambda i=0,**k:('trail',f'u{i}',dict(tip=f'm{i}',rim=f'r{i}',**k))      # speed lines behind something that falls
def bangs(*x,lines=K,r0=520): return [RUSH('gun',r0,3000,130,lines,seed=4,wd=17),star(),*x]
def shake(at,n=3,gap=26,l=190,flip=1,fill=K,w=7,ang=0):      # curved strokes beside something that trembles or moves up and down
    def go(C,W_,H_,PT):
        x0,y0=at[0]*W_,at[1]*H_
        for i in range(n):
            q=[]; h=l*(1-.22*i)
            for j in range(13): u=j/12*2-1; dx,dy=flip*(i*gap+18*(1-u*u)),u*h/2; c,s=math.cos(ang),math.sin(ang); q.append(((x0+dx*c-dy*s)*C.k,(y0+dx*s+dy*c)*C.k))
            C.d.line(q,fill=fill,width=int(w*C.k),joint='curve')
    return('fn',go)
L={
'0a':[],
# ---- the street, the office
'1a':[RAIN(190,ln=(60,260)),cap((.09,.09),'THIS CITY NEVER SLEEPS.',size=60)],
'1b':[RAIN(60,2),jp((.90,.40),'コツ コツ',100)],
'1c':[RAIN(30,3),jp((.90,.46),'ポコ ポコ',105,fill=R,halo=Wh),cap((.06,.80),'I FOUND OUT WHY.',size=54)],
'2a':[cap((.09,.07),'FOUR HUNDRED NOISE COMPLAINTS.',size=66),cap((.20,.125),'NOBODY WAS DOING ANYTHING ABOUT IT.',size=58)],
'3a':[jp((.92,.44),'ペラッ',95)],
'3b':[cap((.62,.90),'SO I DID.',size=84)],
# ---- the bongos
'4a':[RAIN(80),fx((.72,.86),'BONK-A-BONK',190,rot=-7),jp((.92,.22),'ポコポコ',130,grow=.3)],
'4b':[fx((.24,.16),'BONK!',130,rot=-8,fill=Wh),fx((.76,.84),'BONK!',130,rot=7,fill=Wh),shake((.36,.30),3,l=150,flip=-1),shake((.66,.30),3,l=150)],
'4c':[],
'5a':[b((.24,.20),"THERE'S BEEN A\nNOISE COMPLAINT.",'s',size=54,tail=.45)],
'5b':[b((.26,.14),'OH! SORRY, MAN.','b',size=62,tail=.45),b((.30,.84),'IS IT THE BONGOS?','b',size=66,tail=.4)],
'5c':[jp((.92,.46),'シーン',85,jit=.02)],
'6a':bangs(jp((.90,.24),'バン',220),fx((.26,.86),'BANG!',330,rot=-7)),
'6b':[RUSH((.5,.45),520,2100,120,seed=8,wd=13),jp((.89,.44),'！？',190,fill=R,jit=0)],
'7a':[RUSH((.5,.46),760,3000,150,seed=6,wd=20),fx((.50,.905),'SHLORP!',430,rot=-5,fill=Wh,halo=K,edge=K),jp((.12,.24),'ドバァ',250)],
'8a':[jp((.13,.36),'ズルズル',105)],
'8b':[*[fall_(i,fill=Wh,seed=i) for i in(0,1,2)],jp((.87,.24),'ヒュー',130)],
'8c':[RAIN(60),b((.24,.16),'IT WAS THE BONGOS.','s',size=62,tail=.45)],
# ---- the chips
'9a':[fx((.30,.14),'CRUNCH.',190,rot=-6)],
'9b':[fx((.30,.18),'CRUNCH.',150,rot=5,fill=Wh)],
'9c':[jp((.90,.36),'ガサ ガサ',95)],
'10a':[b((.24,.24),'NOISE COMPLAINT.','s',size=58,tail=.45)],
'10b':[b((.24,.18),'WHAT NOISE?','c',size=74,tail=.4)],
'10c':[fx((.76,.76),'CRUNCH.',250,rot=-7)],
'11a':bangs(jp((.60,.18),'バン',180),fx((.24,.84),'BANG!',300,rot=-7)),
'11b':[RUSH((.5,.44),620,2600,140,seed=6,wd=17),fx((.52,.90),'FWUMP!',330,rot=-5,fill=Wh,halo=K,edge=K),jp((.10,.26),'ドロッ',180)],
'12a':[*[fall_(i,fill=Wh,seed=i) for i in(0,1,'t')],jp((.12,.30),'ヒュー',140)],
'12b':[TICK((.5,.40),330,500,30),fx((.32,.86),'CRUNCH.',165,rot=-7)],
'12c':[b((.46,.84),'THAT NOISE.','s',size=60,tail=.4)],
# ---- the library
'13a':[jp((.90,.36),'シーン',170,jit=.02)],
'13b':[b((.70,.84),"I'M HERE ABOUT A\nNOISE COMPLAINT.",'s',size=56,tail=.45)],
'14a':[fx((.40,.12),'SHHH!',420,rot=-6,fill=Wh,halo=K,edge=K),jp((.90,.62),'シーッ',190,fill=R,halo=Wh)],
'14b':[jp((.90,.44),'ビクッ',120)],
'15a':bangs(jp((.60,.17),'バン',180),fx((.25,.84),'BANG!',300,rot=-7)),
'15b':[RUSH((.5,.44),620,2600,140,seed=6,wd=17),fx((.50,.88),'SPLURP!',320,rot=-5,fill=Wh,halo=K,edge=K),jp((.10,.26),'ドバァ',180)],
'16a':[fall_(0,fill=Wh),fall_('t',fill=Wh,n=9),jp((.10,.34),'ヒュー',120)],
'16b':[TICK((.5,.40),380,580,32),fx((.80,.80),'CLINK!',170,rot=7)],
'16c':[b((.25,.20),'LOUDEST SHUSH\nI EVER HEARD.','s',size=58,tail=.45)],
# ---- the mime
'17a':[jp((.90,.40),'シーン',150,jit=.02)],
'17b':[b((.24,.20),"I'VE HAD ELEVEN\nCOMPLAINTS\nABOUT YOU.",'s',size=56,tail=.45)],
'18a':[jp((.90,.36),'！？',170,fill=R,jit=0)],
'18b':[b((.25,.16),"DON'T YOU RAISE\nYOUR VOICE AT ME.",'s',size=62,tail=.45)],
'19a':bangs(jp((.60,.17),'バン',180),fx((.25,.84),'BANG!',300,rot=-7)),
'19b':[RUSH((.5,.44),620,2600,140,Wh,seed=6,wd=17),jp((.90,.36),'シーン',190,jit=.02)],
'20a':[*[fall_(i,seed=i) for i in(0,1,'t')],jp((.12,.36),'ヒュー',130)],
'20b':[jp((.90,.24),'シーン',150,jit=.02),b((.24,.15),'BETTER.','s',size=70,tail=.45)],
# ---- six shots
'21a':[cap((.05,.06),'SIX SHOTS.',size=62),cap((.60,.82),'THEN I RELOAD.',size=62)],
'21b':[cap((.07,.06),"THERE'S ALWAYS MORE\nIN THE POCKET.",size=52)],
'21c':[fx((.46,.84),'CLACK!',190,rot=-7)],
'22a':[cap((.06,.06),'BY MIDNIGHT, I WAS OUT OF COMPLAINTS.',size=60),jp((.92,.44),'カチ カチ',100,jit=.02)],
'22b':[],
'22c':[cap((.05,.76),'SO I WENT BY LOOKS.',size=66)],
# ---- going by looks
'23a':[b((.24,.24),'YOU LOOK LOUD.','s',size=60,tail=.45)],
'23b':[b((.23,.26),"I... I HAVEN'T\nSAID ANYTHING.",'u',size=58,tail=.4)],
'23c':[RUSH((.5,.44),560,2400,130,seed=6,wd=16),fx((.27,.84),'BANG!',300,rot=-7,fill=Wh,halo=K,edge=K),jp((.92,.30),'ドロッ',150),b((.205,.17),'YOU JUST DID.',(.0,.44),size=58,tail=1.)],      # from off panel, where Shrimp Detective stands
'24a':[b((.76,.13),'HI THERE!','h',size=64,tail=.28),shake((.60,.30),3,flip=1)],
'24b':[RUSH((.6,.44),620,2700,140,Wh,seed=6,wd=17),star(),fx((.30,.88),'BANG!',330,rot=-7),jp((.92,.24),'ドバァ',180),b((.40,.13),'LOUD SHIRT.','s',size=64,tail=.6)],
'25a':[b((.34,.86),"IT'S... IT'S\nJUST BREAD.",'p',size=54,tail=.45)],
'25b':[b((.52,.86),'SOUNDS CRUSTY.','s',size=54,tail=.4)],
'25c':[RUSH((.5,.44),620,2700,140,seed=6,wd=17),fx((.30,.88),'BANG!',330,rot=-7,fill=Wh,halo=K,edge=K),jp((.92,.24),'バラッ',180)],
'25d':[TICK((.5,.50),520,760,32),jp((.90,.40),'シーン',110,jit=.02),fx((.24,.80),'PLOP.',150,rot=-6)],
'26a':[cap((.06,.05),'HE HAD THE ELBOWS',size=54)],
'26b':[cap((.10,.82),'OF A DRUMMER.',size=54)],
'26c':[RUSH((.6,.44),620,2700,140,seed=6,wd=17),star(),fx((.30,.88),'BANG!',330,rot=-7),jp((.92,.24),'ドロッ',180)],
'27a':[RAIN(150,ln=(60,260)),cap((.09,.07),'DID THEY DO IT?',size=76),cap((.38,.88),'THEY LOOKED LIKE THEY COULD.',size=70)],
'28a':[cap((.44,.90),"THAT'S ENOUGH IN MY BOOK.",size=60)],
'28b':[RAIN(60,2),jp((.90,.42),'シーン',160,jit=.02)],
# ---- the cricket
'29a':[fx((.30,.88),'CHIRP.',80,rot=-4,fill=Wh)],
'29b':[fx((.72,.88),'CHIRP.',80,rot=4,fill=Wh)],
'29c':[fx((.26,.16),'CHIRP.',210,rot=-6),fx((.76,.84),'CHIRP.',210,rot=5)],
'30a':[jp((.90,.24),'ゴゴゴ',200,grow=.4)],
'30b':bangs(fx((.76,.60),'CHIRP?',85,rot=5,fill=Wh),jp((.90,.26),'バン',190),fx((.26,.82),'BANG!',330,rot=-7)),
'31a':[RUSH((.5,.5),420,2000,120,seed=6,wd=14),fx((.80,.84),'PLIP!',170,rot=-6,fill=Wh,halo=K,edge=K)],
'31b':[TICK((.5,.5),620,840,34),jp((.90,.24),'ちょこん',110,jit=.02)],
'32a':[b((.24,.20),'FINALLY.','s',size=74,tail=.45)],
'32b':[b((.25,.13),'QUIET.','s',size=92,tail=.45),jp((.91,.40),'シーン',150,jit=.02)],
'33a':[jp((.10,.40),'ガタガタガタ',170,grow=.3),shake((.30,.28),3,l=300,w=9,fill=Wh),shake((.80,.30),3,l=300,w=9,fill=Wh,flip=-1),fx((.66,.86),'RATTLE!',230,rot=-7)],
'33b':[RUSH((.5,.5),620,2300,110,Wh,seed=3,wd=12),jp((.92,.40),'！？',190,fill=R,jit=0)],
# ---- the noisy man
'34a':[b((.24,.13),'WOOOO!\nYEAH!','n',kind='shout',size=100,tail=.3),b((.74,.27),'LOUDER!','n',kind='shout',size=110,tail=.3),fx((.34,.76),'BOOM!',400,rot=-7),fx((.62,.92),'CRASH!',420,rot=4),jp((.10,.52),'ドンドン',230,grow=.3),jp((.91,.55),'ジャーン',220,grow=.3)],
'35a':[RUSH((.5,.5),560,2300,120,seed=6,wd=14),b((.42,.13),'OH MY GOD!','k',kind='shout',size=54,tail=.4),b((.46,.86),'THIS GUY NEEDS\nTO BE STOPPED!','k',kind='shout',size=48,tail=.35)],
'35b':[RUSH((.5,.5),560,2300,120,seed=6,wd=14),b((.46,.86),'WHAT?!','j',kind='shout',size=64,tail=.4)],
'35c':[RUSH((.5,.5),560,2300,120,seed=6,wd=14),b((.22,.20),"HE'S WAY\nTOO NOISY!",'k',kind='shout',size=60,tail=.4)],
'35d':[RUSH((.5,.5),560,2300,120,seed=6,wd=14),b((.22,.30),'WHAT?!','j',kind='shout',size=92,tail=.4)],
'36a':[b((.34,.13),'SHRIMP DETECTIVE!\nTHANK GOD!','k',kind='shout',size=60,tail=.4),jp((.92,.42),'ザッ',170)],
'36b':[b((.23,.17),'SIR!','s',kind='shout',size=96,tail=.4),b((.66,.86),"THERE'S BEEN A\nNOISE COMPLAINT!",'s',kind='shout',size=64,tail=.35)],
'37a':[jp((.09,.40),'ピタッ',170),fx((.82,.30),'ting...',90,rot=5,fill=Wh),b((.76,.86),'FROM WHO?','n',size=72,tail=.4)],
'37b':[b((.34,.14),'EVERYONE.','s',size=62,tail=.45)],
'37c':[jp((.88,.36),'コクッ',110)],
'38a':[b((.50,.12),'WAAAAAH!','n',kind='shout',size=190,tail=.3),fx((.32,.755),'BOOM!',400,rot=-7),fx((.60,.92),'BOOOM!',440,rot=4),jp((.09,.46),'ドドドド',240,grow=.3),jp((.92,.46),'ギャーン',230,grow=.3)],
# ---- no more bullets
'39a':[jp((.90,.36),'チャキッ',130)],
'39b':[fx((.36,.84),'CLICK.',170,rot=-6,fill=Wh)],
'39c':[jp((.88,.36),'……',100,jit=0)],
'39d':[fx((.15,.18),'CLICK.',130,rot=-8,fill=Wh),fx((.30,.88),'CLICK.',130,rot=5,fill=Wh),fx((.60,.90),'CLICK.',130,rot=-4,fill=Wh),fx((.86,.80),'CLICK.',130,rot=8,fill=Wh)],
'40a':[b((.24,.18),"THAT'S OKAY.\nI'LL RELOAD.",'s',size=60,tail=.45)],
'40b':[jp((.12,.34),'ゴソゴソ',120),b((.50,.88),'LIKE I ALWAYS DO.',(.55,.10),size=52,tail=.3)],
'40c':[jp((.86,.34),'！',190,fill=R,jit=0)],
'41a':[cap((.06,.06),"THERE'S ALWAYS MORE IN THE POCKET.",size=60),cap((.42,.86),'LINT. A BUTTON. ONE NOODLE.',size=54)],
'41b':[b((.26,.16),'NO MORE BULLETS.','s',size=70,tail=.45)],
'42a':[RUSH((.5,.5),560,2300,120,seed=6,wd=14),b((.24,.76),"HE'S OUT OF\nBULLETS!",'k',kind='shout',size=70,tail=.4)],
'42b':[fx((.24,.22),'DUN!',330,rot=-8)],
'42c':[RUSH((.5,.5),560,2300,120,seed=6,wd=14),fx((.52,.20),'DUN!',330,rot=5)],
'43a':[jp((.91,.52),'ドドーン',250,grow=.3)],
}
# places on whole pages are written for a 2000 x 2900 sheet; at() puts them on the print page
def title(C):
    C.sfx(at(1000,2560),'NOISE COMPLAINT',286,rot=-3,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2780),'A SHRIMP DETECTIVE MYSTERY','talk',64,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,320),'NOISE COMPLAINT',274,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,560),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 7',size=74,dark=True)
def end(C):
    C.sfx(at(1000,2230),'DUUUUN!',520,rot=-5,fill=R,edge=K,halo=Wh,seed=3); (x0,y0),(x1,y1)=at(210,2500),at(1790,2820); C.d.rectangle([v*C.k for v in(x0,y0,x1,y1)],fill=Wh,outline=K,width=6*C.k)
    C.text(at(1000,2565),'TO BE CONTINUED','talk',74,K); C.text(at(1000,2662),'From the mind of Ken Wheadon, The Wonderful Town of Cranberry Hills','talk',46,K); C.text(at(1000,2750),'Motion capture data from mocap.cs.cmu.edu,\ncreated with funding from NSF EIA-0196217.','talk',36,K,gap=1.2)
    C.bubble(at(470,330),'WHAT...',size=100,tip=at(900,900),tail=.35); C.bubble(at(1500,560),'NOW?',size=130,tip=at(1100,950),tail=.35)
FX={'02':[title],'00':[cover],'43':[end]}
