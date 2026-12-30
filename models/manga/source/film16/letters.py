"""HOUSE SPECIAL, chapter 16: every word, sound and impact line, panel by panel. h Shrimp Detective, w Salandra, c Chief Eel, k Mr. Finley's son."""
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
'1a':[cap((.05,.05),'I HUNG UP MY HAT.',size=66)],
'1b':[cap((.04,.70),'I HUNG UP MY\nGOOD COAT.',size=62)],
'1c':[cap((.05,.05),'I KEPT THE GUN.',size=66),cap((.37,.85),'YOU NEVER KNOW WITH A HOUSE.',size=62)],
'2a':[cap((.10,.075),'NOW I CLEAN HOUSE.',size=84)],
'3a':[SAY((.27,.13),"I'LL BE BACK AT FIVE.\nKEEP THE HOUSE CLEAN.",'w',54)],
'3b':[SAY((.76,.20),'I CLEANED UP\nA WHOLE TOWN.','h',62)],
'3c':[SAY((.42,.13),"DON'T SHOOT\nANYTHING.",'w',58)],
'3d':[SAY((.64,.90),"I'M RETIRED.",'h',58)],
'4a':[cap((.05,.05),'IT WAS QUIET.',size=62),jp((.90,.42),'パタパタ',110,jit=.03)],
'4b':[fx((.24,.20),'BUMP.',170,rot=-6,fill=Wh)],
'4c':[SAY((.25,.18),"WHO'S THERE?",'h',66)],
'5a':[('fn',path()[1]),star(120),fx((.66,.17),'BANG!',260,rot=-6)],
'5b':[RUSH((.52,.52),620,2300,110,Wh,wd=13),SHLORP((.42,.88))],
'6a':[SAY((.24,.14),'OH.','h',90)],
'6b':[SAY((.25,.18),"THAT WAS\nHER MOTHER'S.",'h',58)],
'7a':[jp((.10,.36),'チラッ',130)],
'7b':[fx((.76,.17),'SHFF. SHFF.',130,rot=-5,fill=Wh)],
'7c':[SAY((.78,.24),'CLEAN.','h',80)],
'8a':[cap((.05,.05),'THEN I NOTICED SOMEBODY\nWAS FOLLOWING ME.',size=54),fx((.80,.80),'VRRR.',120,rot=-4,fill=Wh)],
'8b':[jp((.90,.36),'ジーッ',130,jit=.02)],
'8c':[SAY((.26,.18),'BACK OFF.','h',72)],
'9a':[('fn',path()[1]),star(120),fx((.70,.16),'BANG!',260,rot=-6)],
'9b':[RUSH((.52,.52),620,2300,110,Wh,wd=13),SHLORP((.20,.30),size=165)],
'9c':[SAY((.52,.15),'OH.','h',90),fx((.24,.88),'SPLURP.',180,rot=-5)],
'10a':[cap((.05,.05),'THEN I SAW HIM.',size=64)],
'10b':[SAY((.40,.10),'NOBODY MOVE.','h',58)],
'10c':[jp((.86,.62),'……',110,jit=0)],
'10d':[SAY((.80,.82),"HIM AGAIN.",'h',72)],
'11a':[('fn',path(7)[1]),star(170),fx((.52,.13),'BANG!',520,rot=-6)],
'12a':[RUSH((.52,.52),620,2300,110,Wh,wd=13),SHLORP((.22,.70),size=165)],
'12b':[jp((.09,.36),'ホカホカ',120,jit=.02)],
'12c':[SAY((.25,.18),'I KNEW\nTHAT GUY.','h',68)],
'13a':[fx((.80,.30),'STOMP.',170,rot=-6,fill=Wh),fx((.80,.55),'STOMP.',150,rot=5,fill=Wh)],
'13b':[SAY((.76,.13),"I'M HOME.",'w',72)],
'14a':[SAY((.72,.13),'WHERE IS THE VASE?','w',56),SAY((.24,.86),'I CLEANED IT.','h',56)],
'14b':[SAY((.70,.13),'THE RUG LOOKS... FULLER.','w',56)],
'14c':[SAY((.25,.20),'I FLUFFED IT.','h',66)],
'15a':[SAY((.27,.17),'THE CHIEF IS COMING\nTO DINNER.','w',58)],
'15b':[SAY((.25,.20),'MY BOSS?','h',72)],
'15c':[SAY((.50,.12),'COOK HIM SOMETHING GOOD.','w',58)],
'16a':[SAY((.26,.12),'HOW HARD CAN IT BE?','h',58),],
'16b':[jp((.90,.44),'ジュー',130,jit=.02)],
'16c':[fx((.74,.16),'BOING. BOING.',110,rot=-4,fill=Wh)],
'17a':[SAY((.36,.12),"THAT'S THE FISH-HEADED\nBUSINESSMAN'S KID.",(1.02,.08),52,tail=.1)],
'17b':[SAY((.77,.80),"HE'S LOITERING.",'h',66)],
'17c':[SAY((.27,.18),"HE'S SEVEN.",'w',72)],
'18a':[SAY((.19,.15),'PINCH OF SALT.','h',56),jp((.90,.42),'グツグツ',110,jit=.03)],
'18b':[('fn',trail),fx((.28,.20),'THUP!',200,rot=-6,fill=Wh)],
'18c':[fx((.62,.17),'CRASH!',270,rot=-5)],
'19a':[jp((.90,.48),'!?',220,vert=False)],
'19b':[('fn',path(7)[1]),star(110),fx((.70,.10),'BANG!',420,rot=-6)],
'20a':[('fn',trail),SAY((.25,.15),'OOPS.','k',72)],
'20b':[RUSH((.52,.55),620,2300,110,Wh,wd=13),SAY((.24,.16),'AW, MAN.','k',66),SHLORP((.55,.90),size=260)],
'21a':[SAY((.70,.13),'OH.','h',150)],
'22a':[smoke(.52,.40,70,6),jp((.90,.44),'プスプス',110,jit=.03)],
'22b':[SAY((.25,.18),'OH.','h',90)],
'22c':[cap((.05,.05),"SIX O'CLOCK.",size=64)],
'23a':[smoke(.52,.36,60,5)],
'23b':[steam((.36,.40,.24),(.55,.34,.26),(.72,.42,.22))],
'23c':[jp((.88,.70),'ゴクリ',95),sweat((.20,.24,50))],
'23d':[jp((.86,.40),'テクテク',95,jit=.03)],
'24a':[steam((.27,.40,.20),(.42,.33,.22),(.60,.34,.23),(.75,.41,.20)),jp((.90,.30),'キラキラ',170)],
'25a':[SAY((.22,.13),'COME IN, CHIEF.','w',56),SAY((.80,.15),'SOMETHING\nSMELLS GOOD.','c',58)],
'25b':[jp((.90,.36),'ヒュウウ',120,jit=.02)],
'26a':[SAY((.62,.125),'THIS IS GOOD.','c',90)],
'27a':[SAY((.25,.17),"WHAT'S IN IT?",'c',66)],
'27b':[SAY((.79,.82),"IT'S LOCAL.",'h',72)],
'27c':[jp((.09,.36),'ニュル',130)],
'28a':[SAY((.33,.11),"WAIT. ISN'T THIS THE\nFISH-HEADED BUSINESSMAN'S KID?",'w',54)],
'28b':[sweat((.22,.24,60),(.80,.30,52)),jp((.92,.42),'ギクッ',110)],
'28c':[jp((.90,.36),'……',110,jit=0)],
'29a':[SAY((.50,.115),"WE DON'T TALK ABOUT IT.",'c',96,tail=.4)]}
def cover(C):
    C.sfx(at(1000,330),'HOUSE SPECIAL',345,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,600),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2620),'CHAPTER 16',size=74,dark=True)
FX={'00':[cover]}
