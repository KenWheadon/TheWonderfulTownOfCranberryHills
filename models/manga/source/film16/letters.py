"""CLEANING HOUSE, chapter 16: every word, sound and impact line, panel by panel. h Shrimp Detective, w Salandra, c Chief Eel, k Mr. Finley's son."""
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
        if 'fly' not in PT or 'gun' not in PT: return
        (x,y),(X,Y)=PT['gun'][:2],PT['fly'][:2]; D=math.hypot(X-x,Y-y) or 1; c,q=(X-x)/D,(Y-y)/D; r=random.Random(4)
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
def sweaton(who,*Q):
    """drops on somebody's face: right, down from the mouth, and size"""
    def f(C,w,h,PT):
        if who in PT: x,y=PT[who][:2]; sweat(*[((x+a)/w,(y+b)/h,s) for a,b,s in Q])[1](C,w,h,PT)
    return('fn',f)
def steam(*Q):
    """curls of steam: x, y, height, all as parts of the panel"""
    def f(C,w,h,PT):
        for n,(x,y,s) in enumerate(Q):
            X,Y,S=x*w,y*h,s*h; P=[(X+math.sin(t/30*math.pi*2.4+n*2)*S*.09*(.4+t/30),Y-S*t/30) for t in range(31)]
            for wd,col in((26,K),(14,Wh)): 
                for i in range(30): u=math.sin(math.pi*(i+.5)/30); C.d.line([(v*C.k,q*C.k) for v,q in P[i:i+2]],fill=col,width=max(1,int((wd-12*(col==K)*(1-u)-0)*C.k*(.25+.75*u))))
    return('fn',f)
def smoke(x,y,r=60,n=7):
    def f(C,w,h,PT):
        q=random.Random(5); P=[(x*w+(q.random()-.5)*r*(1+i*.5),y*h-i*r*.95,r*(.7+.16*i)) for i in range(n)]
        for o,col in((9,Wh),(0,K)):
            for X,Y,S in P: C.d.ellipse([(X-S-o)*C.k,(Y-S-o)*C.k,(X+S+o)*C.k,(Y+S+o)*C.k],fill=col)
    return('fn',f)
def trail(C,w,h,PT):
    if 'b0' in PT and 'b1' in PT:
        (x,y),(X,Y)=PT['b0'][:2],PT['b1'][:2]; D=math.hypot(X-x,Y-y) or 1; c,q=(X-x)/D,(Y-y)/D
        for o,a,b_ in((-26,.10,.75),(-9,.12,1.),(9,.12,.9),(26,.10,.6)): C.d.line([(v*C.k,u*C.k) for v,u in((x+c*D*a-q*o,y+q*D*a+c*o),(x+c*D*b_-q*o,y+q*D*b_+c*o))],fill=K,width=max(2,int(7*C.k)))
