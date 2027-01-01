"""TUNNEL VISION, chapter 15: every word, sound and impact line, panel by panel. s Shrimp Detective, c the Cyclops (what he means is a subtitle in brackets), i inspector, w bread man, g the pig, n the nanny, j the Cheeto Clown, f Mr. Finley, rm the reflection."""
import math,random
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k)
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07,vert=True),**k}; return('sfx',at,t,size,k)
RUSH=lambda at,r0=420,r1=2300,n=110,fill=K,**k:('focus',at,r0,r1,n,dict(fill=fill,**{'seed':5,'wd':12,**k}))
TICK=lambda at,r0,r1,n=24,**k:('ticks',at,r0,r1,n,dict(fill=K,**{'wd':9,**k}))
def flash(z=150,streak=1,stop=None):
    """the shot: a line to where he aims, and the star at the muzzle. stop = where the bullet ends, in parts of the panel"""
    def f(C,w,h,PT):
        if 'gun' not in PT: return
        (x,y),(X,Y)=PT['gun'][:2],PT['aim'][:2]; D=math.hypot(X-x,Y-y) or 1; c,q=(X-x)/D,(Y-y)/D; L=max(w,h)*1.6
        if stop: X,Y=stop[0]*w,stop[1]*h; L=math.hypot(X-x,Y-y); c,q=(X-x)/L,(Y-y)/L
        if streak:
            for o,wd,col in((0,15,Wh),(0,8,R)): C.d.polygon([(v*C.k,u*C.k) for v,u in((x-q*wd,y+c*wd),(x+q*wd,y-c*wd),(x+c*L+q*wd*1.6,y+q*L-c*wd*1.6),(x+c*L-q*wd*1.6,y+q*L+c*wd*1.6))],fill=col)
        C.burst((x+c*z*.35,y+q*z*.35),z*.42,z*1.25,11,3,Wh,K,7,core=R)
    return('fn',f)
SAY=lambda at,t,who,size=60,**k:b(at,t,who,**{'size':size,'tail':.4,**k})
SH=lambda at,t,who,size=70,**k:SAY(at,t,who,size,kind='shout',**k)
def sub(at,t,size=60):
    """a subtitle: white on black, in the middle of the place given"""
    def f(C,w,h,PT):
        W_,H_=C.size(t,'ital',size*1.1); C.caption((at[0]*w-W_/2-size*.6,at[1]*h-H_/2-size*.46),t,size=size,dark=True)
    return('fn',f)
def eyes(P,r=26):
    def f(C,w=PWH[0],h=PWH[1],PT=None):
        for x,y,k,g in P:
            for s in(-1,1):
                X,Y=x*w+s*r*k*1.35,y*h; C.d.ellipse([(X-r*k)*C.k,(Y-r*k*.82)*C.k,(X+r*k)*C.k,(Y+r*k*.82)*C.k],fill=Wh); q=r*k*.42; X+=g[0]*r*k*.42; Y+=g[1]*r*k*.3; C.d.ellipse([(X-q)*C.k,(Y-q)*C.k,(X+q)*C.k,(Y+q)*C.k],fill=K)
    return f
PWH=(2138,3075)
def shake(P,n=3,k=46):
    """little arcs beside something that trembles"""
    def f(C,w,h,PT):
        for x,y,s in P:
            for i in range(n): r=k*(1+.55*i); C.d.arc([(x*w-r)*C.k,(y*h-r)*C.k,(x*w+r)*C.k,(y*h+r)*C.k],-38 if s>0 else 142,38 if s>0 else 218,fill=K,width=int(8*C.k))
    return('fn',f)
def sweat(P,k=1.):
    def f(C,w,h,PT):
        for x,y,s in P:
            z=30*k*s; X,Y=x*w,y*h; q=[(X,Y-z*1.9)]+[(X+z*math.cos(a),Y+z*math.sin(a)) for a in[math.radians(v) for v in range(-28,209,14)]]; q=[(a*C.k,b_*C.k) for a,b_ in q]; C.d.polygon(q,fill=Wh); C.d.line(q+q[:2],fill=K,width=int(6*C.k),joint='curve')
    return('fn',f)
def rush(seed=3,n=30,lo=0.,hi=1.,fill=Wh,wd=5,x=(0.,1.)):
    """speed: level strokes across the picture"""
    def f(C,w,h,PT):
        r=random.Random(seed)
        for i in range(n): y=r.uniform(lo,hi)*h; a=r.uniform(x[0]-.1,x[1]-.2)*w; l=r.uniform(.15,.5)*w; q=wd*r.uniform(.5,1.6); C.d.polygon([(v*C.k,u*C.k) for v,u in((a,y),(a+l*.7,y-q),(min(a+l,x[1]*w),y),(a+l*.7,y+q))],fill=fill)
    return('fn',f)
