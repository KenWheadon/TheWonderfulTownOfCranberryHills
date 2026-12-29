"""SHELF LIFE, chapter 17: every word, sound and impact line, panel by panel. h Shrimp Detective, t Todd, w Salandra, n Nana Suplex, g the guard, d Daniel."""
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

def wind(n=9,seed=3,y0=.12,y1=.88,x0=.02,x1=.98,a=.05):
    """the gust: long strokes from the left to the right that end in a curl"""
    def f(C,w,h,PT):
        r=random.Random(seed)
        for i in range(n):
            y=h*(y0+(y1-y0)*(i+.5)/n+r.uniform(-.02,.02)); xa=w*(x0+r.uniform(0,.30)); xb=w*(x1-r.uniform(0,.25)); A=h*a*r.uniform(.5,1.1); ph=r.uniform(0,6); q=[(xa+(xb-xa)*u,y+A*math.sin(ph+u*5)) for u in[j/40 for j in range(41)]]
            if i%2: X,Y=q[-1]; R_=h*r.uniform(.035,.055); q+=[(X+R_*(1-v*.7)*math.sin(v*7.5),Y-R_+R_*(1-v*.7)*math.cos(v*7.5)) for v in[j/24 for j in range(25)]]
            for c,wd in((Wh,26),(K,9)): C.d.line([(p*C.k,s*C.k) for p,s in q],fill=c,width=int(wd*C.k),joint='curve')
    return('fn',f)
def shotline(z=170):
    """all the way across the lot"""
    def f(C,w,h,PT):
        (x,y),(X,Y)=PT['gun'][:2],PT['tgt'][:2]; D=math.hypot(X-x,Y-y); c,q=(X-x)/D,(Y-y)/D
        for col,wa,wb in((Wh,26,9),(R,14,4)): C.d.polygon([(v*C.k,u*C.k) for v,u in((x-q*wa,y+c*wa),(x+q*wa,y-c*wa),(X+q*wb,Y-c*wb),(X-q*wb,Y+c*wb))],fill=col)
        C.burst((x,y),z*.42,z*1.25,11,3,Wh,K,7,core=R); C.burst((X,Y),z*.18,z*.55,9,5,Wh,K,5,core=R)
    return('fn',f)
def halffoot(C,w,h,PT):
    """the measure over the cart: this is how much"""
    (x,y),(X,Y)=PT['m0'][:2],PT['m1'][:2]; y=min(y,Y)-26
    for c,wd in((Wh,26),(R,11)):
        for q in(((x,y),(X,y)),((x,y-34),(x,y+34)),((X,y-34),(X,y+34))): C.d.line([(a*C.k,b_*C.k) for a,b_ in q],fill=c,width=int(wd*C.k))
