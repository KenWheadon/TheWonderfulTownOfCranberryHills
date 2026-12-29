"""CRIME OF FASHION, chapter 10: every word, sound and impact line, panel by panel. Places are shares of the panel, or the name of a point in the picture.
s Shrimp Detective, a socks and sandals, t the woman in tape, o the man in the barrel, w the worst dressed man, k Captain Couture, j Officer Cuff."""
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
def glints(*Q,seed=1):      # sequins catch the light: four pointed stars. Q: (x, y, size)
    def go(C,W_,H_,PT):
        for x,y,z in Q:
            x,y=x*W_,y*H_; q=[]
            for i in range(8): a=i*math.pi/4; r=z if i%2==0 else z*.16; q.append(((x+r*math.cos(a))*C.k,(y+r*math.sin(a))*C.k))
            C.d.line(q+q[:2],fill=K,width=int(12*C.k),joint='curve'); C.d.polygon(q,fill=Wh)
    return('fn',go)
def tag(at,year,to,w=300,h=178):      # the label out of a coat's collar, big enough to read
    def go(C,W_,H_,PT):
        k=C.k; x,y=at[0]*W_,at[1]*H_; C.d.line([(x*k,y*k),(to[0]*W_*k,to[1]*H_*k)],fill=Wh,width=int(17*k)); C.d.line([(x*k,y*k),(to[0]*W_*k,to[1]*H_*k)],fill=K,width=int(6*k)); r=lambda m:[(x-w/2+m)*k,(y-h/2+m)*k,(x+w/2-m)*k,(y+h/2-m)*k]
        C.d.rectangle(r(-7),fill=Wh); C.d.rectangle(r(0),fill=Wh,outline=K,width=int(7*k)); C.text((x,y-h*.27),'BEST BEFORE','ital',38,K); C.text((x,y+h*.14),str(year),'sfx',112,R)
    return('fn',go)
