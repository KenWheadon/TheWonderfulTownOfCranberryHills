"""TUNNEL VISION, chapter 15: every word, sound and impact line, panel by panel. s Shrimp Detective, c the Cyclops (what he means is a subtitle in brackets), o officer, i inspector, w bread man, g the pig, f Mr. Finley, rm the reflection."""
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
def grin(at,r):
    """his smile, from ear to ear: a crescent with teeth. r: half its width, as a part of the panel's"""
    def f(C,w,h,PT):
        x,y=at[0]*w,at[1]*h; k=r*w; q=[i/24*2-1 for i in range(25)]; up=[(x+k*t,y+k*.34*(1-t*t)) for t in q]; lo=[(x+k*t,y+k*.80*(1-t*t)**.8) for t in q]; S=lambda P:[(a*C.k,b_*C.k) for a,b_ in P]
        C.d.polygon(S(up+lo[::-1]),fill=Wh); C.d.line(S(up+lo[::-1]+up[:2]),fill=K,width=int(11*C.k),joint='curve')
        for i in(5,9,12,15,19): C.d.line(S((up[i],lo[i])),fill=K,width=int(5*C.k))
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
'1b':[cap((.36,.84),"BUT THIS TIME I'LL BE READY.",size=60)],
'2a':[fx((.46,.50),'BAM!',240,rot=-7)],
'2b':[flash(150),fx((.50,.14),'BANG!',260,rot=-5)],
'3a':[SAY((.5,.075),"NO ONE'S EVER ASKED\nWHERE THIS HOLE GOES BEFORE.",'s',64,tail=.42),SAY((.30,.36),'BUT STARTING\nNOW, I AM.','s',68,tail=.25)],
'4a':[jp((.10,.40),'カン カン',110)],
'4b':[SAY((.30,.10),'WHERE ARE THEY GOING?','s',62)],
'5a':[jp((.92,.40),'シーン',100,jit=.02)],
'5b':[SAY((.30,.13),'OH, YOU JUST WALK\nTHROUGH IT.','s',58)],
'5c':[],
'6a':[cap((.09,.075),'EVERYONE JUST STANDING AROUND\nIN A ROOM BEING QUIET.',size=62),cap((.24,.885),'EVERYONE BEING QUIET THE MOMENT I WALK IN\nSOUNDS LIKE A CRIME WAS TAKING PLACE.',size=56)],
'7a':[cap((.05,.06),'AND THERE. DARKNESS.',size=62),cap((.42,.80),'THE PERFECT PLACE\nFOR CRIME TO HIDE.',size=60)],
'7b':[SH((.27,.17),'ANY CRIME\nIN HERE?','s',84),fx((.83,.24),'HERE?',130,rot=-5,fill=Wh),fx((.88,.38),'HERE?',85,rot=4,fill=Wh)],
'8a':[b((.42,.42),'...NO.',(.66,.72),size=80,tail=.5),jp((.88,.44),'シーン',120,jit=.02)],
'8b':[SAY((.25,.17),"OH GOOD.\nTHOUGHT I'D CHECK.",'s',62),cap((.56,.87),'THE TRAIL RUNS COLD.',size=60)],
'9a':[rush(3,40,.34,.85,K,6,(.30,1.)),fx((.60,.14),'WHOOOOSH!',270,rot=-5)],
'9b':[fx((.80,.14),'DING.',120,rot=4,fill=Wh),b((.30,.17),'MIND THE GAP.',(.62,.02),size=60,kind='phone',tail=.3)],
'9c':[SAY((.76,.17),'I WONDER\nWHAT IT DID.','s',62)],
'10a':[cap((.09,.075),'THE SAME FIVE PASSENGERS\nWHO WERE STANDING OUTSIDE.',size=62),cap((.52,.91),'SUSPICIOUS.',size=70)],
'11a':[cap((.05,.06),"BUT NOW IS NOT THE TIME FOR SUSPICIONS.",size=54),cap((.42,.86),"IT'S THE TIME TO FIND CRIME.",size=54)],
'11b':[SAY((.20,.15),"IT'S TOO DARK.",'s',68)],
'12a':[SAY((.36,.10),"I CAN'T SEE\nANYTHING.",'s',84,tail=.55)],
'13a':[jp((.92,.60),'ベチャ',120)],
'13b':[SAY((.47,.12),'SHH.','s',90)],
'14a':[SAY((.52,.13),'BUT THEY WERE DOING CRIME.','s',58)],
'14b':[SAY((.62,.115),'I KNOW PASTRAMI IS GOOD.\nTHANK YOU FOR ALL THE FREE PASTRAMI,','s',50),b((.62,.87),"BUT IF YOU KEEP LITTERING\nI'LL HAVE TO GIVE YOU A CITATION.",(.27,.68),size=50,tail=.75)],
'14c':[SAY((.27,.82),'NOW BACK TO\nLOOKING FOR CRIME.','s',56)],
'15a':[SAY((.44,.085),"OH MY GOODNESS.\nIT'S SO DARK.",'s',78,tail=.55),jp((.90,.33),'シャキン',150)],
'16a':[jp((.92,.70),'ニュル',130)],
'16b':[SH((.53,.86),'HEY, THEY STOLE\nMY WALLET!','g',62,tail=.55)],
'17a':[SAY((.28,.11),'SHH. INTERRUPTING--','s',60),SAY((.80,.24),'BUT THEY--','g',60)],
'17b':[SAY((.72,.82),'INTERRUPTING ME FEELS LIKE\nIT SHOULD BE A CRIME.','s',58)],
'18a':[SAY((.50,.085),'I WISH THERE WAS SOME WAY\nFOR ME TO SEE ALL THE CRIME',"s",62,tail=.5),b((.50,.90),'I KNOW IS HAPPENING\nIN THE DARKNESS.',(.47,.62),size=66,tail=.4)],
'19a':[SAY((.23,.84),'OH MY GOODNESS.','s',66),sweat([(.30,.34,1.1),(.80,.36,1.)])],
'19b':[cap((.60,.84),'THEN I SAW HIM.',size=64)],
'20a':[cap((.03,.05),'THE TRENCH COAT.\nHAT DOWN LOW.',size=58),cap((.73,.46),'SHIFTY EYES.',size=58)],
'20b':[cap((.05,.07),'I KNEW THAT FACE.',size=58),cap((.40,.85),"I'D EVEN SHOT IT BEFORE.",size=56)],
'21a':[SAY((.22,.86),'NOBODY MOVE.','s',64),b((.78,.86),'NOBODY MOVE.','rm',size=58,kind='mirror',tail=.4)],
'21b':[jp((.94,.36),'シーン',110,jit=.02)],
'21c':[SAY((.72,.16),"YOU'RE GOOD.",'s',66),SAY((.72,.80),'BUT NOT GOOD ENOUGH.','s',60)],
'22a':[flash(210,0),stars([(.17,.30),(.80,.37),(.26,.74)],130),fx((.33,.095),'BANG!',330,rot=-8),fx((.72,.17),'BANG!',300,rot=6),fx((.27,.90),'BANG!',330,rot=5),fx((.74,.80),'BANG!',370,rot=-6)],
'23a':[TICK((.60,.5),190,300)],
'23b':[b((.52,.115),'DID ANYONE SEE WHERE HE WENT?',(.27,.30),size=62,tail=.7)],
'24a':[SAY((.12,.14),'NO.','n',56),SAY((.31,.11),'NO.','w',56),SAY((.485,.16),'NO.','l',56),SAY((.90,.12),'NO.','g',56),sub((.665,.80),'(NO.)',56)],
'24b':[SAY((.29,.85),'ME NEITHER.\nMY EYES WERE SHUT.','s',62)],
'25a':[],
'25b':[rush(7,34,.25,.95,Wh,4),fx((.76,.22),'VRRRRR',150,rot=-4,fill=Wh,halo=None)],
'25c':[SH((.24,.20),"HEY! YOU'RE UN--",'s',66)],
'26a':[rush(9,26,.70,.95,Wh,5)],
'27a':[SAY((.78,.80),"HE'S STILL GOING\nPRETTY FAST.",'s',62)],
'27b':[rush(4,22,.72,.95,Wh,5)],
'28a':[b((.36,.10),"WELL, HE'S GOT ME THERE.",(.62,.36),size=58,tail=.5)],
'28b':[SAY((.70,.12),'TICKET, PLEASE.','i',66)],
'29a':[SAY((.52,.12),'BUT THE SIGN SAID\nNO CRIMES POSSIBLE.','s',56)],
'29b':[SAY((.27,.80),"THAT'S ONLY IN\nTHE GO-KART LANE.",'i',60)],
'29c':[SAY((.80,.76),'OH NO.','s',74)],
'30a':[flash(170),fx((.50,.166),'BANG!',560,rot=-5)],
'31a':[SAY((.27,.24),'SIR?','i',76),jp((.92,.40),'ズルズル',120)],
'31b':[SAY((.50,.105),"INTERRUPTING ME WHILE I'M\nON THE CASE IS NOW A CRIME.",'s',56)],
'32a':[jp((.13,.78),'ハァ',120)],
'32b':[sub((.32,.92),"(SORRY YOU'RE HAVING A BAD DAY.)",58)],
'33a':[sub((.5,.875),'(HERE. HAVE SOMETHING\nTO CHEER YOU UP.)',70)],
'34a':[grin((.50,.645),.115)],
'34b':[b((.24,.20),'DO YOU HAVE A\nDISTRIBUTION LICENSE\nFOR THAT?',(.10,-.05),size=50,tail=.4)],
'34c':[fx((.80,.34),'!',230,rot=9,fill=Wh)],
'35a':[fx((.50,.26),'BANG!',640,rot=-6)]}
def title(C):
    C.sfx(at(1000,2430),'TUNNEL VISION',330,rot=-3,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2730),'A SHRIMP DETECTIVE MYSTERY','talk',64,Wh,stroke=11,sfill=K)
def cover(C):
    eyes([(.80,.405,1.0,(-1,.1)),(.925,.465,.8,(-1,-.2)),(.79,.495,.65,(-1,-.4)),(.61,.375,.7,(-1,.2)),(.105,.41,.6,(1,0))])(C)
    C.sfx(at(1000,330),'TUNNEL VISION',330,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,600),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 15',size=74,dark=True)
FX={'03':[title],'00':[cover]}
