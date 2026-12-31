"""TUNNEL VISION, chapter 15: every word, sound and impact line, panel by panel. s Shrimp Detective, c the Cyclops (what he means is a subtitle in brackets), o officer, i inspector, w bread man, g the pig, b0 burglar, f Mr. Finley, rm the reflection."""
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
'1a':[cap((.09,.075),'I WAS WAITING FOR A SUSPECT.',size=64),cap((.30,.865),'HE KEPT GETTING AWAY FROM ME.\nHE KEPT GIVING ME THE SLIP.',size=60)],
'2a':[fx((.24,.60),'BAM!',300,rot=-7)],
'2b':[rush(5,16,.55,.85,K,5,(.45,1.)),fx((.80,.20),'VROOOM!',170,rot=5)],
'3a':[flash(150),fx((.50,.14),'BANG!',260,rot=-5)],
'3b':[cap((.36,.84),'THERE WAS NO MANHOLE COVER.',size=58),jp((.90,.36),'シーン',120,jit=.02)],
'4a':[SAY((.5,.075),"NO ONE'S EVER ASKED\nWHERE THIS HOLE GOES BEFORE.",'s',64,tail=.8),SAY((.60,.655),'BUT STARTING NOW, I AM.','s',68,tail=.6)],
'5a':[jp((.13,.42),'カン カン',100)],
'5b':[],
'6a':[jp((.93,.72),'ソロリ',120)],
'6b':[],
'7a':[cap((.05,.05),'EVERYONE IS ACTING NORMAL.',size=60)],
'7b':[cap((.38,.84),"THAT'S HOW THEY GET YOU.",size=60),sweat([(.30,.32,1.1),(.70,.28,1.)])],
'8a':[SH((.40,.14),'ANY CRIME\nIN THERE?','s',98),fx((.84,.36),'THERE?',150,rot=-5,fill=Wh),fx((.89,.46),'THERE?',95,rot=4,fill=Wh)],
'9a':[b((.42,.40),'...NO.',(.66,.72),size=74,tail=.5),jp((.88,.44),'シーン',120,jit=.02)],
'9b':[SAY((.26,.24),"HE'S LYING.",'s',68)],
'9c':[cap((.60,.84),'THE TRAIL RUNS COLD.',size=60)],
'10a':[rush(3,46,.30,.80,K,7),fx((.60,.12),'WHOOOOSH!',330,rot=-6)],
'10b':[fx((.78,.12),'DING.',130,rot=4,fill=Wh),b((.30,.15),'MIND THE GAP.',(.62,.02),size=62,kind='phone',tail=.3)],
'11a':[SAY((.66,.12),'WHY? WHAT DID IT DO?','s',68)],
'11b':[jp((.90,.44),'シーン',130,jit=.02)],
'12a':[cap((.09,.075),'FIVE PASSENGERS. THE SAME FIVE\nWHO WERE STANDING OUTSIDE.',size=62),cap((.52,.91),'SUSPICIOUS.',size=70)],
'13a':[cap((.05,.06),'I LOOKED FOR CRIME.',size=60)],
'13b':[SAY((.20,.15),"IT'S TOO DARK.",'s',68)],
'14a':[SAY((.36,.10),'NOTHING.','s',84,tail=.55)],
'15a':[sub((.40,.885),'(BEHIND YOU.)',62)],
'15b':[SAY((.74,.13),'SHH.','s',90)],
'16a':[sub((.5,.87),'(THEY WERE DOING CRIME.)',60)],
'16b':[SAY((.60,.09),'PASTRAMI IS GOOD.','s',60),b((.68,.865),"BUT KEEP LITTERING, AND I'LL HAVE\nTO GIVE YOU A CITATION.",(.36,.62),size=56,tail=.8)],
'17a':[SAY((.44,.085),"OH MY GOODNESS.\nIT'S SO DARK.",'s',78,tail=.55)],
'18a':[jp((.92,.70),'スッ',150)],
'18b':[SH((.53,.86),'HEY, MY WALLET!','g',72,tail=.55)],
'19a':[SAY((.52,.12),'HEY. INTERRUPTING ME\nFEELS LIKE A CRIME.','s',58)],
'19b':[SAY((.76,.20),'FEELS LIKE IT SHOULD\nBE A CRIME.','s',58)],
'19c':[SAY((.80,.74),'UH...','g',76)],
'20a':[SAY((.50,.085),'I JUST WISH THERE WAS SOME WAY\nFOR ME TO SEE ALL THE CRIME',"s",60,tail=.5),b((.50,.90),'I KNOW IS HAPPENING\nIN THE DARKNESS.',(.47,.62),size=66,tail=.4)],
'21a':[rush(3,20,.25,.62,Wh,5,(.25,1.)),fx((.70,.80),'FWOOOSH!',220,rot=-5)],
'21b':[SAY((.23,.84),'OH MY GOODNESS.','s',66),sweat([(.30,.34,1.1),(.80,.36,1.)])],
'22a':[cap((.62,.82),'THEN I SAW HIM.',size=62)],
'22b':[cap((.03,.68),'THE TRENCH COAT.\nHAT DOWN LOW.',size=54),cap((.66,.84),'SHIFTY EYES.',size=56)],
'22c':[cap((.05,.07),'I KNEW THAT FACE.',size=56),cap((.40,.85),"I'D EVEN SHOT IT BEFORE.",size=54)],
'23a':[SAY((.22,.86),'NOBODY MOVE.','s',64),b((.78,.86),'NOBODY MOVE.','rm',size=58,kind='mirror',tail=.4)],
'23b':[jp((.94,.36),'シーン',110,jit=.02)],
'23c':[SAY((.72,.16),"HE'S GOOD...",'s',66),SAY((.72,.80),'BUT NOT GOOD ENOUGH.','s',60)],
'24a':[flash(210,0),stars([(.17,.30),(.80,.37),(.26,.74)],130),fx((.33,.095),'BANG!',330,rot=-8),fx((.72,.17),'BANG!',300,rot=6),fx((.27,.90),'BANG!',330,rot=5),fx((.74,.80),'BANG!',370,rot=-6)],
'25a':[TICK((.60,.5),190,300)],
'25b':[b((.52,.115),'DID ANYONE SEE WHERE HE WENT?',(.27,.30),size=62,tail=.7)],
'26a':[SAY((.12,.14),'NO.','n',56),SAY((.31,.11),'NO.','w',56),SAY((.485,.16),'NO.','l',56),SAY((.90,.12),'NO.','g',56),sub((.665,.80),'(NO.)',56)],
'26b':[SAY((.29,.85),'ME NEITHER. I HAD\nMY EYES SHUT.','s',62)],
'27a':[],
'27b':[rush(7,34,.25,.95,Wh,4),fx((.76,.22),'VRRRRR',150,rot=-4,fill=Wh,halo=None)],
'27c':[SH((.24,.20),"HEY! YOU'RE UN--",'s',66)],
'28a':[rush(9,26,.70,.95,Wh,5)],
'29a':[SAY((.78,.80),"HE'S STILL GOING\nPRETTY FAST.",'s',62)],
'29b':[rush(4,22,.72,.95,Wh,5)],
'30a':[SAY((.76,.86),"WELL, HE'S GOT ME THERE.",'s',58)],
'30b':[SAY((.70,.12),'TICKET, PLEASE.','i',66)],
'31a':[SAY((.40,.12),'THE SIGN SAYS NO CRIMES POSSIBLE.','s',54)],
'31b':[SAY((.27,.80),"BUT YOU'RE NOT IN\nTHE GO-KART LANE.",'i',60)],
'31c':[jp((.93,.42),'シーン',120,jit=.02)],
'32a':[flash(170),fx((.50,.166),'BANG!',560,rot=-5)],
'33a':[jp((.92,.40),'ズルズル',120)],
'33b':[SAY((.50,.105),"INTERRUPTING ME WHILE I'M\nON THE CASE IS A CRIME.",'s',58)],
'34a':[jp((.13,.78),'ハァ',120)],
'34b':[sub((.62,.87),'(HERE.)',66)],
'35a':[sub((.5,.875),'(HAVE SOMETHING TO EAT\nTO CHEER YOU UP.)',70)],
'36a':[SAY((.54,.895),'DO YOU HAVE A\nFOOD DISTRIBUTION LICENSE?','s',84,tail=.45)],
'37a':[fx((.50,.26),'BANG!',640,rot=-6)]}
def title(C):
    C.sfx(at(1000,2430),'TUNNEL VISION',330,rot=-3,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2730),'A SHRIMP DETECTIVE MYSTERY','talk',64,Wh,stroke=11,sfill=K)
def cover(C):
    eyes([(.80,.405,1.0,(-1,.1)),(.925,.465,.8,(-1,-.2)),(.79,.495,.65,(-1,-.4)),(.61,.375,.7,(-1,.2)),(.105,.41,.6,(1,0))])(C)
    C.sfx(at(1000,330),'TUNNEL VISION',330,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,600),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 15',size=74,dark=True)
FX={'04':[title],'00':[cover]}
