"""HOUSE ARREST, chapter 18: every word, sound and impact line, panel by panel. s Shrimp Detective, w Salandra, c Chief Eel, b and q the burglars, d Deb at the till, u the unicorn"""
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
def DARK(at,t,size=56):
    """the words over one picture of the past: white on black"""
    return('fn',lambda C,w,h,PT:C.caption((at[0]*w,at[1]*h),t,size=size,dark=True))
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
def tears(keys=('eyeL','eyeR'),k=1.,n=5,fall=.30):
    """tears from an eye down to the ground"""
    def f(C,w,h,PT):
        for j,e in enumerate(keys):
            if e not in PT: continue
            x,y=PT[e][:2]
            for i in range(n):
                s=(22+5*i)*k; X=x+(j*2-1)*(10+4*i)*k; Y=y+34*k+fall*h*(i/n)**1.35
                P=[(X+s*math.sin(a)*(1-math.cos(a))*.62,Y-s*1.15*math.cos(a)) for a in[2*math.pi*q/28 for q in range(28)]]; C.d.polygon([(p*C.k,q*C.k) for p,q in P],fill=Wh,outline=K,width=max(2,int(5*C.k)))
    return('fn',f)
def tear(dx,dy,s=60):
    """one tear, under his eye. dx, dy in shares of the panel, from his mouth"""
    def f(C,w,h,PT):
        x,y=PT['s'][:2]; X,Y=x+dx*w,y+dy*h; P=[(X+s*math.sin(a)*(1-math.cos(a))*.62,Y-s*1.15*math.cos(a)) for a in[2*math.pi*q/28 for q in range(28)]]; C.d.polygon([(p*C.k,q*C.k) for p,q in P],fill=Wh,outline=K,width=max(2,int(8*C.k)))
    return('fn',f)
def trail_(a,b,n=5,gap=26):
    """speed lines from a to b, shares of the panel"""
    def f(C,w,h,PT):
        r=random.Random(2); (x,y),(X,Y)=(a[0]*w,a[1]*h),(b[0]*w,b[1]*h)
        for i in range(n): o=(i-(n-1)/2)*gap; u=r.uniform(0,.35); C.d.line([(p*C.k,q*C.k) for p,q in((x+(X-x)*u,y+(Y-y)*u+o),(X,Y+o))],fill=K,width=int(9*C.k))
    return('fn',f)
def THINK(at,t,who,size=56,tip=None): return b(at,t,tip or who,size=size,kind='thought',tail=.6)
def heart(cx,cy,s,wd=22):
    """a heart round the two of them, drawn by hand, and small ones that rise from it"""
    def f(C,w,h,PT):
        def H_(x,y,k,rot=0.): return [((x+k*(16*math.sin(a)**3*math.cos(rot)+(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))*math.sin(rot))/17),(y-k*((13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))*math.cos(rot)-16*math.sin(a)**3*math.sin(rot))/17)) for a in[2*math.pi*i/120 for i in range(121)]]
        q=[(x*C.k,y*C.k) for x,y in H_(cx*w,cy*h,s*w)]
        for c,g in((Wh,wd*2.6),(R,wd)): C.d.line(q+q[:2],fill=c,width=int(g*C.k),joint='curve')
        for x,y,k,r_ in((.19,.20,.030,-.3),(.84,.17,.038,.25),(.90,.27,.020,-.2),(.12,.30,.018,.2)): C.d.polygon([(a*C.k,c*C.k) for a,c in H_(x*w,y*h,k*w,r_)],fill=R)
    return('fn',f)
def bangs(*Q):
    """a volley: one BANG! after the other. (x, y, size, turn)"""
    return[fx((x,y),'BANG!',z,rot=r,seed=i+2) for i,(x,y,z,r) in enumerate(Q)]
def buzz(key='fist'):
    """nothing in the hand: short strokes round where the gun should be"""
    return('fn',lambda C,w,h,PT:C.ticks(PT[key][:2],95,150,14,fill=K,wd=8) if key in PT else None)