SHLORP=lambda at,t='SHLORP!',size=290,rot=-4:fx(at,t,size,rot=rot)
L={
'1a':[SAY((.66,.12),"WHY? YOU'RE A\nGREAT DETECTIVE.",'w',80)],
'2a':[SAY((.70,.24),"I MIGHT BE A GREAT\nDETECTIVE, BUT I'M\nA LOUSY SHOT.",'h',56)],
'2b':[SAY((.26,.20),'YOU SHOOT\nEVERYONE.','w',62)],
'2c':[SAY((.75,.20),"AND THAT'S\nTHE PROBLEM.",'h',62)],
'3a':[SAY((.24,.16),"I'VE BEEN\nREFLECTING,",'h',62)],
'3b':[cap((.16,.12),'AND MAYBE A SMALL PERCENTAGE OF THOSE I SHOOT',size=46,dark=True)],
'3c':[SAY((.42,.14),"AREN'T GUILTY.",'h',56)],
'3d':[SAY((.50,.16),"BUT EVERYONE'S GUILTY\nOF SOMETHING.",'w',50)],
'4a':[SAY((.24,.22),"I KNOW, BUT STILL.\nI HAVE TO HANG\nUP MY HAT.",'h',56)],
'4b':[SAY((.27,.20),'OH, DID THE BOSS\nPUT YOU ON LEAVE?','w',56)],
'4c':[SAY((.27,.17),'OH, HE PUT ME\nON LEAVE.','h',66)],
'5a':[cap((.05,.05),'SO I HUNG UP MY HAT.',size=66)],
'5b':[cap((.04,.70),'AT LEAST\nFOR A WEEK.',size=62)],
'5c':[cap((.05,.05),'I KEPT MY GUN.',size=66),cap((.30,.85),'YOU JUST NEVER KNOW WITH A HOUSE.',size=58)],
'6a':[('fn',lambda C,w,h,PT:(C.sfx((1069,330),'SHRIMP DETECTIVE',230,rot=-3,seed=4,jit=.06),C.sfx((1069,600),'CLEANS HOUSE.',300,rot=-3,seed=5,jit=.06)))],
'7a':[SAY((.27,.19),"I HAVE TO GO TO WORK.\nI'LL BE BACK AT FIVE.",'w',56)],
'7b':[SAY((.71,.24),"HAVE A GREAT DAY, SALANDRA.\nI'LL MAKE SURE TO KEEP THE\nHOUSE CLEAN WHILE YOU'RE GONE.",'h',50)],
'7c':[SAY((.50,.13),"JUST DON'T\nSHOOT ANYTHING.",'w',48)],
'7d':[SAY((.70,.13),"I'M A SHRIMP\nHUSBAND NOW.",(1.05,.60),46,tail=.35)],
'8a':[cap((.05,.05),'IT WAS QUIET.',size=62),jp((.90,.42),'パタパタ',110,jit=.03)],
'8b':[fx((.24,.20),'BUMP.',170,rot=-6,fill=Wh)],
'8c':[SAY((.72,.18),'TOO QUIET.','h',66)],
'9a':[TICK((.50,.62),560,860,26),fx((.50,.20),'CRASH!',250,rot=-5)],
'9b':[jp((.90,.46),'!?',170,vert=False)],
'9c':[('fn',path(7)[1]),star(130),fx((.70,.15),'BANG!',330,rot=-6)],
'10a':[RUSH((.50,.58),640,2300,110,Wh,wd=13),SHLORP((.50,.16),size=240)],
'10b':[SAY((.70,.15),"OH NO. THAT WAS\nHER MOTHER'S.",'h',66)],
'11a':[jp((.10,.36),'チラッ',130)],
'11b':[fx((.76,.17),'SHFF. SHFF.',130,rot=-5,fill=Wh)],
'11c':[SAY((.78,.24),'COULD BE\nCLEANER.','h',68)],
'12a':[cap((.05,.05),"IT WASN'T LONG BEFORE I NOTICED\nSOMEBODY FOLLOWING ME.",size=50),fx((.80,.80),'VRRR.',120,rot=-4,fill=Wh)],
'12b':[cap((.04,.05),'WHO WAS HE?',size=58),cap((.52,.84),'WHAT DID HE WANT?',size=58),jp((.90,.36),'ジーッ',130,jit=.02)],
'12c':[SAY((.26,.18),'BACK OFF.','h',72)],
'13a':[RUSH((.50,.52),760,2300,120,K,wd=12),fx((.20,.20),'VRRRR!',190,rot=-7,fill=Wh)],
'13b':[YELL((.78,.62),'BANG!','h',96),sweaton('h',(20,-430,54),(150,-410,46),(100,-100,44))],
'13c':[SAY((.68,.15),'TIME TO GET\nTHE BROOM.','h',64)],
'14a':[cap((.05,.05),'AND THEN I SAW HIM.',size=64)],
'14b':[SAY((.76,.20),'NOBODY MOVE.','h',66)],
'14c':[jp((.90,.40),'プーン',130,jit=.02),TICK((.44,.52),250,380,14)],
'15a':[('fn',path(7)[1]),star(170),fx((.50,.13),'BANG!',520,rot=-6)],
'16a':[RUSH((.52,.52),620,2300,110,Wh,wd=13),SHLORP((.24,.70),'SPLORP!',165)],
'16b':[jp((.09,.36),'ホカホカ',120,jit=.02)],
'16c':[SAY((.23,.20),'JUST WHEN\nYOU THINK YOU\nKNOW A GUY.','h',56)],
'17a':[fx((.80,.30),'STOMP.',170,rot=-6,fill=Wh),fx((.80,.55),'STOMP.',150,rot=5,fill=Wh)],
'17b':[SAY((.76,.13),"I'M HOME.",'w',72)],
'18a':[SAY((.72,.13),"WHERE'S MY VASE?",'w',56),SAY((.24,.86),'I CLEANED IT.','h',56)],
'18b':[SAY((.70,.13),'THE RUG LOOKS FULLER.','w',56)],
'18c':[SAY((.25,.20),'I FLUFFED IT.','h',66)],
'19a':[SAY((.27,.17),'CHIEF IS COMING\nTO DINNER.','w',58)],
'19b':[SAY((.36,.15),"OKAY. WHEN'S\nDINNER?",'h',50)],
'19c':[SAY((.60,.15),'DINNER?','h',66)],
'19d':[SAY((.40,.15),"YEAH, THE CHIEF'S COMING. MAKE SURE\nTO COOK HIM SOMETHING GOOD.",'w',46)],
'20a':[SAY((.26,.12),'HOW HARD CAN IT BE?','h',58)],
'20b':[],
'20c':[jp((.90,.44),'ジュー',130,jit=.02)],
'21a':[SAY((.66,.12),"THAT'S FISH-HEADED\nBUSINESSMAN'S KID.",'h',54)],
'21b':[jp((.90,.36),'シーン',130,jit=0)],
'22a':[cap((.05,.05),'59 MINUTES LATER.',size=66)],
'22b':[SAY((.42,.16),"HE'S LOITERING.",'h',52)],
'22c':[SAY((.40,.16),"HE'S SEVEN.",'w',56)],
'22d':[jp((.90,.44),'テクテク',100,jit=.03)],
'23a':[SAY((.80,.52),'OH, STILL\nGOOD.','h',58),fx((.22,.20),'CRASH!',190,rot=-7)],
'23b':[('fn',trail),RUSH((.36,.56),560,2300,120,K,wd=12),fx((.62,.15),'KRUNCH!',290,rot=-6)],
'23c':[jp((.90,.48),'!?',200,vert=False)],
'24a':[('bubble',(.50,.105),"THAT'S DESTRUCTION\nOF PRIVATE PROPERTY!",dict(tip='h',size=78,tail=.4,kind='shout'))],
'25a':[('fn',trail),SAY((.25,.17),'CRIMES\nARE FUN.','k',72),fx((.80,.85),'BANG!',210,rot=-6)],
'25b':[RUSH((.52,.55),620,2300,110,Wh,wd=13),SAY((.24,.16),'SPAGHETTI\nAGAIN.','k',60),SHLORP((.55,.90),size=240)],
'26a':[SAY((.86,.17),'OH NO.','h',84)],
'26b':[SAY((.44,.17),'NOW WE HAVE\nTWO PROBLEMS.',(1.02,-.1),50,tail=.2),steam((.40,.52,.16),(.60,.50,.18))],
'26c':[SAY((.46,.15),'WHAT DO YOU\nMEAN, SALANDRA?','h',48)],
'27a':[cap((.05,.05),"SIX O'CLOCK.",size=60),SAY((.60,.12),"I THINK HE'S HERE.",'w',60)],
'27b':[],
'28a':[SAY((.22,.14),'COME IN, CHIEF.','w',56),SAY((.80,.16),'SOMETHING\nSMELLS GREAT.','c',58)],
'26d':[smoke(.52,.36,60,6),jp((.90,.46),'プスプス',110,jit=.03),SAY((.20,.24),'UH OH.',(-.05,.75),84,tail=.4)],
'28b':[SAY((.70,.14),'I LOVE THE RUG.\nSO FLUFFY.','c',66)],
'29a':[SAY((.60,.125),"MAN, THIS IS REALLY GOOD.\nWHAT'S IN IT?",'c',80),jp((.765,.315),'キラキラ',84)],
'30a':[SAY((.79,.24),"OH, IT'S LOCAL.",'h',62)],
'30b':[SAY((.215,.33),"WAIT, ISN'T THIS\nFISH-HEADED\nBUSINESSMAN'S\nKID'S TIE?",'w',52)],
'30c':[sweaton('h',(-25,-130,46),(55,-150,44),(95,-20,46),(-30,40,38))],
'30d':[sweaton('c',(75,-80,46),(130,-15,48),(95,95,48),(145,175,42)),jp((.90,.80),'ギクッ',90)],
'31a':[SAY((.50,.115),"WE DON'T TALK ABOUT IT.",'c',96,tail=.4)]}
def cover(C):
    C.sfx(at(1000,330),'CLEANING HOUSE',300,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,600),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2620),'CHAPTER 16',size=74,dark=True)
FX={'00':[cover]}
