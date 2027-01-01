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
'1a':[SAY((.40,.10),"SALANDRA, IT'S TIME\nTO HANG UP MY HAT.",'h',72),SAY((.52,.86),"WHY? YOU'RE A\nGREAT DETECTIVE.",'w',72,tail=.3)],
'2a':[SAY((.70,.24),"I MIGHT BE A GREAT\nDETECTIVE, BUT I'M\nA LOUSY SHOT.",'h',56)],
'2b':[SAY((.26,.20),'YOU SHOOT\nEVERYONE.','w',62)],
'2c':[SAY((.75,.20),"AND THAT'S\nTHE PROBLEM.",'h',62)],
'3a':[SAY((.175,.20),"I'VE BEEN\nREFLECTING.",'h',62)],
'3b':[SAY((.50,.17),"A SMALL PERCENTAGE OF THOSE\nI SHOOT MIGHT NOT BE GUILTY.",(.40,-.16),50,tail=.8)],
'3c':[SAY((.24,.22),"BUT ISN'T\nEVERYONE GUILTY\nOF SOMETHING?",'w',56)],
'4a':[SAY((.24,.22),"VERY GUILTY.\nBUT STILL.",'h',62)],
'4b':[SAY((.72,.20),'DID YOUR BOSS\nPUT YOU ON LEAVE?','w',54)],
'4c':[SAY((.26,.18),'HE PUT ME\nON LEAVE.','h',66)],
'5a':[cap((.05,.05),'SO I HUNG UP MY HAT.',size=66)],
'5b':[cap((.05,.68),'AT LEAST FOR A WEEK.',size=66)],
'5c':[cap((.05,.10),'AND KEPT MY GUN.',size=66),cap((.05,.86),'YOU JUST NEVER KNOW WITH A HOUSE THIS DIRTY.',size=58)],
'6a':[('fn',lambda C,w,h,PT:(C.sfx((1069,330),'SHRIMP DETECTIVE',230,rot=-3,seed=4,jit=.06),C.sfx((1069,600),'CLEANS HOUSE.',300,rot=-3,seed=5,jit=.06)))],
'7a':[cap((.04,.05),'NEXT DAY.',size=60),SAY((.27,.40),"I'M HEADING TO WORK.\nI'LL BE BACK AT FIVE.",'w',54)],
'7b':[SAY((.71,.24),"BYE, SALANDRA.\nI'LL KEEP THE HOUSE CLEAN\nWHILE YOU'RE GONE.",'h',52)],
'7c':[SAY((.50,.13),"JUST DON'T\nSHOOT ANYTHING.",'w',48)],
'7d':[],
'8a':[cap((.05,.76),'SOON IT WAS QUIET.',size=62),jp((.10,.38),'パタパタ',100,jit=.03)],
'8b':[cap((.05,.20),'TOO QUIET.',size=62),fx((.20,.60),'BUMP.',150,rot=-6,fill=Wh)],
'8c':[('fn',trail)],
'9a':[TICK((.50,.62),560,860,26),fx((.50,.20),'CRASH!',250,rot=-5)],
'9b':[jp((.90,.46),'!?',170,vert=False)],
'9c':[('fn',path(7)[1]),star(150),fx((.30,.16),'BANG!',330,rot=-6)],
'10a':[SAY((.27,.13),"OH NO. THAT WAS\nHER MOTHER'S.",'h',68)],
'10b':[jp((.88,.24),'ジッ',110)],
'10c':[jp((.88,.34),'チラッ',110)],
'11a':[SAY((.74,.16),'TIME TO CLEAN\nUP THIS MESS.','h',58),jp((.07,.36),'ガシッ',120)],
'11b':[fx((.76,.17),'SHFF. SHFF.',130,rot=-5,fill=Wh)],
'11c':[SAY((.77,.22),'OOH,\nFLUFFY RUG.','h',66)],
'12a':[cap((.47,.06),"IT WASN'T LONG BEFORE I NOTICED\nSOMEBODY FOLLOWING ME.",size=48),fx((.80,.80),'VRRR.',120,rot=-4,fill=Wh)],
'12b':[cap((.04,.05),'BUT WHO WAS HE?',size=58),cap((.52,.84),'WHAT DID HE WANT?',size=58),jp((.90,.36),'ジーッ',130,jit=.02)],
'12c':[SAY((.26,.18),'BACK OFF.','h',72)],
'13a':[('fn',path(7)[1]),star(140),fx((.62,.17),'BANG!',330,rot=-5)],
'13b':[],
'13c':[SAY((.62,.17),'DANG, MORE\nEVIDENCE TO HIDE.','h',50)],
'13d':[SAY((.74,.12),'TIME TO GET\nTHE BROOM.','h',54)],
'14a':[cap((.05,.05),'AND THEN I SAW HIM.',size=64)],
'14b':[SAY((.76,.20),'NOBODY MOVE.','h',66)],
'14c':[jp((.90,.40),'プーン',130,jit=.02),TICK((.44,.52),250,380,14)],
'15a':[('fn',path(7)[1]),star(170),fx((.50,.13),'BANG!',520,rot=-6)],
'16a':[RUSH((.52,.52),620,2300,110,Wh,wd=13),SHLORP((.24,.70),'SPLORP!',165)],
'16b':[jp((.09,.36),'ホカホカ',120,jit=.02)],
'16c':[SAY((.23,.20),'JUST WHEN\nYOU THINK YOU\nKNOW A GUY.','h',56)],
'17a':[fx((.80,.30),'STOMP.',170,rot=-6,fill=Wh),fx((.80,.55),'STOMP.',150,rot=5,fill=Wh)],
'17b':[fx((.70,.12),'KNOCK. KNOCK. KNOCK.',118,rot=3,fill=Wh)],
'18a':[SAY((.68,.13),"I'M HOME.\nWHERE'S MY VASE?",'w',56),SAY((.24,.86),'CLEANED IT.','h',56)],
'18b':[SAY((.66,.15),'AND THE RUG\nLOOKS FULLER.','w',56)],
'18c':[SAY((.25,.20),'FLUFFED IT.','h',66)],
'19a':[SAY((.28,.20),'CHIEF IS COMING\nTO DINNER. BETTER COOK\nSOMETHING GOOD.','w',52)],
'19b':[SAY((.26,.12),'HOW HARD CAN IT BE?','h',58)],
'19c':[],
'20a':[jp((.90,.44),'ジュー',130,jit=.02)],
'20b':[],
'20c':[],
'20d':[SAY((.72,.14),"WHAT'S HE DOING?",(1.04,.40),60),jp((.08,.60),'テクテク',90,jit=.03)],
'21a':[cap((.05,.05),'58 MINUTES LATER.',size=66),SAY((.27,.88),"HE'S STILL LOITERING.",(.90,.74),58)],
'21b':[SAY((.28,.28),'SEVEN-YEAR-OLDS\nARE ALLOWED\nTO LOITER.','w',58)],
'21c':[jp((.92,.44),'シーン',110,jit=0)],
'22a':[SAY((.76,.50),'THE ROAST SHOULD\nALMOST BE DONE.','h',52),fx((.20,.20),'CRASH!',190,rot=-7)],
'22b':[('fn',trail),RUSH((.36,.56),560,2300,120,K,wd=12),fx((.62,.15),'KRUNCH!',290,rot=-6)],
'22c':[YELL((.85,.14),'WHAT?','h',62)],
'23a':[('bubble',(.50,.105),"THAT'S DESTRUCTION\nOF PRIVATE PROPERTY!",dict(tip='h',size=78,tail=.4,kind='shout'))],
'24a':[('fn',path(5)[1]),star(90),SAY((.25,.15),'CRIMES\nARE FUN.','k',72),fx((.66,.17),'BANG!',300,rot=-6)],
'24b':[RUSH((.70,.55),620,2300,110,Wh,wd=13),SAY((.24,.20),'SPAGHETTIED\nAGAIN.','k',62),SHLORP((.34,.88),size=230)],
'25a':[('bubble',(.50,.14),'UH OH.',dict(tip='h',also='w',size=88,tail=.45))],
'25b':[SAY((.715,.22),"I SPAGHETTIED THE\nNEIGHBOR'S SON. AGAIN.",'h',58)],
'25c':[SAY((.79,.24),"AND YOU BURNT\nTHE ROAST.",(1.10,.75),58,tail=.6),smoke(.52,.36,60,6),jp((.10,.52),'プスプス',110,jit=.03)],
'26a':[SAY((.49,.16),'WHAT ARE WE\nGOING TO DO?','w',58)],
'26b':[SAY((.62,.16),"I'LL TAKE\nCARE OF IT.",'h',56)],
'26d':[fx((.24,.16),'DING DONG.',150,rot=-6,fill=Wh)],
'27a':[SAY((.22,.14),'COME IN, CHIEF.','w',56),SAY((.80,.16),'SOMETHING\nSMELLS GREAT.','c',58)],
'27b':[SAY((.72,.13),'WOW, I LOVE THIS\nBIG FLUFFY RUG.','c',62)],
'28a':[cap((.10,.075),'HALFWAY THROUGH THE MEAL.',size=62),SAY((.62,.18),"THE SPAGHETTI TASTES DIFFERENT.\nWHAT IS IT?",'c',76),jp((.765,.33),'キラキラ',80)],
'29a':[SAY((.79,.24),"OH, IT'S LOCAL.",'h',62)],
'29b':[SAY((.26,.12),"IS THIS OUR\nNEIGHBOR'S KID?",'w',68)],
'30a':[sweaton('h',(175,-300,30),(365,-315,27),(405,-120,31),(312,-20,27),(150,-60,25)),jp((.12,.10),'ダラダラ',110)],
'30b':[sweaton('c',(-375,-215,30),(-200,-235,27),(-420,-30,31),(-300,80,27),(-150,-110,25)),jp((.85,.10),'ギクッ',110)],
'31a':[SAY((.50,.115),"WE DON'T TALK ABOUT IT.",'c',96,tail=.4)]}
def cover(C):
    C.sfx(at(1000,330),'CLEANING HOUSE',300,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,600),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2620),'CHAPTER 16',size=74,dark=True)
FX={'00':[cover]}
