"""BENCH WARRANT, chapter 12: every word, sound and impact line, panel by panel. Places are shares of the panel, or the name of a point in the picture.
s Shrimp Detective, J Judge Berber, P the prosecutor, W Eye Witness, m Melikoi, k j the officers."""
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
def bang(*x,**k): return bangs(fx((.62,.86),'BANG!',330,rot=-7),*x,**k)
L={
'0a':[],
# ---- the office
'1a':[cap((.09,.08),'THEY SENT TWO OFFICERS.',size=62),cap((.09,.86),'IT HAD TO BE BIG.',size=62),jp((.92,.40),'ザッ',150)],
'1b':[b((.24,.17),'WE HAVE A\nBENCH WARRANT.','k',size=66,tail=.4)],
'2a':[jp((.92,.62),'バーン',170)],
'2b':[b((.24,.20),'WHAT DID\nIT DO?','s',size=78,tail=.4)],
'3a':[b((.50,.84),"...IT'S FOR YOU.",(.40,.52),size=58,tail=.35)],
'3b':[b((.24,.16),"I'LL TAKE\nTHE CASE.",'s',size=78,tail=.4)],
# ---- Pasta Court
'4a':[cap((.10,.07),'THE NEXT MORNING.',size=64),b((.62,.17),'ALL RISE! PASTA COURT\nIS NOW IN SESSION.','k',kind='shout',size=60,tail=.5)],
'5a':[b((.22,.20),'BE SEATED.','J',size=70,tail=.4)],
'5b':[cap((.06,.07),'BENCHES.',size=66),cap((.40,.07),'A WHOLE ROOM OF THEM.',size=66)],
'5c':[cap((.20,.80),"THE WARRANT DIDN'T SAY WHICH ONE.",size=60)],
'6a':[b((.75,.20),'YOU ARE ACCUSED OF\nTURNING HALF THIS TOWN\nINTO SPAGHETTI.','J',size=52,tail=.4),b((.78,.72),'IS THE DEFENSE\nREADY?','J',size=56,tail=.35)],
'6b':[b((.60,.17),'THE DEFENSE RESTS.','s',size=70,tail=.4),jp((.90,.52),'スー スー',105)],
'7a':[b((.70,.22),'EXHIBIT A.\nA MIME.','P',size=60,tail=.4)],
'7b':[b((.76,.20),'EXHIBIT B.\nA LIBRARIAN.',None,size=56)],
'7c':[b((.22,.20),'EXHIBIT C.\nA MAN WITH\nA BAGUETTE.',None,size=54)],
'8a':[b((.22,.20),"EXHIBIT D.\nWE DON'T KNOW\nWHO THIS IS.",None,size=54)],
'8b':[b((.50,.86),"THAT'S SPAGHETTI.",'s',size=48,tail=.4),jp((.12,.40),'……',90,jit=0)],
'8c':[b((.70,.17),'EXACTLY.','P',size=56,tail=.4)],
'8d':[cap((.06,.78),'THE JURY LOOKED FAMILIAR.',size=62),jp((.92,.34),'シーン',120,jit=.02)],
'9a':[b((.78,.72),'THE BENCH WILL NOW\nCHARGE THE\nDEFENDANT.',(.62,.40),size=56,tail=.35)],
'9b':[b((.22,.18),'CHARGE?','s',size=78,tail=.4)],
'9c':[jp((.92,.40),'シーン',140,jit=.02)],
# ---- the first bench
'10a':[RUSH((.5,.5),620,2300,110,seed=3,wd=11)],
'10b':[jp((.10,.42),'ゴゴゴゴ',190,grow=.4)],
'10c':[cap((.06,.82),'IT WAS GOING TO CHARGE.',size=66)],
'11a':bang(jp((.91,.26),'バン',200)),
'11b':[RUSH((.5,.5),640,2600,130,seed=6,wd=17),fx((.50,.88),'SHLORP!',330,rot=-5,fill=Wh,halo=K,edge=K),jp((.10,.26),'ドバァ',180)],
'12a':[jp((.92,.36),'グラッ',150),TICK((.5,.56),620,820,32)],
'12b':[fx((.30,.18),'FLUMP!',240,rot=-6,fill=Wh)],
'12c':[b((.74,.82),'SELF-DEFENSE.','s',size=66,tail=.35)],
# ---- the second bench
'13a':[b((.24,.20),"WASN'T THERE\nA BENCH THERE?",'J',size=56,tail=.4)],
'13b':[b((.76,.80),'THERE WAS,\nYOUR HONOR.','k',size=58,tail=.35)],
'13c':[b((.82,.70),'THEN USE\nTHE NEXT ONE.',(.50,.40),size=60,tail=.3)],
'14a':[b((.76,.76),'SHRIMP DETECTIVE.\nAPPROACH THE BENCH.',(.50,.32),size=56,tail=.35)],
'14b':[jp((.91,.26),'ズイッ',160)],
'15a':[b((.77,.20),'WHERE WERE YOU\nLAST NIGHT?','s',size=54,tail=.4)],
'15b':[jp((.92,.42),'シーン',150,jit=.02)],
'15c':[b((.50,.84),"THAT'S CONTEMPT OF COURT.",'s',size=60,tail=.1)],
'16a':bang(jp((.91,.26),'バン',200)),
'16b':[RUSH((.5,.5),640,2600,130,Wh,seed=6,wd=17),fx((.50,.88),'SPLURP!',330,rot=-5),jp((.10,.26),'ドロッ',180)],
# ---- the third, and the rest
'17a':[b((.80,.72),'THE BENCH WILL\nHEAR YOU NOW.',(.50,.40),size=58,tail=.35)],
'17b':[b((.50,.86),"IT'S BEEN LISTENING?",'s',size=44,tail=.3)],
'17c':[jp((.80,.30),'……',120,jit=0)],
'17d':[b((.74,.20),"THAT'S WIRETAPPING.",'s',size=62,tail=.4)],
'18a':bang(jp((.91,.26),'バン',200)),
'18b':[RUSH('gun',520,3000,130,K,seed=4,wd=17),star(),fx((.74,.80),'BANG!',250,rot=6),fx((.42,.88),'BANG!',250,rot=-8),cap((.06,.06),'THE REST WERE ACCOMPLICES.',size=60)],
'19a':[b((.32,.12),'WHERE ARE\nMY BENCHES?','J',kind='shout',size=84,tail=.5),jp((.91,.34),'シーン',190,jit=.02)],
'20a':[b((.76,.22),"YOUR HONOR, WE CAN'T\nCHARGE HIM WITHOUT\nA BENCH.",'P',size=50,tail=.4)],
'20b':[b((.76,.80),'THEN MY BENCH\nWILL CHARGE HIM.','J',size=58,tail=.35)],
'20c':[cap((.22,.80),"IT DIDN'T SAY WHICH ONE.",size=62)],
# ---- his bench
'21a':[jp((.92,.62),'ゴゴゴゴ',190,grow=.4)],
'21b':bang(jp((.92,.70),'バン',190)),
'22a':[RUSH((.5,.52),800,3200,150,seed=6,wd=22),fx((.50,.86),'SHLOOORP!',420,rot=-5,fill=Wh,halo=K,edge=K),jp((.12,.24),'ドバァァ',260,grow=.3)],
'23a':[jp((.91,.34),'シーン',170,jit=.02)],
'23b':[b((.80,.20),'ORDER!','J',kind='shout',size=78,tail=.35),fx((.79,.70),'SPLAT.',200,rot=-7,fill=Wh)],
# ---- clearly
'24a':[b((.78,.22),"CLEARLY,\nIT'S YOU.",'J',size=78,tail=.4)],
'24b':[b((.78,.80),'WHAT DO\nYOU MEAN?','s',size=70,tail=.4)],
'25a':[b((.50,.85),"ALL THE CRIMES\nYOU'RE ACCUSED OF...",'J',size=46,tail=.3)],
'25b':[b((.50,.85),'...HAVE YOU TURNING\nTHINGS INTO SPAGHETTI.','J',size=40,tail=.25)],
'25c':[b((.76,.17),"NO. THERE'S\nANOTHER GUY.",'s',size=70,tail=.4)],
'26a':[cap((.08,.07),'IT ALSO TURNS THINGS',size=70),cap((.38,.88),'INTO SPAGHETTI.',size=70),jp((.12,.30),'ビビビ',210,fill=(24,98,222),edge=K,halo=Wh)],
'27a':[b((.77,.20),'OH, YEAH?\nREALLY?','J',size=70,tail=.4)],
'27b':[b((.76,.80),'YEAH. I HAVE\nAN EYEWITNESS.','s',size=66,tail=.35)],
# ---- the eyewitness
'28a':[b((.24,.20),'THE DEFENSE CALLS\nEYE WITNESS.','k',kind='shout',size=52,tail=.4)],
'28b':[jp((.92,.40),'！？',170,fill=R,jit=0)],
'29a':[jp((.13,.34),'じーっ',260,grow=.3),cap((.24,.90),'IT HAD BEEN THERE THE WHOLE TIME.',size=58)],
'30a':[b((.72,.16),'WHAT DID YOU SEE?','J',size=60,tail=.4)],
'30b':[RUSH((.5,.5),860,2400,120,seed=6,wd=14),b((.50,.88),'EVERYTHING.','W',size=78,tail=.05)],
'31a':[b((.20,.24),'IT WAS\nA SHRIMP.','W',size=64,tail=.4)],
'31b':[jp((.90,.40),'シュリンプ',90)],
'31c':[b((.42,.86),'IN A TRENCH COAT.','W',size=48,tail=.2)],
'31d':[jp((.88,.30),'ギュッ',130)],
'32a':[b((.24,.20),'HE TURNS THINGS\nINTO SPAGHETTI.','W',size=56,tail=.4)],
'32b':[b((.24,.16),'SEE?','s',size=100,tail=.4)],
'33a':[b((.76,.84),'TELL THEM WHAT COLOR.','s',size=54,tail=.3)],
'33b':[],
'33c':[b((.80,.26),"I'M\nCOLORBLIND.",'W',size=60,tail=.35)],
# ---- so where is he?
'34a':[b((.80,.24),'SO...\nYOU?','J',size=78,tail=.4)],
'34b':[b((.80,.82),'NO.','s',size=100,tail=.35)],
'34c':[jp((.91,.66),'タラッ',130)],
'35a':[b((.50,.86),'OKAY. WELL, WHERE IS THIS GUY?','J',size=60,tail=.2)],
'35b':[jp((.10,.72),'……',150,jit=0)],
'35c':[b((.78,.80),"WHY CAN'T HE\nTAKE THE STAND?",'J',size=62,tail=.35)],
'36a':[b((.26,.12),'OH, WELL...','s',size=78,tail=.62),b((.68,.20),'I TURNED IT\nINTO SPAGHETTI.','s',size=84,tail=.45)],
}
# places on whole pages are written for a 2000 x 2900 sheet; at() puts them on the print page
def title(C):
    C.sfx(at(1000,2560),'BENCH WARRANT',294,rot=-3,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2780),'A SHRIMP DETECTIVE MYSTERY','talk',64,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,320),'BENCH WARRANT',300,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,560),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 12',size=74,dark=True)
FX={'03':[title],'00':[cover]}
