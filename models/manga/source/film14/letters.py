"""SHELL GAME, chapter 14: every word, sound and impact line, panel by panel. h Shrimp Detective, b the Boss, d Lime, g Rock Salt, k Dart, o whoever a frog dreams of shooting."""
import math,random
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k)
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07,vert=True),**k}; return('sfx',at,t,size,k)
RUSH=lambda at,r0=420,r1=2300,n=110,fill=K,**k:('focus',at,r0,r1,n,dict(fill=fill,**{'seed':5,'wd':12,**k}))
TICK=lambda at,r0,r1,n=24,**k:('ticks',at,r0,r1,n,dict(fill=K,**{'wd':9,**k}))
def flash(z=150,streak=1):
    """the shot: a line to where he aims, and the star at the muzzle"""
    def f(C,w,h,PT):
        if 'gun' not in PT: return
        (x,y),(X,Y)=PT['gun'][:2],PT['hit' if 'hit' in PT else 'aim'][:2]; D=math.hypot(X-x,Y-y) or 1; c,q=(X-x)/D,(Y-y)/D; L=D if 'hit' in PT else max(w,h)*1.6      # the line ends at whoever it hits
        if streak:
            for o,wd,col in((0,15,Wh),(0,8,R)): C.d.polygon([(v*C.k,u*C.k) for v,u in((x-q*wd,y+c*wd),(x+q*wd,y-c*wd),(x+c*L+q*wd*1.6,y+q*L-c*wd*1.6),(x+c*L-q*wd*1.6,y+q*L+c*wd*1.6))],fill=col)
        C.burst((x+c*z*.35,y+q*z*.35),z*.42,z*1.25,11,3,Wh,K,7,core=R)
        if streak and 'hit' in PT: C.burst((X,Y),z*.24,z*.66,9,5,Wh,K,6,core=R)
    return('fn',f)
SAY=lambda at,t,who,size=60,**k:b(at,t,who,**{'size':size,'tail':.4,**k})
YELL=lambda at,t,who,size=70,**k:SAY(at,t,who,size,kind='shout',**k)
def path(n=5):
    """the way a thing flew: from the gun to the thing"""
    def f(C,w,h,PT):
        if 'fly' not in PT or 'from' not in PT: return
        (x,y),(X,Y)=PT['from'][:2],PT['fly'][:2]; D=math.hypot(X-x,Y-y) or 1; c,q=(X-x)/D,(Y-y)/D; r=random.Random(4)
        for i in range(n): o=(i-(n-1)/2)*13; a=.10+.10*r.random(); C.line((x+c*D*a-q*o,y+q*D*a+c*o),(x+c*D*.86-q*o,y+q*D*.86+c*o),5,R if i%2 else Wh) if hasattr(C,'line') else C.d.line([(v*C.k,u*C.k) for v,u in((x+c*D*a-q*o,y+q*D*a+c*o),(x+c*D*.86-q*o,y+q*D*.86+c*o))],fill=R if i%2 else Wh,width=max(2,int(6*C.k)))
    return('fn',f)
def star(z=150,at_='gun'):
    """the star at the muzzle, or where something hit"""
    def f(C,w,h,PT):
        if at_ in PT: x,y=PT[at_][:2]; C.burst((x,y),z*.42,z*1.25,11,3,Wh,K,7,core=R)
    return('fn',f)
def sweat(*Q):
    def f(C,w,h,PT):
        for x,y,s in Q:
            X,Y=x*w,y*h; P=[(X+s*math.sin(a)*(1-math.cos(a))*.62,Y-s*1.15*math.cos(a)) for a in[2*math.pi*i/28 for i in range(28)]]; C.d.polygon([(p*C.k,q*C.k) for p,q in P],fill=Wh,outline=K,width=max(2,int(6*C.k)))
    return('fn',f)
def bead(*Q):
    """drops of sweat on somebody's face: (who, across, down, size), measured from the mouth as shares of the picture's width"""
    def f(C,w,h,PT): sweat(*[((PT[k][0]+x*w)/w,(PT[k][1]+y*w)/h,s) for k,x,y,s in Q if k in PT])[1](C,w,h,PT)
    return('fn',f)