OFF=dict(tail=.1)
L={
'1a':[cap((.05,.045),'I USED TO SOLVE CRIMES.',size=66)],
'1b':[cap((.05,.05),'NOW I SOLVE DINNER.',size=66)],
'2a':[],
'2b':[SAY((.25,.20),"AND DON'T SHOOT\nANYTHING.",'w',60)],
'2c':[SAY((.29,.17),"WHAT IF IT'S GUILTY?",'h',54),SAY((.74,.86),"IT'S GROCERIES.",'w',54)],
'3a':[cap((.10,.075),'OPEN 24 HOURS A DAY.',size=78),cap((.48,.885),'SUSPICIOUS.',size=92)],
'4a':[SAY((.30,.13),'WHAT HAPPENS IF\nI RETURN IT?','h',56)],
'4b':[SAY((.25,.22),"THERE'S A\nUNICORN.",'t',64)],
'4c':[SAY((.30,.14),"AND IF I DON'T?",'h',54),SAY((.72,.87),"THEN THERE ISN'T.",'t',54)],
'5a':[cap((.05,.045),"A MAN WHO DOESN'T RETURN HIS CART...",size=60)],
'5b':[cap((.36,.86),'...IS CAPABLE OF ANYTHING.',size=60)],
'6a':[],
'6b':[SAY((.77,.18),'FOUR DOLLARS.\nFAIR.','h',62)],
'7a':[],
'7b':[SAY((.77,.20),'SAME TOMATOES.','h',60)],
'7c':[SAY((.50,.13),'DIFFERENT STORY.',(-.01,.10),60,**OFF)],
'8a':[SAY((.70,.13),"THAT FEELS LIKE\nTHEY'RE TRYING\nTO SCAM ME.",'h',62)],
'8b':[sweat((.33,.24,62),(.66,.40,50),(.28,.56,44))],
'9a':[star(150),fx((.70,.20),'BANG!',290,rot=-6)],
'9b':[RUSH((.52,.52),620,2300,110,Wh,wd=13)],
'9c':[fx((.46,.86),'SHLORP!',300,rot=4)],
'10a':[SAY((.62,.13),"SIR. YOU CAN'T SHOOT THE\nMERCHANDISE UNLESS YOU'RE\nGONNA PAY FOR IT.",'t',52)],
'10b':[SAY((.25,.80),"I DON'T NEED THAT\nMUCH SPAGHETTI.",'h',56)],
'10c':[SAY((.66,.14),'SIR.','t',58)],
'11a':[SAY((.73,.13),'A DOZEN. HONEST.',(1.01,.05),60,**OFF)],
'11b':[SAY((.27,.13),'THE VALUE PACK.',(-.01,.05),60,**OFF)],
'12a':[SAY((.68,.15),'THE VALUE PACK COSTS MORE.','h',54)],
'12b':[SAY((.78,.80),'WHOSE VALUE?','h',66)],
'12c':[star(150),fx((.62,.17),'BANG!',230,rot=-5)],
'13a':[fx((.30,.84),'SPLURP!',290,rot=-5)],
'13b':[SAY((.76,.14),'SIR. THE MERCHANDISE.','t',54),SAY((.30,.88),"I DON'T NEED THAT MUCH SPAGHETTI.",'h',52)],
'14a':[SAY((.30,.115),'WHICH ONE\nIS FREE?','h',76),SAY((.74,.885),'EITHER ONE.','t',70)],
'15a':[SAY((.25,.20),"SO THEY'RE\nALL FREE.",'h',60)],
'15b':[SAY((.24,.22),'NO.','t',84)],
'15c':[SAY((.68,.14),'SOMEBODY IN THIS\nPILE IS LYING.','h',56)],
'16a':[jp((.42,.30),'チャッ',150)],
'16b':[star(130),fx((.66,.84),'BANG!',300,rot=-5)],
'17a':[fx((.52,.12),'SHLOOORP!',380,rot=-4),SAY((.40,.90),"I DEFINITELY DON'T NEED\nTHAT MUCH SPAGHETTI.",'h',62)],
'18a':[SAY((.50,.12),'TWICE THE SPAGHETTI. TWICE THE PRICE. PLUS A CENT.',(-.01,.03),44,**OFF)],
'18b':[SAY((.77,.18),'THEY THOUGHT\nNOBODY WOULD\nCHECK.','h',58)],
'19a':[('fn',path(7)[1]),star(120),fx((.52,.17),'BANG!',250,rot=-6)],
'19b':[SAY((.66,.13),'THAT WAS ALREADY\nSPAGHETTI.','t',56)],
'19c':[SAY((.25,.78),"NOW IT'S\nCOOKED.",'h',62)],
'20a':[SAY((.25,.22),'SECURITY TO\nAISLE NINE.','t',58),SAY((.80,.20),'AND TEN.\nAND ELEVEN.','t',50)],
'20b':[SAY((.60,.12),"SIR, YOU'RE TURNING EVERYTHING\nINTO SPAGHETTI.",'g',50)],
'20c':[SAY((.27,.84),'NOT EVERYTHING.',(-.01,.70),58,**OFF),sweat((.585,.40,46))],
'21a':[cap((.10,.075),'I WAS ASKED TO LEAVE.',size=72),cap((.30,.885),'I WAS LEAVING ANYWAY.',size=72)],
'22a':[SAY((.66,.13),"THAT'S A LOT OF SPAGHETTI.",'t',56)],
'22b':[SAY((.74,.18),'IT WAS\nON SALE.','n',66)],
'23a':[cap((.05,.045),"MAYBE I'M NOT A HUSBAND.",size=62)],
'23b':[cap((.05,.05),"MAYBE I'M JUST A GUN IN AN APRON.",size=62)],
'24a':[cap((.05,.05),'THEN I SAW HIM.',size=62)],
'24b':[cap((.05,.06),'A MAN WITH A CHOICE.',size=58)],
'24c':[cap((.05,.06),'HIS CAR WAS RIGHT THERE.',size=58)],
'25a':[cap((.10,.075),'BUT HE WALKED.',size=78),cap((.44,.885),'THE WHOLE WAY.',size=78)],
'26a':[fx((.24,.20),'CLANK.',190,rot=-6,fill=Wh)],
'26b':[],
'26c':[SAY((.74,.80),"THERE'S ONE GOOD\nMAN IN THIS TOWN.",'h',54)],
'27a':[wind(10),jp((.10,.36),'ビュウ',190)],
'27b':[wind(5,5,.10,.55),fx((.62,.84),'SQUEAK.',190,rot=5,fill=Wh)],
'27c':[jp((.90,.40),'ギロッ',120)],
'28a':[SAY((.50,.10),"THAT MAN DIDN'T RETURN HIS CART.",'h',84,tail=.3)],
'29a':[('fn',halffoot),SAY((.32,.14),"SIR. THAT'S HALF A FOOT.",(-.01,.05),54,**OFF)],
'29b':[SAY((.72,.13),'HE BROUGHT IT BACK.','g',56)],
'29c':[SAY((.25,.80),"THAT'S HOW\nIT STARTS.",'h',62)],
'30a':[shotline(),fx((.60,.14),'BANG!',560,rot=-6)],
'31a':[RUSH((.52,.46),1000,2700,120,K,wd=13),fx((.50,.88),'SHLORP!',430,rot=4)],
'32a':[],
'32b':[SAY((.72,.13),'CASE CLOSED.','h',66)],
'33a':[fx((.50,.55),'CLOP CLOP CLOP',210,rot=-4,fill=Wh,edge=K)],
'33b':[],
'34a':[],
'34b':[],
'35a':[]}
def cover(C):
    C.sfx(at(1000,330),'SHELF LIFE',440,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,600),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2620),'CHAPTER 17',size=74,dark=True)
FX={'00':[cover]}