def shout(*a,**k): return b(*a,kind='shout',**k)
def radio(at,t,**k): return b(at,t,None,kind='phone',**k)
L={
'0a':[],
# ---- 1. somebody is hurting people
'1a':[RAIN(150,ln=(60,260)),cap((.09,.10),'SOMEBODY IN THIS CITY',size=62),cap((.16,.17),'WAS HURTING PEOPLE.',size=62)],
'1b':[RAIN(60,2),jp((.90,.40),'コツ コツ',100),cap((.06,.10),'NOT THEIR BODIES.',size=62)],
'2a':[RAIN(110,3),cap((.12,.08),'THEIR FEELINGS.',size=96)],
'3a':[b((.60,.12),'HE SHINED A LIGHT\nON MY FEET. AND HE\nLOOKED AT ME.','a',size=62,tail=.4)],
'4a':[b((.28,.13),'AND HE SAID...',(.62,-.1),size=66,tail=.5)],
'4b':[b((.24,.24),'"...NO."','a',size=92,tail=.4)],
'5a':[b((.76,.16),"JUST 'NO'?",'s',size=66,tail=.4)],
'5b':[b((.24,.16),'HE SAID IT...','a',size=62,tail=.4),jp((.91,.40),'じわっ',110)],
'6a':[RUSH((.5,.42),900,3000,130,seed=6,wd=16),shout((.50,.12),'TWICE!','a',size=150,tail=.2),jp((.89,.56),'ぶわぁっ',210,grow=.3)],
'7a':[b((.70,.17),"IT'S THE MOST\nTRAUMATIC THING",'a',size=58,tail=.4),b((.72,.86),'THAT HAS EVER\nHAPPENED TO ME!','a',size=58,tail=.35)],
'7b':[jp((.91,.40),'シーン',110,jit=.02),cap((.05,.09),'I LOOKED AT THE SANDALS AGAIN.',size=52),cap((.05,.80),'TWICE SEEMED FAIR.',size=56)],
'8a':[b((.33,.13),'THEY TAPED OFF\nMY SWEATER.','t',size=72,tail=.45),jp((.90,.45),'ぐるぐる',190)],
'9a':[b((.27,.14),'I WAS STILL','t',size=64,tail=.4),b((.74,.86),'IN IT.','t',size=96,tail=.35)],
'9b':[fx((.70,.20),'SKRRRK.',150,rot=-6,fill=Wh)],
'10a':[b((.34,.10),'THEY TOOK\nEVERYTHING.','o',size=78,tail=.45),jp((.10,.55),'ぷるん',200),shake((.90,.42),3,l=240,flip=1)],
'11a':[fx((.24,.86),'CREEEAK!',170,rot=-6),jp((.91,.26),'ミシミシ',130),b((.66,.10),'I FOUND THIS\nON THE CURB.',(.55,-.1),size=56,tail=.35)],
'11b':[b((.25,.17),'THEY SAID IT WAS','o',size=56,tail=.4),b((.74,.86),'AN IMPROVEMENT.','o',size=60,tail=.35)],
'12a':[b((.76,.20),'DID YOU SEE\nWHO DID IT?','s',size=60,tail=.4)],
'12b':[b((.50,.12),'NO.','a',size=72,tail=.4)],
'12c':[b((.50,.10),'NO.','t',size=72,tail=.4)],
'12d':[b((.50,.12),'NO.','o',size=72,tail=.4)],
'13a':[b((.25,.25),'BUT THEIR SHOES','a',size=62,tail=.4),b((.55,.86),'WERE INCREDIBLE!','t',kind='shout',size=88,tail=.3)],
'14a':[cap((.05,.05),'THEY LEFT A TICKET.',size=62)],
'14b':[cap((.05,.09),'IT WAS HURTFUL.',size=62),jp((.91,.40),'グサッ',130,fill=R,halo=Wh)],
'15a':[cap((.05,.05),'ELEVEN ATTACKS.',size=62),cap((.05,.87),'EVERY ONE OF THEM RIGHT NEXT TO ME.',size=58)],
'15b':[cap((.05,.80),"I COULDN'T FIND THE CONNECTION.",size=60),jp((.92,.34),'うーん',120)],
# ---- 2. the trap
'16a':[cap((.05,.12),'SO I SET A TRAP.',size=66)],
'16b':[],
'16c':[b((.82,.22),'HI!','w',size=84,tail=.4),jp((.10,.40),'くるくる',100)],
'17a':[b((.60,.12),'WHEN DO I PUT ON\nTHE COSTUME?','w',size=62,tail=.4)],
'17b':[jp((.88,.32),'ジロジロ',100)],
'17c':[b((.70,.15),"YOU'RE FINE.",'s',size=58,tail=.4)],
'18a':[cap((.09,.08),'I BLENDED IN.',size=96),cap((.09,.90),'AND WAITED.',size=96),jp((.90,.62),'シーン',180,jit=.02)],
# ---- 3. the Fashion Police
'19a':[fx((.72,.22),'WEE-OOO',170,rot=6,fill=Wh),jp((.92,.66),'！',150,fill=R,jit=0)],
'19b':[cap((.05,.90),"AND IT DIDN'T TAKE LONG.",size=62),fx((.34,.12),'WEE-OOO! WEE-OOO!',160,rot=-5),fx((.70,.80),'UNTZ UNTZ UNTZ',150,rot=4,fill=Wh),glints((.62,.24,110),(.80,.30,80),(.44,.32,60))],
'20a':[fx((.22,.16),'CLACK!',230,rot=-7),jp((.92,.34),'カツーン',150),glints((.36,.34,110),(.70,.60,90),(.55,.20,60),(.30,.72,60))],
'20b':[cap((.05,.09),'THE SHOES WERE INCREDIBLE.',size=60),jp((.91,.44),'キラッ',140,fill=R,halo=Wh)],
'21a':[glints((.20,.34,120),(.82,.28,150),(.42,.66,90),(.70,.78,110),(.16,.70,70)),jp((.10,.52),'ドドーン',240,grow=.3),fx((.68,.90),'CLACK. CLACK. CLACK.',150,rot=-3,fill=Wh)],
'22a':[b((.22,.24),'I KNOW.','w',size=62,tail=.4),b((.80,.24),'I KNOW.','w',size=62,tail=.4)],
'22b':[b((.20,.14),'EVENING, SIR.','k',size=62,tail=.45)],
'22c':[b((.79,.22),'LOVE THE TIE.',(1.05,.45),size=62,tail=.7),jp((.10,.40),'？',150,jit=0)],
'23a':[shout((.50,.12),'FREEZE!\nFASHION POLICE!',(1.0,.30),size=110,tail=.35),jp((.10,.50),'カッ',260,fill=R,halo=Wh)],
'24a':[b((.76,.18),"I'VE BEEN\nLOOKING FOR YOU.",'s',size=60,tail=.4)],
'24b':[b((.24,.13),'NO, DETECTIVE.','k',size=60,tail=.4),b((.74,.88),"WE'VE BEEN LOOKING FOR YOU.",'k',size=58,tail=.3),glints((.18,.55,80),(.84,.52,100))],
'25a':[b((.24,.09),'MONDAY. TUESDAY.','j',size=58,tail=.4),b((.74,.92),'WEDNESDAY. THURSDAY...',(.52,.25),size=58,tail=.10)],
'25b':[b((.78,.18),"OH, FRIDAY TOO.",'s',size=60,tail=.4)],
'26a':[b((.74,.13),'THAT TRENCH COAT...','k',size=60,tail=.4),fx((.24,.80),'SNIP!',200,rot=-7),glints((.40,.42,90))],
'26b':[b((.70,.13),'IS TWO DECADES OLD.','k',size=66,tail=.4),jp((.08,.60),'ガーン',150)],
'27a':[b((.24,.18),'CAPTAIN...','j',size=60,tail=.4),b((.78,.84),'I CAN SEE\nTHE BELT.','j',size=60,tail=.3)],
'27b':[RUSH((.5,.52),620,2400,120,seed=6,wd=14),jp((.90,.46),'ドーン',150,fill=R,halo=Wh)],
'27c':[b((.78,.20),"IT'S A CLASSIC.",'s',size=62,tail=.4)],
'28a':[jp((.92,.42),'バァーン',150)],
'28b':[RUSH((.5,.5),620,2300,120,seed=6,wd=14),shout((.26,.18),'IT EXPIRED!','k',size=80,tail=.35)],
'29a':[b((.76,.20),'TAKE IT OFF.','k',size=66,tail=.4)],
'29b':[jp((.91,.30),'バサッ',170),b((.76,.80),'OKAY.',(.46,.30),size=66,tail=.3)],
'30a':[b((.76,.22),'AND THAT ONE, TOO.','k',size=64,tail=.4)],
'30b':[tag((.22,.16),2005,(.40,.44)),jp((.90,.62),'バサッ',110)],
'30c':[tag((.21,.13),2004,(.34,.27)),fx((.72,.88),'FWUMP!',130,rot=-6)],
'30d':[tag((.21,.22),2003,(.53,.18)),fx((.80,.88),'FWUMP!',120,rot=4)],
'30e':[tag((.21,.17),1983,(.33,.40)),tag((.79,.17),1982,(.74,.40))],
'31a':[shout((.76,.13),'HOW MANY?!','j',size=76,tail=.35)],
'31b':[b((.75,.12),'IT GETS COLD.','s',size=74,tail=.4),jp((.08,.32),'どっさり',170)],
'32a':[b((.25,.80),"IF YOU WON'T\nTAKE IT OFF, WE'LL\nCUT IT OFF.",'k',size=56,tail=.4),fx((.22,.13),'SHNNNK!',190,rot=-6)],
'32b':[b((.76,.17),'THE COAT STAYS.','s',size=66,tail=.4),jp((.09,.60),'チャキッ',140)],
'33a':[jp((.40,.22),'ゴゴゴ',170,grow=.3)],
'33b':[fx((.30,.84),'KRRSSHHT!',190,rot=-6),jp((.91,.36),'！？',150,fill=R,jit=0)],
# ---- 4. the fashion update
'34a':[radio((.27,.17),'ALL UNITS.\nNEW FASHION UPDATE.',size=54),radio((.74,.86),'TRENCH COATS\nARE BACK IN.',size=66)],
'34b':[radio((.24,.80),'ALL EXPIRY TAGS\nARE NULL AND VOID.',size=54),jp((.90,.36),'！',170,fill=R,jit=0)],
'34c':[b((.24,.20),'...BACK?','k',size=76,tail=.4)],
'35a':[radio((.26,.13),'AND SEQUINS\nARE OUT.',size=66),glints((.55,.56,60))],
'35b':[jp((.86,.30),'ハッ',120)],
'35c':[b((.36,.13),'OH NO.','j',size=78,tail=.35),jp((.88,.52),'ガーン',130)],
'36a':[b((.75,.18),'THAT...\nIS A FASHION CRIME.','s',size=60,tail=.4)],
'36b':[b((.24,.18),'DO IT!','k',size=78,tail=.4)],
'36c':[b((.74,.86),'JUST NOT\nTHE SHOES.','k',size=72,tail=.3)],
'37a':bangs(jp((.88,.22),'バン',200),fx((.25,.84),'BANG!',330,rot=-7)),
'37b':[RUSH((.5,.44),620,2600,140,seed=6,wd=17),fx((.80,.80),'SHLORP!',230,rot=-5,fill=Wh,halo=K,edge=K),jp((.10,.26),'ドバァ',200)],
'38a':[RUSH((.5,.44),620,2600,140,seed=6,wd=17),fx((.24,.13),'BANG!',290,rot=-7),fx((.80,.78),'SPLURP!',230,rot=4,fill=Wh,halo=K,edge=K),jp((.92,.30),'ドロッ',190)],
'38b':[*[fall_(i,fill=Wh,seed=i) for i in(0,1)],jp((.12,.40),'ヒュー',130)],
'39a':[jp((.88,.30),'シーン',210,jit=.02),glints((.30,.60,110),(.66,.70,130),(.50,.52,70))],
'40a':[RAIN(110),fx((.76,.70),'CLACK. CLACK.',130,rot=-4),glints((.40,.66,100),(.62,.58,70))],
}
# places on whole pages are written for a 2000 x 2900 sheet; at() puts them on the print page
def title(C):
    C.sfx(at(1000,2520),'CRIME OF FASHION',290,rot=-3,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2760),'A SHRIMP DETECTIVE MYSTERY','talk',64,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,330),'CRIME OF FASHION',282,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,570),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 10',size=74,dark=True)
def end(C):
    C.caption(at(110,110),'THE COAT STAYS.',size=92); C.caption(at(900,2330),'THE SHOES WERE EVIDENCE.',size=80)
    (x0,y0),(x1,y1)=at(210,2560),at(1790,2820); C.d.rectangle([v*C.k for v in(x0,y0,x1,y1)],fill=Wh,outline=K,width=6*C.k); C.text(at(1000,2630),'From the mind of Ken Wheadon, The Wonderful Town of Cranberry Hills','talk',46,K); C.text(at(1000,2740),'Motion capture data from mocap.cs.cmu.edu,\ncreated with funding from NSF EIA-0196217.','talk',36,K,gap=1.2)
FX={'02':[title],'00':[cover],'40':[end]}
