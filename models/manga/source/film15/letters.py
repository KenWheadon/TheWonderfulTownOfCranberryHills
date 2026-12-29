"""TUNNEL VISION, chapter 15: every word, sound and impact line, panel by panel. s Shrimp Detective, c the Cyclops (what he means is a subtitle in brackets), o officer, i inspector, w bread man, b0 burglar, z Snail, f Mr. Finley, rm the reflection."""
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
L={
'0a':[],
'1a':[cap((.09,.075),"THERE'S ONE PLACE IN THIS TOWN\nI DON'T GO.",size=64)],
'2a':[],
'3a':[cap((.05,.08),'LITERALLY THIS MORNING.',size=56),SAY((.70,.86),'THE TUNNELS ARE\nFULL OF CRIME.','o',60,tail=.75)],
'3b':[SAY((.74,.20),'HOW FULL?','s',66)],
'3c':[SAY((.25,.24),'FULL.','o',76)],
'4a':[cap((.05,.05),'BUT SOMEBODY HAD TO GET TO THE BOTTOM OF THIS TOWN.',size=52),cap((.36,.87),'AND THE SUBWAY GOES DOWN.',size=56)],
'4b':[cap((.05,.08),"I WASN'T SCARED.",size=62),sweat([(.33,.36,1.2),(.69,.30,1.),(.72,.52,1.4)]),jp((.90,.46),'ガクガク',120)],
'5a':[SAY((.17,.16),'STAY LOW.','s',68)],
'5b':[cap((.05,.08),'IN A PLACE LIKE THAT, YOU STAY LOW.',size=54),jp((.90,.50),'ソロリ',130)],
'6a':[cap((.05,.05),'EVERYBODY WAS ACTING NORMAL.',size=60)],
'6b':[cap((.38,.84),"THAT'S HOW THEY GET YOU.",size=60),sweat([(.30,.32,1.1),(.70,.28,1.)])],
'7a':[SH((.40,.14),'ANY CRIME\nIN THERE?','s',98),fx((.84,.36),'THERE?',150,rot=-5,fill=Wh),fx((.89,.46),'THERE?',95,rot=4,fill=Wh)],
'8a':[jp((.86,.44),'シーン',140,jit=.02)],
'8b':[b((.42,.30),'...NO.',(.66,.62),size=70,tail=.5)],
'8c':[SAY((.26,.24),"HE'S LYING.",'s',68)],
'9a':[rush(3,46,.30,.80,K,7),fx((.60,.12),'WHOOOOSH!',330,rot=-6)],
'9b':[fx((.70,.12),'DING.',130,rot=4,fill=Wh),b((.30,.15),'MIND THE GAP.',(.62,.02),size=62,kind='phone',tail=.3)],
'10a':[SAY((.66,.12),'WHY? WHAT DID IT DO?','s',68)],
'10b':[jp((.90,.44),'シーン',130,jit=.02)],
'11a':[cap((.09,.075),'FIVE PASSENGERS. NO CRIME.',size=64),cap((.52,.91),'SUSPICIOUS.',size=70)],
'12a':[cap((.05,.06),'THEN WE WENT IN. I LOOKED FOR CRIME.',size=56)],
'12b':[SAY((.27,.17),"IT'S TOO DARK.",'s',68)],
'13a':[SAY((.76,.27),'EVENING.','b0',74)],
'14a':[SAY((.62,.12),'DID YOU SEE THAT?','s',64)],
'14b':[sub((.5,.87),'(SEE WHAT?)',62)],
'14c':[SAY((.27,.24),'EXACTLY.','s',72)],
'15a':[cap((.09,.075),'IT WAS ALSO TOO FAST.',size=68)],
'16a':[SAY((.68,.10),'DID SOMETHING GO BY?','s',60),SAY((.80,.86),'MY BREAD.','w',66)],
'16b':[SAY((.74,.22),'BESIDES THAT.','s',72)],
'17a':[cap((.09,.075),'THEN ONE CAME BY THAT WAS FASTER\nTHAN ALL THE OTHERS.',size=60),SAY((.60,.66),'GO. GO. GO.','z',78,tail=.8)],
'18a':[SH((.64,.17),'WHAT WAS THAT?!','s',68)],
'18b':[sub((.5,.87),'(WHAT WAS WHAT?)',60)],
'18c':[SAY((.27,.24),"HE'S QUICK.",'s',70)],
'19a':[cap((.62,.82),'THEN I SAW HIM.',size=62)],
'19b':[cap((.03,.80),'TRENCH COAT. HAT DOWN LOW.',size=56),cap((.62,.85),'SHIFTY EYES.',size=56)],
'19c':[cap((.05,.07),"I KNEW THAT FACE.",size=56),cap((.40,.85),"I'D SHOT IT BEFORE.",size=56)],
'20a':[SAY((.22,.86),'NOBODY MOVE.','s',64),b((.78,.86),'NOBODY MOVE.','rm',size=58,kind='mirror',tail=.4)],
'20b':[jp((.94,.36),'シーン',110,jit=.02)],
'20c':[SAY((.72,.20),"HE'S GOOD.",'s',72)],
'22a':[flash(230,0),fx((.50,.115),'BANG!',620,rot=-5)],
'23a':[SAY((.60,.11),'DID ANYBODY SEE ANYTHING?','s',60)],
'23b':[SAY((.13,.15),'NO.','n',56),SAY((.60,.13),'NO.','b0',56),SAY((.79,.17),'NO.','l',56),SAY((.93,.12),'NO.','g',56),sub((.33,.80),'(NO.)',54)],
'23c':[SAY((.70,.82),'ME NEITHER. I HAD\nMY EYES SHUT.','s',60)],
'24a':[TICK((.52,.5),150,260)],
'24b':[SAY((.70,.16),'GOT HIM, THOUGH.','s',66)],
'24c':[SAY((.78,.20),"NOW I'LL SEE\nEVERYTHING.",'s',56)],
'25a':[fx((.28,.17),'FWUMP!',220,rot=-6,fill=Wh),SAY((.70,.87),"WHO'S THERE?",'s',66)],
'25b':[jp((.92,.62),'ゴオオオ',150)],
'26a':[SH((.79,.095),"I'M LATE!",'f',84),SAY((.80,.435),'IT GOT WARM.','s',66,tail=.8)],
'27a':[SAY((.28,.15),'DID I MISS\nANYTHING?','s',64)],
'27b':[sub((.5,.87),"(I COULDN'T SAY.)",60)],
'28a':[cap((.05,.07),'CRIME COULD BE ANYWHERE DOWN HERE.',size=54)],
'28b':[SAY((.70,.18),'I LOOK RIGHT AT IT,\nAND I DON\'T SEE IT.','s',56)],
'28c':[SAY((.64,.15),"I'VE GONE BLIND TO IT.",'s',62,tail=.8)],
'29a':[sub((.5,.90),'(YOU GET USED TO IT.)',74)],
'30a':[SAY((.40,.12),'IT KEEPS GOING.','s',66)],
'30b':[SAY((.30,.13),'HAVE A NICE EVENING.','s',62)],
'31a':[SAY((.62,.12),'END OF THE LINE.','i',62)],
'31b':[SAY((.27,.14),'WHERE DOES IT GO?','s',56),SAY((.60,.86),'DOWN.','i',60)],
'31c':[SAY((.73,.22),'HOW FAR DOWN?','s',64)],
'32a':[SAY((.27,.20),"NOBODY'S EVER\nSTAYED ON.",'i',66)],
'32b':[SAY((.62,.12),"THEN I'M STAYING ON.",'s',72)],
'33a':[SAY((.66,.12),'TICKET, PLEASE.','i',64)],
'33b':[SAY((.20,.17),'WHAT TICKET?','s',62)],
'33c':[SAY((.30,.82),'RIDING WITHOUT ONE\nIS A CRIME.','i',60)],
'34a':[SAY((.58,.90),'A CRIME?','s',110)],
'35a':[cap((.05,.06),'LITERALLY THREE STOPS AGO.',size=56)],
'35b':[SAY((.24,.84),'IT WAS HIM.','s',72)],
'36a':[SH((.24,.85),"YOU'RE UNDER\nARREST.",'s',62),b((.76,.86),"YOU'RE UNDER\nARREST.",'rm',size=54,kind='mirror',tail=.4)],
'36b':[fx((.24,.22),'CLICK.',190,rot=-7,fill=Wh),fx((.77,.27),'CLICK.',190,rot=6,fill=Wh)],
'37a':[SAY((.81,.325),"SIR, IT'S ONE COIN.",'i',56,tail=.7),SAY((.36,.91),'HE CAN TELL THAT\nTO THE JUDGE.','s',84,tail=.35)]}
def title(C):
    C.caption(at(170,250),'THE SUBWAY.',size=70); C.sfx(at(1000,2430),'TUNNEL VISION',330,rot=-3,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2730),'A SHRIMP DETECTIVE MYSTERY','talk',64,Wh,stroke=11,sfill=K)
