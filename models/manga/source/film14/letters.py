"""SHELL GAME, chapter 14: every word, sound and impact line, panel by panel. h Shrimp Detective, b the boss, d the dealer, g the big one, k the small one, o whoever a frog dreams of shooting."""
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
        (x,y),(X,Y)=PT['gun'][:2],PT['aim'][:2]; D=math.hypot(X-x,Y-y) or 1; c,q=(X-x)/D,(Y-y)/D; L=max(w,h)*1.6
        if streak:
            for o,wd,col in((0,15,Wh),(0,8,R)): C.d.polygon([(v*C.k,u*C.k) for v,u in((x-q*wd,y+c*wd),(x+q*wd,y-c*wd),(x+c*L+q*wd*1.6,y+q*L-c*wd*1.6),(x+c*L-q*wd*1.6,y+q*L+c*wd*1.6))],fill=col)
        C.burst((x+c*z*.35,y+q*z*.35),z*.42,z*1.25,11,3,Wh,K,7,core=R)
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
L={
'1a':[SAY((.34,.27),'GENTLEMEN.','b',66)],
'1b':[SAY((.76,.80),'WE HAVE A\nSHRIMP PROBLEM.','b',62)],
'2a':[cap((.05,.05),'LITERALLY TWO VOLUMES AGO.',size=62),('fn',flash(130)[1]),fx((.40,.84),'BANG!',250,rot=-6)],
'2b':[SAY((.50,.10),'HE TURNED US INTO SPAGHETTI.',(1.02,.06),60,tail=.2)],
'3a':[SAY((.25,.17),'I WAS SPAGHETTI\nFOR A WEEK.','k',56)],
'3b':[SAY((.24,.20),'I STILL SMELL\nLIKE BASIL.','d',58)],
'3c':[SAY((.24,.13),'WE ALL DO.','b',58),SAY((.80,.88),'RIBBIT.','g',58)],
'4a':[SAY((.26,.16),'WE HAVE TO\nTAKE HIM OUT.','b',66)],
'4b':[SAY((.24,.18),'TO DINNER?','k',64)],
'4c':[SAY((.78,.82),'NO.','b',90)],
'5a':[SAY((.73,.13),'OR WE COULD JUST\nSTEAL HIS AMMO.','d',58)],
'5b':[SAY((.50,.17),'HIS AMMO.','b',70)],
'5c':[SAY((.72,.13),"SO IT'S THE BULLETS\nTHAT DO IT?",'k',52),SAY((.28,.88),'WHAT ELSE WOULD IT BE?','d',52)],
'6a':[cap((.10,.075),'WHOEVER HAS THE BULLETS...',size=70),cap((.27,.885),'...CAN TURN PEOPLE INTO SPAGHETTI.',size=66)],
'7a':[SAY((.52,.125),'OH MY GOSH.',(.50,.40),110,tail=.3)],
'8a':[cap((.05,.045),'THE SMALL ONE HAS A DREAM.',size=62),SAY((.62,.20),'ANYTHING TO DECLARE?','o',56)],
'8b':[SAY((.25,.15),'YES.','k',84)],
'9a':[('fn',path()[1]),star(110),fx((.30,.22),'BANG!',220,rot=-6)],
'9b':[RUSH((.60,.52),620,2300,110,Wh,wd=13),fx((.30,.86),'SHLORP!',240,rot=-4)],
'10a':[YELL((.73,.24),'AND WE ALREADY\nHAVE THE BREAD!','k',56)],
'11a':[cap((.05,.05),'THE DEALER HAS A DREAM.',size=62),SAY((.62,.20),'THIS IS A DECK OF CARDS.','d',54)],
'11b':[SAY((.25,.20),'OKAY.','o',66)],
'11c':[SAY((.74,.16),'AND THIS\nIS A GUN.','d',64)],
'12a':[('fn',path()[1]),star(120),fx((.32,.17),'BANG!',250,rot=-6)],
'12b':[RUSH((.60,.52),620,2300,110,Wh,wd=13),fx((.40,.88),'SPLURP!',290,rot=5)],
'13a':[SAY((.36,.10),'THAT WAS THE GAME.','d',64)],
'13b':[SAY((.25,.18),'SO MUCH\nLESS TALKING.','d',62)],
'13c':[cap((.05,.05),'THE BIG ONE HAS A DREAM.',size=62),('fn',path()[1]),star(110),fx((.56,.80),'BANG!',200,rot=-5)],
'13d':[star(110),fx((.70,.40),'BANG! BANG!',150,rot=4)],
'13e':[star(110),fx((.60,.22),'BANG! BANG! BANG!',150,rot=-4)],
'14a':[SAY((.36,.885),'RIBBIT.','g',110)],
'15a':[SAY((.33,.12),'THAT WAS A WHOLE\nPOLICE DEPARTMENT.','d',58)],
'15b':[SAY((.23,.80),'RIBBIT.','g',74)],
'16a':[cap((.05,.045),'THE BOSS HAS A DREAM.',size=62),SAY((.70,.22),"WHAT'S IN THE BOX,\nYOUNG MAN?",'o',54)],
'16b':[SAY((.75,.20),"BULLETS, MA'AM.",'b',62)],
'17a':[('fn',path()[1]),star(120),fx((.30,.17),'BANG!',240,rot=-6)],
'17b':[fx((.22,.22),'PLIP.',150,rot=6,fill=Wh)],
'17c':[jp((.88,.42),'!?',220,vert=False)],
'18a':[SAY((.74,.17),'YOUNG MAN.','o',76)],
'18b':[SAY((.23,.80),"VERY SORRY,\nMA'AM.",'b',56),sweat((.40,.16,56),(.69,.26,48))],
'18c':[SAY((.27,.13),'NOBODY SHOOTS NANA.','b',54),SAY((.72,.88),'YES, BOSS.','d',56),sweat((.13,.36,46),(.36,.44,38))],
'19a':[cap((.10,.075),'AND THEN...',size=78),cap((.68,.885),'...HIM.',size=92)],
'20a':[SAY((.26,.18),"BOSS? DON'T WE\nNEED A GUN?",'k',58)],
'20b':[SAY((.80,.80),'WE HAVE\nA GUN.','b',66)],
'20c':[SAY((.27,.09),'WE HAVE A PERMIT.',(-.01,.03),58,tail=.1),SAY((.72,.92),'WE ARE NOT ANIMALS.',(1.01,.97),58,tail=.1)],
'21a':[cap((.05,.045),'THAT NIGHT.',size=66)],
'21b':[jp((.90,.36),'グー',150,jit=.03)],
'22a':[jp((.10,.36),'キラッ',130)],
'22b':[jp((.10,.42),'ニュル',130),fx((.54,.14),'SHLIP.',130,rot=-4,fill=Wh)],
'22c':[fx((.24,.82),'POP.',150,rot=-6,fill=Wh)],
'23a':[SAY((.25,.17),'LOITERING...','h',60)],
'23b':[jp((.91,.36),'ギクッ',140)],
'23c':[jp((.91,.40),'ソロソロ',100,jit=.03),SAY((.55,.12),'ALL OF YOU...','h',50,tail=.85)],
'24a':[SAY((.33,.10),'WE HAVE HIS MAGIC BULLETS.','b',56)],
'24b':[SAY((.26,.18),'SHOULD WE\nTEST ONE?','k',62)],
'24c':[SAY((.77,.22),'AND WASTE\nONE?','b',62)],
'25a':[SAY((.52,.12),'NOBODY MOVE.','h',120,tail=.45)],
'26a':[SAY((.76,.80),'SOMEBODY STOLE\nMY BULLETS.','h',58)],
'26b':[SAY((.28,.12),'MAYBE THEY GOT LOST.','b',56)],
'26c':[SAY((.76,.82),"THAT'S A CRIME.",'h',66)],
'27a':[jp((.50,.17),'ゴゴゴ',150,vert=False,grow=.1)],
'27b':[],'27c':[],
'27d':[SAY((.68,.13),'YOUR GUN IS EMPTY, DETECTIVE.','b',50),SAY((.79,.86),"OURS ISN'T.",'b',60)],
'28a':[RUSH((.5,.52),620,2300,110,Wh,wd=13),star(120),fx((.70,.86),'BANG!',300,rot=-5)],
'28b':[star(120,'hit'),fx((.26,.80),'PLINK.',220,rot=-6,fill=Wh)],
'29a':[SAY((.82,.80),'THAT WAS\nMY BUTTON.','h',62)],
'29b':[fx((.24,.24),'TINK.',150,rot=-6,fill=Wh)],
'29c':[star(90),fx((.50,.13),'BANG! BANG! BANG!',150,rot=-3),fx((.50,.89),'PLINK. PLINK. PLINK.',120,rot=3,fill=Wh)],
'30a':[fx((.25,.30),'CLICK.',140,rot=-8,fill=Wh),fx((.74,.82),'CLICK.',140,rot=6,fill=Wh)],
'30b':[SAY((.33,.11),"WHY ISN'T HE SPAGHETTI?",'b',58)],
'30c':[SAY((.76,.80),'SIX SHOTS.\nI COUNTED.','h',62)],
'31a':[jp((.90,.36),'スッ',140)],
'31b':[],
'31c':[fx((.76,.80),'TINK.',150,rot=-6,fill=Wh)],
'32a':[SAY((.36,.11),"HE'S LOADING A BUTTON.",'d',58),fx((.80,.86),'HA! HA! HA!',150,rot=-5,fill=Wh),fx((.17,.86),'RIBBIT!',120,rot=6,fill=Wh)],
'32b':[fx((.76,.80),'CLACK!',200,rot=-5)],
'33a':[('fn',path(7)[1]),star(140),fx((.40,.16),'BANG!',290,rot=-6)],
'33b':[RUSH((.52,.50),760,2600,120,Wh,wd=15),fx((.45,.89),'SHLORP!',340,rot=4)],
'34a':[SAY((.40,.12),'THAT WAS A BUTTON.','d',62)],
'34b':[SAY((.26,.18),"IT WASN'T\nTHE BULLETS.",'d',60)],
'34c':[SAY((.27,.11),"IT'S THE GUN.",(-.01,.03),84,tail=.1)],
'35a':[jp((.89,.36),'チャッ',140)],
'35b':[SAY((.25,.18),'OH,\nCOME ON.','d',66)],
'35c':[RUSH((.52,.55),620,2300,110,Wh,wd=13),fx((.24,.17),'BANG!',250,rot=-6),fx((.72,.88),'SPLURP!',230,rot=4)],
'36a':[fx((.80,.80),'SHFF.',150,rot=-5,fill=Wh)],
'36b':[SAY((.25,.20),'RIBBIT?','g',74)],
'36c':[RUSH((.52,.55),620,2300,110,Wh,wd=13),star(130),fx((.72,.14),'BANG!',240,rot=5),fx((.74,.88),'FLOP!',230,rot=-4)],
'37a':[YELL((.35,.13),'WAIT! WE HAVE A PERMIT!','b',62)],
'37b':[SAY((.76,.20),'THIS SAYS\nTUESDAY.','h',62)],
'37c':[SAY((.27,.80),'...WHAT DAY IS IT?','b',58)],
'38a':[SAY((.26,.17),'WHERE DID YOU\nGET THAT GUN?','b',60)],
'38b':[jp((.90,.36),'シーン',130,jit=.02)],
'38c':[SAY((.23,.20),'NOBODY EVER\nASKED ME THAT.','h',62)],
'39a':[fx((.76,.80),'SHFF.',150,rot=-5,fill=Wh)],
'39b':[SAY((.72,.14),'IS THAT OUR PERMIT?','b',60)],
'39c':[SAY((.75,.17),'NOT ANYMORE.','h',62)],
'40a':[RUSH((.52,.50),1000,2700,130,Wh,wd=16),fx((.50,.14),'BANG!',560,rot=-6),fx((.52,.80),'SHLORP!',400,rot=4)],
'41a':[SAY((.55,.105),"IT'S WEDNESDAY.",'h',112,tail=.4)]}
def cover(C):
    C.sfx(at(1000,330),'SHELL GAME',440,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,600),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2620),'CHAPTER 14',size=74,dark=True)
FX={'00':[cover]}