def crash(*Q): return('fn',lambda C,w,h,PT:[C.burst(PT[k][:2],z*.45,z*1.2,11,3,Wh,K,7,core=R) for k,z in Q if k in PT])
def lick(C,w,h,PT):
    """a tongue from his mouth to his finger, and it is wet"""
    if 'tip' not in PT: return
    (x,y),(X,Y)=PT['s'][:2],PT['tip'][:2]; Y+=26; D=math.hypot(X-x,Y-y) or 1; c,q=(X-x)/D,(Y-y)/D; up=[]; lo=[]
    for i in range(25):
        u=i/24; a=x+(X-x)*u; b_=y+(Y-y)*u+34*math.sin(math.pi*u); t=30*(1 if u<.8 else math.sqrt(max(0,1-((u-.8)/.2)**2))); up.append((a-q*t,b_+c*t)); lo.append((a+q*t,b_-c*t))
    P=[(a*C.k,b_*C.k) for a,b_ in up+lo[::-1]]; C.d.polygon(P,fill=R); C.d.line(P+P[:1],fill=K,width=int(8*C.k),joint='curve'); m=[((a+c_)/2*C.k,(b_+d)/2*C.k) for (a,b_),(c_,d) in zip(up[3:19],lo[3:19])]; C.d.line(m,fill=K,width=int(5*C.k))
    for i,(dx,dy,s) in enumerate(((40,-40,17),(74,10,13),(48,70,15))): drop(C,X+dx,Y+dy,s)
def drop(C,X,Y,s): P=[(X+s*math.sin(a)*(1-math.cos(a))*.62,Y-s*1.15*math.cos(a)) for a in[2*math.pi*i/28 for i in range(28)]]; C.d.polygon([(p*C.k,q*C.k) for p,q in P],fill=Wh,outline=K,width=max(2,int(5*C.k)))
SQ=lambda x,y,z,r:fx((x,y),'SQUEAK',z,rot=r,fill=Wh,edge=K)
def dotted(fill=K,wd=13,on=.62):
    """the outline of the gun that is not there"""
    def f(C,w,h,PT):
        q=[PT['g%03d'%i][:2] for i in range(110) if 'g%03d'%i in PT]
        if len(q)<20: return
        q+=q[:1]; S_=[0]
        for a,b_ in zip(q,q[1:]): S_.append(S_[-1]+math.hypot(b_[0]-a[0],b_[1]-a[1]))
        def at_(d):
            i=max(0,min(len(q)-2,next((i for i,v in enumerate(S_) if v>d),len(S_)-1)-1)); u=(d-S_[i])/max(1e-6,S_[i+1]-S_[i]); return(q[i][0]+(q[i+1][0]-q[i][0])*u,q[i][1]+(q[i+1][1]-q[i][1])*u)
        n=max(16,int(S_[-1]/(wd*4.2))); st=S_[-1]/n
        C.d.line([(x*C.k,y*C.k) for x,y in q],fill=Wh,width=int(wd*2.5*C.k),joint='curve')
        for i in range(n): C.d.line([tuple(v*C.k for v in at_(st*(i+on*j/5))) for j in range(6)],fill=fill,width=int(wd*C.k),joint='curve')
    return('fn',f)
def label(at,t,key,size=58):
    """a small box with an arrow to the thing"""
    def f(C,w,h,PT):
        if key in PT:
            (x,y),(X,Y)=(at[0]*w+230,at[1]*h+50),PT[key][:2]; D=math.hypot(X-x,Y-y); c,q=(X-x)/D,(Y-y)/D; X-=c*215; Y-=q*215; A_=[(X,Y),(X-c*62-q*36,Y-q*62+c*36),(X-c*62+q*36,Y-q*62-c*36)]
            for col,g in((Wh,34),(R,15)): C.d.line([(x*C.k,y*C.k),((X-c*50)*C.k,(Y-q*50)*C.k)],fill=col,width=int(g*C.k))
            C.d.polygon([(a*C.k,b_*C.k) for a,b_ in A_],fill=R); C.d.line([(a*C.k,b_*C.k) for a,b_ in A_+A_[:1]],fill=Wh,width=int(7*C.k))
        C.caption((at[0]*w,at[1]*h),t,size=size)
    return('fn',f)