def stars(P,z=150):
    """more shots than one"""
    def f(C,w,h,PT):
        for i,(x,y) in enumerate(P): C.burst((x*w,y*h),z*.42,z*1.25,11,3+i,Wh,K,7,core=R)
    return('fn',f)
L={
'0a':[],
'1a':[cap((.05,.06),'I WAS WAITING FOR A SUSPECT THAT\nKEPT GIVING ME THE SLIP.',size=60)],
'1b':[cap((.42,.84),"THIS TIME I'D BE READY.",size=60)],
'2a':[fx((.24,.20),'CRASH!',230,rot=-7),SH((.80,.16),'WOO!','f',80)],
'2b':[],
'2c':[flash(140,stop=(.795,.655)),TICK((.795,.655),30,95,12),fx((.575,.235),'BANG!',200,rot=-5)],
'3a':[SAY((.5,.075),"NO ONE'S EVER ASKED\nWHERE THIS HOLE GOES BEFORE.",'s',64,tail=.42),SAY((.22,.27),"BUT NOW\nI'M ASKING.",'s',68,tail=.3)],
'4a':[jp((.10,.40),'カン カン',110)],
'4b':[SAY((.30,.10),'WHERE ARE THEY GOING?','s',62)],
'5a':[jp((.92,.40),'シーン',100,jit=.02)],
'5b':[SAY((.19,.20),'OH, YOU JUST WALK\nTHROUGH IT.','s',47)],
'5c':[],
'6a':[cap((.09,.065),"EVERYONE JUST STANDING AROUND QUIETLY IN A ROOM.\nTHERE'S NOTHING MORE SUSPICIOUS THAN QUIET.",size=56)],
'7a':[cap((.05,.06),'AND THERE — DARKNESS.',size=62),cap((.42,.70),'THE PERFECT PLACE\nFOR CRIME TO HIDE.',size=60)],
'7b':[SH((.66,.16),'ANY CRIME\nIN THERE?','s',66),b((.70,.68),'...NO.',(.97,.62),size=78,tail=.5)],
'7c':[cap((.56,.10),"THOUGHT I'D CHECK.",size=60),cap((.56,.80),'THE TRAIL RUNS COLD.',size=60)],
'8a':[jp((.13,.50),'ゴゴゴ',150)],
'8b':[rush(3,40,.34,.85,K,6,(.30,1.)),fx((.60,.14),'WHOOOOSH!',240,rot=-5)],
'8c':[fx((.88,.50),'DING.',110,rot=4,fill=Wh),b((.62,.20),'MIND THE GAP.',(.60,-.02),size=60,kind='phone',tail=.3)],
'9a':[],
'9b':[SAY((.74,.14),'I WONDER\nWHAT IT DID.','s',62)],
'10a':[cap((.44,.065),'THE SAME FIVE PASSENGERS\nWHO WERE STANDING OUTSIDE.',size=62),cap((.42,.91),'SUSPICIOUS.',size=70)],
'11a':[cap((.05,.06),"BUT NOW IS NOT THE TIME FOR SUSPICIONS.",size=54),cap((.42,.86),"IT'S THE TIME TO FIND CRIME.",size=54)],
'11b':[SAY((.20,.15),"IT'S TOO DARK.",'s',68)],
'12a':[SAY((.40,.10),"I CAN'T SEE\nANYTHING.",'s',84,tail=.55)],
'13a':[sub((.60,.10),'(BEHIND YOU.)',58)],
'13b':[SAY((.585,.12),'SHH.','s',64),jp((.11,.62),'ベチャ',110)],
'13c':[jp((.93,.72),'バサッ',110)],
'14a':[sub((.19,.50),'(BUT THEY WERE\nDOING CRIME.)',54)],
'14b':[SAY((.56,.105),'I KNOW PASTRAMI IS GOOD.\nTHANK YOU FOR ALL THE FREE PASTRAMI,','s',50),b((.62,.88),"BUT IF YOU KEEP LITTERING\nI'LL HAVE TO GIVE YOU A CITATION.",(.27,.68),size=50,tail=.75)],
'14c':[SAY((.82,.22),'NOW BACK TO\nLOOKING FOR CRIME.','s',56)],
'15a':[b((.69,.085),'FIRST WE CUT\nTHE DECK.',(.42,.33),size=76,tail=.5),SAY((.26,.90),"OH MY GOODNESS.\nIT'S SO DARK.",'s',66,tail=.4),jp((.90,.26),'シャキン',110)],
'16a':[b((.38,.13),'THEN WE TAKE YOUR WALLET.',(.26,.40),size=62,tail=.5),jp((.86,.13),'ニュル',110,vert=False)],
'16b':[SH((.42,.10),'HEY, THEY STOLE\nMY WALLET!','g',50,tail=.3)],
'17a':[SAY((.27,.11),'SHH. INTERRUPTING--','s',60),SAY((.80,.13),'BUT THEY--','g',60)],
'17b':[SAY((.72,.82),'INTERRUPTING ME FEELS LIKE\nIT SHOULD BE A CRIME.','s',58)],
'18a':[SAY((.23,.84),'OH MY GOODNESS.','s',66),sweat([(.30,.34,1.1),(.80,.36,1.)])],
'18b':[cap((.60,.84),'THEN I SAW HIM.',size=64)],
'19a':[cap((.03,.05),'THE TRENCH COAT.\nHAT DOWN LOW.',size=58),cap((.73,.46),'SHIFTY EYES.',size=58)],
'19b':[cap((.50,.12),'I KNEW THAT FACE.',size=58),cap((.40,.85),"I'D EVEN SHOT IT BEFORE.",size=56)],
'20a':[SAY((.22,.86),'NOBODY MOVE.','s',64),b((.78,.86),'NOBODY MOVE.','rm',size=58,kind='mirror',tail=.4)],
'20b':[jp((.94,.36),'シーン',110,jit=.02)],
'20c':[SAY((.72,.16),"YOU'RE GOOD.",'s',66),SAY((.72,.80),'BUT NOT GOOD ENOUGH.','s',60)],
'21a':[flash(210,0),stars([(.20,.30),(.86,.36),(.26,.78)],130),fx((.33,.095),'BANG!',330,rot=-8),fx((.72,.17),'BANG!',300,rot=6),fx((.27,.90),'BANG!',330,rot=5),fx((.74,.82),'BANG!',370,rot=-6)],
'22a':[],
'22b':[b((.60,.12),'DID ANYONE SEE WHERE HE WENT?',(.27,.30),size=62,tail=.7)],
'23a':[SAY((.13,.22),'NO.','n',56),SAY((.30,.17),'NO.','w',56),SAY((.47,.22),'NO.','j',56),SAY((.87,.20),'NO.','g',56),sub((.655,.90),'(NO.)',56)],
'23b':[SAY((.25,.86),'ME NEITHER.\nMY EYES WERE SHUT.','s',62)],
'24a':[],
'24b':[rush(7,34,.25,.95,Wh,4),fx((.74,.16),'VRRRRR',150,rot=-4,fill=Wh,halo=None)],
'24c':[SH((.79,.16),"HEY, THAT'S\nNOT ALLOWED.",'s',46)],
'25a':[rush(9,26,.70,.95,Wh,5)],
'26a':[SAY((.79,.84),"HE'S STILL GOING\nPRETTY FAST.",'s',62)],
'26b':[rush(4,22,.72,.95,Wh,5)],
'27a':[b((.50,.10),"WELL, HE'S GOT ME THERE.",(.62,.36),size=58,tail=.5)],
'27b':[SAY((.74,.13),'TICKET, PLEASE.','i',66)],
'28a':[SAY((.60,.14),"I DON'T HAVE A TICKET.",'s',60)],
'28b':[SAY((.78,.13),"THAT'S A CRIME, SIR.",'i',60)],
'28c':[SAY((.66,.16),'BUT THE SIGN SAID\nNO CRIMES ARE POSSIBLE.','s',56)],
'29a':[SAY((.22,.66),"THAT'S ONLY IN\nTHE GO-KART LANE.",'i',60)],
'29b':[SAY((.80,.80),'UH OH.','s',76)],
'30a':[flash(170,stop=(.66,.495)),fx((.50,.166),'BANG!',560,rot=-5)],
'31a':[SAY((.27,.24),'SIR?','i',76),jp((.92,.40),'ズルズル',120)],
'31b':[SAY((.54,.10),"INTERRUPTING ME WHILE I'M\nON THE CASE IS NOW A CRIME.",'s',56)],
'32a':[jp((.10,.78),'ハァ',120)],
'32b':[sub((.50,.92),"(SORRY YOU'RE HAVING A BAD DAY.)",56)],
'33a':[sub((.5,.90),'(HERE. HAVE SOMETHING\nTO CHEER YOU UP.)',70)],
'34a':[],
'34b':[SAY((.27,.17),'DO YOU HAVE A DISTRIBUTION\nLICENSE FOR THAT?','s',52)],
'34c':[sub((.16,.50),'(WHAT?)',64),fx((.84,.34),'!',200,rot=9,fill=Wh)],
'35a':[fx((.50,.26),'BANG!',640,rot=-6)]}
def title(C):
    C.sfx(at(1000,2430),'TUNNEL VISION',330,rot=-3,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2730),'A SHRIMP DETECTIVE MYSTERY','talk',64,Wh,stroke=11,sfill=K)
def cover(C):
    eyes([(.80,.405,1.0,(-1,.1)),(.925,.465,.8,(-1,-.2)),(.79,.495,.65,(-1,-.4)),(.61,.375,.7,(-1,.2)),(.105,.41,.6,(1,0))])(C)
    C.sfx(at(1000,330),'TUNNEL VISION',330,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,600),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 15',size=74,dark=True)
FX={'03':[title],'00':[cover]}