def zzz(*Q):
    """giant Z's, or nobody sees that he is asleep: (x, y, size) each"""
    def f(C,w,h,PT):
        for i,(x,y,s) in enumerate(Q): C.sfx((x*w,y*h),'Z',s,rot=(-8,7,-5)[i%3],fill=Wh,edge=K,halo=None,w1=.09)
    return('fn',f)
L={
'1a':[SAY((.36,.20),'GENTLEMEN.','b',66)],
'1b':[SAY((.76,.80),'WE HAVE A\nSHRIMP PROBLEM.','b',62)],
'2a':[cap((.05,.05),'LITERALLY TWO VOLUMES AGO.',size=62),('fn',flash(130)[1]),fx((.40,.84),'BANG!',250,rot=-6)],
'2b':[SAY((.50,.135),'HE TURNED US INTO SPAGHETTI.',(1.02,.06),60,tail=.2)],
'3a':[SAY((.26,.22),'I WAS SPAGHETTI\nFOR A WEEK.','b',62,tail=.25)],
'3b':[SAY((.50,.135),'I SMELLED LIKE BASIL.','k',62),SAY((.19,.28),'YOU STILL DO.','d',58),SAY((.83,.30),'RIVET.','g',66)],
'4a':[SAY((.26,.16),'WE HAVE TO\nTAKE HIM OUT.','b',66)],
'4b':[SAY((.24,.27),'TO DINNER?','k',64)],
'4c':[SAY((.66,.22),"LET'S TAKE HIM\nOUT TO DINNER.",'k',58)],
'5a':[SAY((.71,.14),"WHAT IF HE COULDN'T\nTURN US INTO SPAGHETTI?",'d',52),SAY((.24,.80),"I'M LISTENING.",'b',56)],
'5b':[SAY((.17,.34),'HIS AMMO.','d',64),SAY((.84,.56),'WE TAKE IT.','d',64)],
'5c':[SAY((.68,.235),"THAT'S A GREAT IDEA, LIME.",'b',50),SAY((.34,.86),'THEN THE POWER OF SPAGHETTI\nIS IN OUR HANDS.','b',52)],
'6a':[cap((.10,.075),'WHOEVER HAS THE BULLETS...',size=70),cap((.45,.885),'...RULES THE WORLD.',size=70)],
'7a':[SAY((.50,.145),'OH MY GOSH.','d',120,tail=.62,also='g')],
'8a':[cap((.05,.045),'DART HAS A DREAM.',size=62),SAY((.62,.24),'ANYTHING TO DECLARE?','o',54),SAY((.55,.46),'YES.','k',70)],
'8b':[('fn',path()[1]),star(105),fx((.40,.17),'BANG!',200,rot=-6)],
'8c':[RUSH((.60,.52),560,1900,100,Wh,wd=12),fx((.45,.88),'SHLORP!',190,rot=-4)],
'8d':[YELL((.72,.24),'WE ALREADY HAVE THE\nBREAD FOR DIPPING!','k',54)],
'9a':[cap((.05,.05),'LIME HAS A DREAM.',size=62),SAY((.34,.27),'THIS IS A GUN.','d',58),SAY((.84,.15),'OKAY.','o',58)],
'9b':[RUSH((.60,.52),620,1900,100,Wh,wd=12),star(120),fx((.32,.16),'BANG!',230,rot=-6),fx((.64,.80),'SPLURP!',190,rot=5)],
'9c':[SAY((.27,.56),'THAT WAS THE GAME.','d',54),SAY((.75,.40),'WHAT A QUICK GAME.','d',54)],
'10a':[cap((.05,.05),'ROCK SALT HAS A DREAM.',size=60),('fn',path()[1]),star(110),fx((.52,.80),'BANG!',170,rot=-5)],
'10b':[],
'10c':[('fn',path()[1]),star(110),fx((.46,.18),'BANG! BANG!',140,rot=4)],
'10d':[('fn',path()[1]),star(110),fx((.40,.16),'BANG!',220,rot=-5)],
'11a':[SAY((.42,.17),'RIVET.','g',120,tail=.5)],
'12a':[SAY((.76,.13),"OH MY GOSH.\nTHAT'S MESSED UP.",'k',54),SAY((.27,.14),'THAT WAS THE WHOLE\nPOLICE DEPARTMENT.','d',54)],
'12b':[SAY((.80,.80),'RIVET...','g',70),('fn',bead(('g',.13,-.16,80),('g',-.15,-.10,66),('g',.19,-.04,56))[1])],
'12c':[cap((.05,.06),'THE BOSS HAS A DREAM, TOO.',size=62)],
'13a':[SAY((.70,.22),"WHAT'S IN THE BOX,\nYOUNG MAN?",'o',54)],
'13b':[SAY((.76,.24),'BREAD.','b',74)],
'13c':[SAY((.80,.17),'OH, THANKS.','o',64)],
'14a':[SAY((.50,.12),'BOSS?','d',80)],
'14b':[SAY((.70,.89),'I LOVE NAN.','b',66)],
'15a':[SAY((.26,.20),"BOSS, WON'T WE NEED\nA GUN FOR THIS?",'k',56)],
'15b':[SAY((.78,.80),'OH, WE\nGOT A GUN.','b',62)],
'15c':[SAY((.80,.20),'AWESOME, AND\nA PERMIT.','d',54)],
'16a':[cap((.05,.045),'THAT NIGHT.',size=66),jp((.92,.10),'グー',130,jit=.03),('fn',zzz((.34,.36,300),(.47,.24,400),(.66,.20,540))[1])],
'16b':[jp((.08,.34),'ソロソロ',110,jit=.03)],
'17a':[jp((.92,.62),'ニュル',120),fx((.50,.15),'SLURP!',210,rot=-4),('fn',zzz((.14,.22,110),(.20,.12,150))[1])],
'17b':[],
'17c':[('fn',zzz((.31,.34,140),(.38,.23,190))[1])],
'18a':[SAY((.36,.10),'OKAY. WE HAVE HIS\nSPAGHETTI BULLETS.','b',58)],
'18b':[SAY((.31,.17),'WHOSE DREAM ARE WE GOING\nTO DREAM FIRST, BOSS?','k',52)],
'19a':[SAY((.52,.12),'NOBODY MOVE.','h',120,tail=.45)],
'20a':[SAY((.77,.56),'ONE OF YOU STOLE\nMY BULLETS.','h',58)],
'20b':[SAY((.27,.25),"WELL, WE DEFINITELY\nDIDN'T STEAL THEM.",'b',52),SAY((.74,.83),'WE JUST TOOK THEM.','k',54)],
'20c':[SAY((.26,.17),'TAKING WITHOUT\nPERMISSION...','h',54),SAY((.77,.84),"...THAT'S A CRIME.",'h',64)],
'21a':[jp((.10,.40),'ゴゴゴ',130,grow=.1)],
'21b':[SAY((.44,.165),'CALLING YOUR BLUFF,\nSHRIMP.','k',52),SAY((.78,.84),"THAT GUN'S EMPTY.",'k',54)],
'21c':[SAY((.77,.72),"BUT OURS ISN'T.",'b',64)],
'22a':[RUSH((.5,.52),620,2300,110,Wh,wd=13),('fn',path(5)[1]),star(75),fx((.72,.86),'BANG!',270,rot=-5)],
'22b':[RUSH((.5,.52),520,2300,120,Wh,wd=14),star(115,'hit')],
'22c':[fx((.24,.80),'PLINK.',220,rot=-6,fill=Wh)],
'23a':[star(80),fx((.40,.13),'BANG! BANG! BANG! BANG!',140,rot=-3),fx((.27,.42),'PLINK.',110,rot=-8,fill=Wh),fx((.72,.36),'PLINK.',110,rot=6,fill=Wh),fx((.27,.76),'PLINK.',110,rot=5,fill=Wh),fx((.74,.72),'PLINK.',110,rot=-4,fill=Wh)],
'23b':[SAY((.50,.17),'YOU TRY,\nROCK SALT.','b',52)],
'23c':[RUSH((.55,.50),560,2300,120,Wh,wd=14),star(150),fx((.50,.87),'BANG! BANG!',200,rot=-5)],
'23d':[RUSH((.42,.45),560,2300,110,Wh,wd=13),star(66,'hit'),star(66,'hit2'),fx((.78,.24),'PLINK.',170,rot=-6,fill=Wh),fx((.80,.80),'PLINK.',170,rot=5,fill=Wh)],
'24a':[fx((.28,.20),'CLICK.',130,rot=-8,fill=Wh),fx((.14,.44),'CLICK.',130,rot=5,fill=Wh),fx((.13,.84),'CLICK.',130,rot=-5,fill=Wh)],
'24b':[SAY((.60,.11),"WHY ISN'T HE\nSPAGHETTI?",'b',46)],'24c':[],'24d':[],'24e':[],
'24f':[SAY((.74,.84),"I DON'T REALLY\nLIKE SPAGHETTI.",'h',62)],
'25a':[],
'25b':[],
'25c':[jp((.10,.70),'チャッ',110),fx((.82,.82),'CLACK!',180,rot=-5,fill=Wh)],
'25d':[YELL((.50,.13),"OH YEAH, HE'S LOADING BULLETS.",'d',50)],
'26a':[SAY((.25,.15),'YEAH.','h',60),SAY((.77,.53),'I JUST BOUGHT THEM\nON THE WAY HERE.','h',54)],
'26b':[SAY((.26,.18),"BUT THOSE\nAREN'T MAGIC.",'d',60)],
'26c':[SAY((.76,.20),'NOPE.','h',84)],
'27a':[('fn',path(7)[1]),star(140),fx((.72,.77),'BANG!',240,rot=-6)],
'27b':[RUSH((.52,.50),760,2600,120,Wh,wd=15),fx((.45,.87),'SHLORP!',330,rot=4)],
'28a':[YELL((.50,.13),"THEY'RE JUST STORE-BOUGHT.",'d',50)],
'28b':[SAY((.76,.24),'YEP.','h',84)],
'28c':[RUSH((.52,.55),620,2300,110,Wh,wd=13),fx((.19,.17),'BANG!',215,rot=-6),fx((.72,.865),'SPLURP!',220,rot=4)],
'29a':[SAY((.26,.18),"SO IT'S NEVER\nTHE BULLETS?",'b',60)],
'29b':[SAY((.76,.20),'NOPE.','h',84)],
'29c':[RUSH((.52,.55),620,2300,110,Wh,wd=13),fx((.26,.18),'BANG!',230,rot=-5),fx((.74,.88),'FLOP!',230,rot=-4)],
'30a':[SAY((.27,.16),'DOES THAT MEAN\nIT WAS THE GUN?','b',60)],
'30b':[SAY((.23,.18),'HEY.','h',66),SAY((.75,.72),'HALF OFF AT\nA YARD SALE.','h',60)],
'30c':[SAY((.36,.17),"CAN'T SAY NO TO THAT DEAL.",(.10,-.10),60,tail=.2)],
'31a':[RUSH((.50,.42),1150,2900,150,Wh,wd=18),fx((.50,.10),'BANG!',470,rot=-6),fx((.52,.90),'SHLORP!',400,rot=4)],
'32a':[SAY((.68,.13),'I GUESS THEY REALLY WERE\nJUST BORROWING THEM.','h',56)],
'32b':[],
'33a':[SAY((.32,.10),'HA. I KNEW\nTHEY WERE GUILTY.','h',86,tail=.4),SAY((.66,.90),'FROM THE MOMENT\nI SHOT THEM.','h',86,tail=.25)]}
def cover(C):
    C.sfx(at(1000,330),'SHELL GAME',400,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,600),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2620),'CHAPTER 14',size=74,dark=True)
FX={'00':[cover]}