def cover(C):
    eyes([(.80,.405,1.0,(-1,.1)),(.925,.465,.8,(-1,-.2)),(.79,.495,.65,(-1,-.4)),(.61,.375,.7,(-1,.2)),(.105,.41,.6,(1,0))])(C)
    C.sfx(at(1000,330),'TUNNEL VISION',330,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,600),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 15',size=74,dark=True)
def dark(C):
    """the light is out: eyes and voices"""
    eyes([(.30,.33,1.35,(.2,.1)),(.86,.165,.85,(-1,.3)),(.86,.43,.8,(-1,0)),(.55,.50,.95,(1,.4)),(.17,.60,.8,(1,0)),(.80,.70,1.,(-.6,.8)),(.42,.77,.75,(1,-.2)),(.63,.62,.7,(-1,.2))])(C)
    C.sfx((1070,250),'CLICK.',230,rot=-4,fill=Wh,edge=K,halo=None); B=lambda x,y,t,tip,s:C.bubble((x*PWH[0],y*PWH[1]),t,tip=(tip[0]*PWH[0],tip[1]*PWH[1]),size=s,tail=.45)
    B(.33,.225,'WHO TURNED OFF THE LIGHTS?',(.30,.32),62); B(.78,.335,'IS THIS YOURS?',(.85,.42),58); B(.40,.435,'NOT ANYMORE.',(.53,.49),58); B(.24,.525,'EXCUSE ME.',(.18,.59),56); B(.72,.80,'GOT IT.',(.79,.72),56); B(.30,.86,'SORRY.',(.41,.79),56)
    C.sfx((1640,1620),'ZIIIP.',150,rot=-7,fill=Wh,edge=K,halo=None); C.sfx((560,2130),'SQUEAK.',130,rot=5,fill=Wh,edge=K,halo=None); C.sfx((1260,2790),'CLONK.',170,rot=-4,fill=Wh,edge=K,halo=None)
FX={'02':[title],'00':[cover],'21':[dark]}
