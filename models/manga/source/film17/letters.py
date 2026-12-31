"""SHELF LIFE, chapter 17: every word, sound and impact line, panel by panel. h Shrimp Detective, t Todd, w Salandra, n Nana Suplex, b Bean Can Woman, g the guard, d Daniel."""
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
THINK=lambda at,t,who,size=60,**k:b(at,t,who,**{'size':size,'tail':.5,'kind':'thought',**k})
def stars(*Q):
    """more shots than one: a star for each. Shares of the panel from the muzzle, size"""
    def f(C,w,h,PT):
        x,y=PT['gun'][:2]
        for dx,dy,z in Q: C.burst((x+dx*w,y+dy*h),z*.42,z*1.25,11,3,Wh,K,7,core=R)
    return('fn',f)
L={
'1a':[cap((.05,.045),'I USED TO SOLVE CRIMES.',size=66)],
'1b':[cap((.05,.05),'NOW I SOLVE DINNER.',size=66)],
'2a':[],
'2b':[SAY((.25,.20),"AND DON'T SHOOT\nANYTHING.",'w',60)],
'2c':[SAY((.29,.17),"WHAT IF IT'S GUILTY?",'h',54),SAY((.74,.86),"IT'S JUST GROCERIES.",'w',54)],
'3a':[SAY((.36,.085),'OPEN 24 HOURS A DAY?','h',78,tail=.06),b((.68,.905),"THAT'S SUSPICIOUS.",(.52,.70),size=78,tail=.35)],
'4a':[SAY((.30,.13),'HEY, WHAT HAPPENS\nIF I RETURN IT?','h',56)],
'4b':[SAY((.25,.22),"THERE'S A\nUNICORN.",'t',64)],
'4c':[SAY((.30,.14),"AND IF I DON'T?",'h',54),SAY((.72,.87),"THEN THERE ISN'T.",'t',54)],
'5a':[cap((.05,.045),"A MAN WHO DOESN'T RETURN HIS CART...",size=60)],
'5b':[cap((.36,.86),'...IS CAPABLE OF ANYTHING.',size=60)],
'6a':[THINK((.70,.17),'AND THAT\nINCLUDES CRIME.','h',56)],
'6b':[],
'6c':[SAY((.77,.22),'FOUR DOLLARS?\nFAIR.','h',62)],
'7a':[],
'7b':[SAY((.77,.20),'SAME TOMATOES.','h',60)],
'7c':[SAY((.50,.13),'DIFFERENT STORY.',(-.01,.10),60,**OFF)],
'8a':[SAY((.70,.15),"FEELS LIKE THEY'RE\nTRYING TO SCAM ME.",'h',60)],
'8b':[sweat((.30,.20,80),(.70,.34,66),(.24,.52,56),(.76,.62,72))],
'9a':[RUSH('gun',560,2900,120,K,wd=14),star(300),fx((.50,.13),'BANG!',560,rot=-6)],
'10a':[SAY((.56,.14),'SIR, YOU HAVE TO PAY FOR ALL\nMERCHANDISE YOU SHOOT.','t',52)],
'10b':[],
'10c':[SAY((.24,.78),'BUT IT WAS\nA CRIME.','h',62)],
'11a':[SAY((.24,.24),'...','t',84)],
'11b':[SAY((.78,.78),'FINE.','h',70)],
'11c':[fx((.24,.62),'FLOP.',190,rot=-7,fill=Wh)],
'12a':[SAY((.70,.13),'A DOZEN EGGS. HONEST.',(1.01,.05),58,**OFF)],
'12b':[SAY((.30,.13),"THIRTEEN? THAT'S NOT EVEN\nA GOOD NUMBER OF EGGS.",(-.01,.05),54,**OFF)],
'13a':[SAY((.66,.15),"FOR FIVE DOLLARS? THAT\nDOESN'T EVEN MAKE SENSE.",'h',52)],
'13b':[SAY((.78,.80),'WHOSE VALUE?','h',66)],
'13c':[SAY((.26,.78),'THE ONLY VALUE I SEE IS\nA VALUABLE CRIMINAL.','h',52)],
'14a':[star(150),fx((.66,.80),'BANG!',250,rot=-5)],
'14b':[SAY((.27,.14),'PERFECT.',(-.01,.10),66,**OFF)],
'14c':[SAY((.74,.13),'SIR. THE MERCHANDISE.','t',54),SAY((.17,.17),'FINE.','h',62)],
'15a':[SAY((.30,.115),'WHICH ONE\nIS FREE?','h',76),SAY((.74,.885),'EITHER ONE.','t',70)],
'16a':[SAY((.25,.20),"SO THEY'RE\nALL FREE?",'h',60)],
'16b':[SAY((.24,.22),'NO.','t',84)],
'16c':[SAY((.68,.14),'SOMEBODY IN THIS\nPILE IS LYING.','h',56)],
'17a':[SAY((.27,.13),'NOW TALK.','h',66),jp((.44,.62),'チャッ',130)],
'17b':[],
'17c':[SAY((.76,.80),'THE SILENT\nTYPE, EH?','h',62)],
'18a':[SAY((.28,.18),'SIR, IF YOU SHOOT\nTHE BEANS...','t',56)],
'18b':[SAY((.30,.12),'THERE ARE NO BEANS.','b',66)],
'18c':[SAY((.30,.84),"THAT'S ALL I\nNEEDED TO HEAR.",'h',62)],
'19a':[RUSH('gun',620,3000,130,K,wd=15),stars((.10,-.05,210),(.16,.05,170),(0,0,290)),fx((.34,.12),'BANG!',430,rot=-9,seed=3),fx((.66,.235),'BANG!',430,rot=5,seed=4),fx((.60,.87),'BANG!',520,rot=-5,seed=6)],
'20a':[fx((.20,.20),'CLICK!',150,rot=-8,fill=Wh),fx((.76,.76),'CLINK CLINK CLINK CLINK',104,rot=4,fill=Wh)],
'20b':[stars((.12,-.06,110),(0,0,190)),fx((.54,.17),'BANG!',215,rot=-7),fx((.50,.86),'BANG!',215,rot=5,seed=5)],
'20c':[fx((.48,.17),'BANG!',215,rot=6,seed=4),fx((.52,.87),'BANG!',235,rot=-6,seed=8)],
'20d':[fx((.80,.25),'CLICK!',150,rot=7,fill=Wh),fx((.24,.80),'CLINK CLINK CLINK',116,rot=-5,fill=Wh)],
'20e':[stars((.05,-.10,130),(0,0,210)),fx((.24,.18),'BANG!',250,rot=-8),fx((.72,.22),'BANG!',290,rot=4,seed=7),fx((.70,.83),'BANG!',330,rot=-5,seed=9)],
'21a':[fx((.52,.12),'SHLOOORP!',380,rot=-4),SAY((.56,.895),'HOW IS HE EVEN CARRYING\nALL THOSE?','t',64,tail=.55)],
'22a':[SAY((.50,.12),'TWICE THE SPAGHETTI. TWICE THE PRICE. PLUS A CENT.',(-.01,.03),44,**OFF)],
'22b':[SAY((.77,.18),'THEY THOUGHT\nNOBODY WOULD\nCHECK.','h',58)],
'23a':[('fn',path(7)[1]),star(120),fx((.52,.17),'BANG!',250,rot=-6)],
'23b':[SAY((.66,.13),'IT WAS ALREADY\nSPAGHETTI.','t',56)],
'23c':[SAY((.25,.78),"NOW IT'S\nCOOKED.",'h',62)],
'24a':[SAY((.27,.24),"WE'VE GOT A\nSPAGHETTI SHRIMP\nON AISLE NINE.",'g',54)],
'24b':[SAY((.62,.12),'SIR, YOU HAVE TO LEAVE.','g',56)],
'24c':[SAY((.30,.14),'BUT WHAT ABOUT\nTHE SPAGHETTI?','h',56)],
'25a':[SAY((.23,.26),"WE'LL MAKE IT\nHALF OFF.",'t',56),SAY((.82,.24),'JUST GO.','t',56)],
'25b':[cap((.05,.05),'I WAS ASKED TO LEAVE.',size=66),cap((.42,.90),'I WAS LEAVING ANYWAY.',size=66)],
'26a':[SAY((.66,.13),"THAT'S A LOT OF SPAGHETTI.",'t',56)],
'26b':[SAY((.74,.18),'IT WAS\nON SALE.','n',66)],
'27a':[cap((.05,.045),"MAYBE I'M NOT A HUSBAND.",size=62)],
'27b':[cap((.05,.05),"MAYBE I'M JUST A GUN IN AN APRON.",size=62)],
'28a':[cap((.05,.05),'THEN I SAW HIM.',size=62)],
'28b':[cap((.05,.06),'A MAN WITH A CHOICE.',size=58)],
'28c':[cap((.05,.06),'HIS CAR WAS RIGHT THERE.',size=58)],
'29a':[cap((.10,.075),'BUT HE WALKED.',size=78),cap((.44,.885),'THE WHOLE WAY.',size=78)],
'30a':[fx((.24,.20),'CLANK.',190,rot=-6,fill=Wh)],
'30b':[],
'30c':[SAY((.74,.80),"THERE'S ONE GOOD\nMAN IN THIS TOWN.",'h',54)],
'31a':[],
'31b':[wind(8,3,.10,.80),jp((.08,.36),'ビュウ',170),fx((.56,.84),'SQUEAK.',170,rot=4,fill=Wh)],
'31c':[wind(3,5,.08,.40)],
'31d':[wind(3,9,.08,.40),fx((.62,.30),'BOOP.',190,rot=-7,fill=Wh)],
'32a':[SAY((.50,.10),"THAT MAN DIDN'T RETURN HIS CART.",'h',84,tail=.3)],
'33a':[('fn',halffoot)],
'33b':[SAY((.70,.13),"SIR, IT'S HALF A FOOT.",'g',56)],
'33c':[SAY((.25,.80),"THAT'S HOW\nIT STARTS.",'h',62)],
'34a':[shotline(),fx((.58,.13),'BANG!',560,rot=-6)],
'35a':[RUSH((.52,.46),1000,2700,120,K,wd=13),fx((.50,.88),'SHLORP!',430,rot=4)],
'36a':[],
'36b':[SAY((.72,.13),'CASE CLOSED.','h',66)],
'37a':[fx((.50,.55),'CLOP CLOP CLOP',210,rot=-4,fill=Wh,edge=K)],
'37b':[],
'38a':[],
'38b':[],
'39a':[]}
def cover(C):
    C.sfx(at(1000,330),'SHELF LIFE',440,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,600),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2620),'CHAPTER 17',size=74,dark=True)
FX={'00':[cover]}