def TICK_(key): return('fn',lambda C,w,h,PT:C.ticks(PT[key][:2],70,120,14,fill=K,wd=8) if key in PT else None)
def shiver(C,w,h,PT):
    """the cart shakes: short curves on both sides of it"""
    q=[PT[k][:2] for k in('c0','c1','c2','c3','c4','c5') if k in PT]
    if not q: return
    x0,x1=min(x for x,_ in q),max(x for x,_ in q); ya,yb=min(y for _,y in q),max(y for _,y in q)
    for X,Y,s in((x1,ya+.10*h,1),(x1,ya+.32*h,1)):
        for d in(56,100,144):
            c=[((X+s*(d+26*math.cos(a)))*C.k,(Y+86*math.sin(a))*C.k) for a in[-1.1+2.2*i/10 for i in range(11)]]
            for col,g in((Wh,24),(K,10)): C.d.line(c,fill=col,width=int(g*C.k),joint='curve')
def gone(C,w,h,PT):
    """the way his hat went: strokes from his head up to it"""
    if 'hat' not in PT or 's' not in PT: return
    (x,y),(X,Y)=PT['s'][:2],PT['hat'][:2]; y-=.10*h; D=math.hypot(X-x,Y-y) or 1; c,q=(X-x)/D,(Y-y)/D
    for i,(a,b_) in enumerate(((.18,.62),(.05,.70),(.22,.60))):
        o=(i-1)*52; P=[((x+c*D*u-q*o)*C.k,(y+q*D*u+c*o)*C.k) for u in(a,b_)]
        for col,g in((Wh,30),(K,12)): C.d.line(P,fill=col,width=int(g*C.k))
def witness(C,w,h,PT):
    """what he says, big, along the bottom"""
    C.text((w/2,h*.885),'A WITNESS.','talk',190,Wh,stroke=26,sfill=K)
def bounce(*keys):
    """short curves behind them: up and down, up and down"""
    def f(C,w,h,PT):
        for k_ in keys:
            if k_ not in PT: continue
            x,y=PT[k_][:2]
            for sg in(-1,1):
                for r_ in(110,155):
                    q=[((x-r_*math.cos(a)*1.)*C.k,(y+sg*(18+r_*.62*math.sin(a)))*C.k) for a in[.35+.75*i/10 for i in range(11)]]
                    for col,g in((Wh,20),(K,9)): C.d.line(q,fill=col,width=int(g*C.k),joint='curve')
    return('fn',f)
L={
'0a':[],
'1a':[cap((.05,.06),'I WAS SENT OUT TO GET GROCERIES.',size=62)],
'1b':[cap((.05,.86),'AND ALL I GOT WAS SPAGHETTI.',size=62)],
'2a':[*bangs((.26,.12,250,-9),(.70,.19,300,6),(.30,.315,230,4),(.74,.40,270,-8)),flash(200)],
'3a':[cap((.04,.06),'MY WIFE NEEDS MORE\nTHAN A DETECTIVE.',size=62)],
'3b':[cap((.50,.06),'SHE NEEDS A HUSBAND.',size=62)],
'4a':[cap((.09,.075),'AND A HUSBAND GETS GROCERIES.',size=76)],
'5a':[fx((.52,.15),'BOOM!',150,rot=-6)],
'5b':[fx((.50,.15),'BOOM!',160,rot=5)],
'5c':[fx((.50,.15),'BOOM!',170,rot=-7)],
'6a':[SAY((.62,.13),"THAT'LL BE $39.99.",'d',62)],
'6b':[],
'7a':[SAY((.72,.14),'THANKS.','d',62)],
'7b':[],
'7c':[SAY((.24,.24),"WHERE'S\nMY CHANGE?",'s',62)],
'8a':[SAY((.30,.17),"SIR, WE DON'T DO\nPENNIES ANYMORE.",'d',62)],
'8b':[SAY((.70,.84),"BUT THAT'S THEFT.",'s',70)],
'9a':[SAY((.70,.20),'BANG.','s',104),dotted(wd=15)],
'10a':[dotted(wd=19),SAY((.22,.20),'?','s',120)],
'10b':[label((.06,.10),'GUN LEFT IN CAR','cargun',62)],
'11a':[DARK((.04,.07),'THAT MORNING.',52),SAY((.72,.82),"DON'T SHOOT...",'w',64)],
'11b':[SAY((.70,.86),'I REALLY DO HAVE\nA PROBLEM.','s',66)],
'12a':[SAY((.66,.12),"SALANDRA, I'M HOME.",'s',58)],
'12b':[SAY((.72,.20),'WHAT TOOK\nSO LONG?','w',62)],
'12c':[SAY((.27,.22),'THERE WERE JUST\nSO MANY CRIMES.','s',56),b((.22,.74),'EVERYWHERE\nI WENT.',None,size=56)],
'13a':[SAY((.42,.88),'YOU HAVE TO FIND A WAY TO STOP.','w',58)],
'13b':[SAY((.85,.27),'I WILL.\nFOR YOU.','s',66)],
'14a':[cap((.04,.05),'I GAVE THE DISHES\nA CLEAN RECORD.',size=44)],
'14b':[cap((.06,.05),'I UNCOVERED THE WRINKLE\nHIDING IN THE SHIRT.',size=44)],
'14c':[cap((.03,.80),'AND NOT EVEN THE DUST COULD GET PAST ME.',size=54)],
'15a':[SAY((.30,.13),"IT'S PERFECT.",'w',62)],
'15b':[fx((.50,.17),'HUP! HUP!',120,rot=-3,fill=Wh,edge=K)],
'15c':[SAY((.27,.13),'SHRIMP, THE NEIGHBORS\nARE BEING ROBBED.','w',54),SAY((.79,.84),"THAT'S NICE, DEAR.\nMORE GRAVY?",'s',54)],
'16a':[DARK((.03,.05),'THE NEXT DAY.',50),SAY((.63,.15),'700 CRIMES ALREADY, SHRIMP.','c',54)],
'16b':[SAY((.76,.28),"WE'VE SOLVED NONE.\nI COULD REALLY\nUSE YOUR HELP.",'c',54)],
'16c':[SAY((.25,.30),'FEEL FREE TO COME IN,\nCHIEF, BUT LEAVE THAT\nCRIME STUFF AT THE DOOR.','s',46)],
'17a':[SAY((.72,.24),"WE DON'T SAY\nTHE C WORD IN THIS\nHOUSE ANYMORE.",'w',54)],
'17b':[SAY((.78,.24),'CRIME?','c',70)],
'17c':[SAY((.64,.14),'NO. COOKIES.','w',66)],
'18b':[YELL((.52,.16),"THEY'RE\nROBBING US.",'w',50)],
'18c':[SAY((.46,.14),'MORE PEOPLE TO\nSHARE THE FOOD WITH.','s',46)],
'19a':[],
'20a':[DARK((.075,.065),'NEXT WEEK.',70),YELL((.36,.18),"THEY'RE ROBBING\nUS AGAIN.",'w',74,tail=.90),SAY((.74,.305),"THEY'RE JUST\nREPURPOSING.",'s',84)],
'21b':[YELL((.50,.15),'SHRIMP, THIS HAS\nGONE TOO FAR.','w',66)],
'21c':[SAY((.52,.20),'SORRY, SALANDRA.\nTHERE ARE DISHES\nTHAT NEED\nTO BE DONE.','s',54)],
'22a':[DARK((.075,.065),'THAT EVENING.',70),YELL((.46,.20),'I KIDNAPPED\nYOUR BOSS.','w',108)],
'23a':[SAY((.72,.20),"IT'S TRUE. SHE DID.",'c',62)],
'23b':[SAY((.50,.13),'THIS IS JUST A VISIT\nWITH A FRIEND.','s',64)],
'24a':[DARK((.03,.05),'EVEN LATER THAT EVENING.',50),fx((.21,.27),'HA HA HA!',150,rot=-8,fill=Wh,edge=K),fx((.80,.17),'HA HA!',150,rot=7,fill=Wh,edge=K),fx((.50,.24),'HA!',130,rot=-3,fill=Wh,edge=K)],
'24b':[SAY((.68,.16),"YOU'RE A GREAT HUSBAND,\nYOU KNOW THAT?",'w',58)],
'25b':[SAY((.26,.18),'THANK YOU.','s',66)],
'25c':[SAY((.72,.18),"BUT YOU'RE A\nGREATER DETECTIVE.",'w',62)],
'26a':[],
'26b':[SAY((.21,.16),"I SAW CRIME THAT\nWASN'T THERE.",'s',58)],
'26c':[SAY((.52,.13),'WHAT KIND OF DETECTIVE DOES THAT?','s',58)],
'27a':[SAY((.50,.14),'BUT YOU SAW A LOT OF CRIME THAT WAS.','w',52)],
'27b':[SAY((.73,.26),"REMEMBER, YOU'RE THE\nREASON THIS CITY\nCAN SLEEP.",'w',54)],
'27c':[bounce('hipk1','hipk2','hipk3'),cap((.03,.05),'OUR POLICE OFFICERS ONLY KNOW\nHOW TO DANCE AGAINST CRIME.',size=54)],
'28a':[cap((.03,.06),'AND THEY ONLY PATROL TWO BLOCKS\nAROUND THEIR PRECINCT.',size=56)],
'28b':[SAY((.60,.13),"YOU'RE WHAT KEEPS\nTHE REST OF THE CITY SANE.",'w',54)],
'29a':[tear(-.06,-.055,58),SAY((.50,.13),'BUT HE RETURNED\nTHE CART, SALANDRA,\nAND I SHOT HIM ANYWAY.','s',78)],
'30a':[SAY((.46,.13),'BUT THE CART WAS OUT.','w',60)],
'30b':[SAY((.70,.86),'SO WHO TOOK IT OUT?','w',68)],
'31a':[RUSH((.5,.45),700,2600,90,fill=K),SAY((.50,.93),'OH MY GOD.','s',110)],
'32a':[SAY((.32,.13),'YOUR HAT, DEAR.','w',104)],
'33a':[fx((.19,.17),'FLUMP!',200,rot=-6),SAY((.76,.84),'THANK GOODNESS.','s',60)],
'33b':[jp((.14,.30),'ギュッ',130)],
'34a':[jp((.18,.40),'ジャキッ',130),SAY((.42,.13),'BECAUSE I HAVE\nA CASE TO SOLVE.','s',64)],
'34b':[SAY((.28,.15),'TAKE YOUR TIME.','c',60),b((.76,.26),'THESE ROPES\nARE COMFY.',None,size=58)],
'35a':[('fn',witness)],
'36a':[SAY((.52,.88),'WHAT DID YOU SEE?','s',62,tail=.72)],
'36b':[SAY((.22,.46),'NEIGH.','u',80)],
'36c':[SAY((.70,.86),'UH. SO, NOTHING.','s',66)],
'37a':[SAY((.70,.13),'SIX INCHES OUT.','s',58)],
'37b':[SAY((.76,.24),'WHO DID THIS\nTO YOU?','s',56)],
'37c':[('fn',shiver),SQ(.18,.16,140,-7),SQ(.17,.50,150,5),SQ(.17,.84,140,-4),b((.80,.84),"IT'S SCARED.",None,size=62)],
'38a':[SAY((.24,.11),'NO ONE ELSE AROUND.','s',54),b((.76,.13),'NO FOOTPRINTS.\nNO FINGERPRINTS.',None,size=54)],
'38b':[('fn',lick),fx((.17,.70),'SLURP',160,rot=-8,fill=Wh,edge=K)],
'38c':[wind(4,5,.10,.60,a=.04),SAY((.72,.86),"SOMEBODY'S BREATHING.",'s',58)],
'39a':[wind(5,3,.08,.75,a=.05),fx((.20,.76),'FLOOSH',130,rot=-5,fill=Wh,edge=K)],
'39b':[SAY((.73,.82),'HMM. COULD IT BE...','s',62),wind(3,8,.05,.40,a=.04)],
'39c':[wind(3,4,.42,.66,a=.03),('fn',gone),fx((.30,.15),'WHOOSH!',290,rot=-4)],
'40a':[YELL((.20,.27),'IT TOOK\nYOUR HAT.','w',62),SQ(.88,.12,84,-8),SQ(.90,.62,90,5),SQ(.13,.70,84,-4),SQ(.36,.90,100,4)],
'40b':[wind(7,6,.05,.75,a=.03),crash(('hit0',120),('hit1',130),('hit2',130),('hit3',120)),fx((.24,.17),'CRASH!',300,rot=-8),fx((.76,.11),'CRASH!',230,rot=6),fx((.70,.87),'CRASH!',260,rot=-4)],
'41a':[SAY((.62,.13),'OH MY GOSH.\nIT WAS THE WIND.','s',58),wind(2,8,.03,.22,x0=.5)],
'41b':[SAY((.29,.26),'IT MOVED THE CART\nAND LET ANOTHER MAN\nTAKE THE FALL.','s',52),b((.24,.80),'AND THAT...',None,size=58)],
'41c':[SAY((.30,.84),'...IS A CRIME.','w',70)],
'42a':[SAY((.33,.80),'YOU KNOW WHAT TO DO.','w',58)],
'42b':[wind(5,11,.06,.50,x1=.62),YELL((.76,.20),'FREEZE!','s',84)],
'42c':[wind(12,2,.05,.80,a=.07),b((.70,.88),"IT'S GETTING AWAY.",None,size=62)],
'43a':[wind(5,7,.05,.40,a=.022),flash(230),fx((.42,.15),'BANG!',520,rot=-8)],
'44a':[SAY((.62,.16),'MORE.','w',72)],
'44b':[flash(130),*bangs((.72,.30,165,-8),(.70,.78,175,6))],
'44c':[SAY((.74,.80),'KEEP SHOOTING.','w',70)],
'44d':[flash(190),*bangs((.20,.12,230,-9),(.60,.13,270,5),(.21,.42,260,6),(.20,.80,250,-6))],
'45a':[wind(4,3,.05,.98),trail_((.02,.62),(.30,.55),6,26),star(120,'hit'),fx((.76,.26),'PLIP.',140,rot=-4,fill=Wh,edge=K)],
'45b':[fx((.30,.17),'SHLORP!',250,rot=-5)],
'46a':[fx((.50,.085),'FLUMP!',380,rot=-4),SAY((.52,.90),'YOU DID IT. YOU DEFEATED THE WIND.','w',72,tail=.45)],
'47a':[heart(.50,.50,.40)],
'5d':[fx((.60,.15),'KA-CHING!',230,rot=-7)],
'14d':[RUSH((.52,.42),520,2400,70,fill=K),DARK((.04,.07),'THE NEXT DAY.',50),cap((.40,.68),'I FOCUSED ALL MY ENERGY\nON THE DIRTY HOUSE.',size=52)],
'18a':[jp((.21,.84),'ドサッ',115,vert=False)],
}
from trim import at as AT
def cover(C): C.sfx(AT(1000,330),'HOUSE ARREST',332,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(AT(1000,585),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(AT(90,2620),'CHAPTER 18',size=74,dark=True)
FX={'00':[cover]}
