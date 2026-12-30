"""HOUSE ARREST, chapter 18: every word, sound and impact line, panel by panel. s Shrimp Detective, w Salandra, c Chief Eel, b and q the burglars, d Daniel, v the vendor, u the unicorn"""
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
L={
'0a':[],
'1a':[cap((.09,.075),'LAST WEEK I SHOT A MAN\nFOR NOT RETURNING HIS CART.',size=72),cap((.38,.20),'HE HAD RETURNED HIS CART.',size=72),tears(('eyeR',),k=1.2,n=6,fall=.34)],
'2a':[cap((.05,.07),'MY HAT WAS ALREADY UP.',size=66)],
'2b':[cap((.05,.05),"SO I PUT MY GUN\nWHERE I'D\nNEVER LOOK.",size=62)],
'2c':[fx((.72,.40),'CLINK!',170,rot=-5,fill=Wh,edge=K),cap((.05,.06),"THIS TIME, I'D JUST BE A HUSBAND.",size=54)],
'3a':[],
'4a':[cap((.04,.06),'THE DISHES HAD\nA DIRTY PAST.',size=58),cap((.03,.78),'I GAVE THEM A CLEAN RECORD.',size=58)],
'4b':[cap((.03,.60),'THE SHIRT WAS\nHIDING SOMETHING.',size=56),cap((.66,.86),'IT WAS A WRINKLE.',size=56),fx((.78,.30),'TSSS',150,rot=-6,fill=Wh,edge=K)],
'4c':[cap((.03,.06),'NOTHING GOT PAST ME.',size=58),cap((.58,.86),'NOT EVEN DUST.',size=58)],
'5a':[SAY((.52,.13),'DINNER IS AT SIX.','s',58),SAY((.33,.36),"IT'S PERFECT.",'w',58)],
'5b':[fx((.50,.30),'HUP! HUP!',120,rot=-3,fill=Wh,edge=K)],
'5c':[SAY((.27,.13),'SHRIMP, THE NEIGHBORS\nARE BEING ROBBED.','w',54),SAY((.50,.57),"THAT'S NICE, DEAR.\nMORE GRAVY?",'s',54)],
'6a':[cap((.09,.075),'WITHOUT HIM, THE TOWN\nWAS HELPING ITSELF.',size=80)],
'7a':[SAY((.26,.13),'SEVEN HUNDRED CRIMES\nSINCE MONDAY.','c',56)],
'7b':[SAY((.66,.16),"WE'VE SOLVED NONE.",'c',60)],
'7c':[SAY((.77,.50),'WIPE YOUR FEET,\nCHIEF.','s',62)],
'8a':[SAY((.20,.10),'HE NEEDS A CRIME.','w',58),fx((.80,.20),'DUST DUST',74,rot=6,fill=Wh,edge=K)],
'8b':[SAY((.30,.16),'WE HAVE SEVEN\nHUNDRED.','c',60)],
'8c':[SAY((.78,.22),'CLOSER TO HOME.','w',62)],
'9a':[jp((.20,.34),'そーっ',120)],
'9b':[SAY((.30,.10),'I STOLE A COOKIE.\nBEFORE DINNER.','w',58)],
'9c':[SAY((.80,.18),'I BAKED EXTRA.','s',62)],
'10a':[],
'10b':[jp((.90,.42),'ドン',190)],
'10c':[SAY((.24,.80),"SO THAT'S\nWHERE IT IS.",'w',60)],
'11a':[fx((.20,.52),'SCRIBBLE',110,rot=-7),fx((.24,.74),'SCRIBBLE',110,rot=-4)],
'11b':[SAY((.34,.13),'HERE. FOR THE GROCERIES.','w',58)],
'11c':[],
'12a':[SAY((.24,.20),'THIS IS\nCOUNTERFEIT.','s',64)],
'12b':[SAY((.84,.26),'...','s',84)],
'12c':[SAY((.62,.13),"IT'S LOVELY.",'s',62)],
'13a':[SAY((.68,.10),'SHOES OFF, PLEASE.','s',58)],
'13b':[YELL((.68,.17),"THEY'RE\nROBBING US!",'w',64)],
'13c':[SAY((.24,.20),'LESS TO DUST.','s',62)],
'14a':[YELL((.42,.13),'I KIDNAPPED\nYOUR BOSS!','w',120)],
'15a':[SAY((.62,.24),"IT'S TRUE. SHE DID.",'c',60)],
'15b':[SAY((.36,.13),"AND THAT'S...",'w',60)],
'15c':[SAY((.42,.10),'...ONE MORE FOR DINNER.','s',60)],
'16a':[SAY((.64,.15),'IS IT SPAGHETTI?','c',62)],
'16b':[SAY((.27,.20),"I DON'T MAKE\nTHAT ANYMORE.",'s',62)],
'16c':[],
'17a':[SAY((.40,.13),"YOU'RE A GREAT HUSBAND.",'w',58)],
'17b':[SAY((.20,.55),'THANK YOU.','s',62)],
'17c':[SAY((.76,.18),"BUT YOU'RE A\nGREATER DETECTIVE.",'w',58)],
'18a':[],
'18b':[SAY((.24,.13),"I SAW A CRIME\nTHAT WASN'T THERE.",'s',58)],
'18c':[SAY((.50,.17),'WHAT KIND OF\nDETECTIVE DOES THAT?','s',56)],
'19a':[SAY((.72,.17),'THE ONLY ONE\nWHO LOOKS.','w',60)],
'19b':[DARK((.05,.14),'A MAN WAS ON FIRE.\nPEOPLE ASKED IF HE WAS PARKING.',52)],
'19c':[SAY((.76,.80),'YOU ASKED WHY.','w',66)],
'20a':[tear(-.06,-.055,58),SAY((.50,.13),'HE RETURNED HIS CART,\nSALANDRA.','s',96)],
'21a':[SAY((.46,.14),'SO THE CART WAS IN.','w',60)],
'21b':[SAY((.18,.72),'YES.','s',70)],
'21c':[SAY((.75,.82),'AND THEN IT WAS OUT.','w',60)],
'22a':[SAY((.40,.13),'WHO TOOK IT OUT?','w',62)],
'22c':[jp((.90,.40),'ピクッ',150)],
'23a':[SAY((.32,.13),'YOUR HAT, DEAR.','w',104)],
'24a':[fx((.24,.42),'FWUMP',150,rot=-6,fill=Wh,edge=K)],
'24b':[jp((.12,.45),'スッ',170)],
'24c':[fx((.22,.80),'CRUNCH!',190,rot=-6)],
'25a':[SAY((.80,.13),'I HAVE A CASE.','s',66)],
'25b':[],
'25c':[SAY((.24,.24),'TAKE YOUR TIME.','c',62)],
'26a':[cap((.09,.075),"THE UNICORN HADN'T STOPPED.",size=80),tears(('eyeR',),k=.8,n=4,fall=.12)],
'27a':[cap((.05,.08),'SIX INCHES.',size=72)],
'27b':[SAY((.66,.17),'WHO DID THIS TO YOU?','s',60)],
'27c':[fx((.22,.32),'SQUEAK',150,rot=-6,fill=Wh,edge=K),b((.24,.78),"IT'S SCARED.",None,size=62)],
'28a':[SAY((.20,.12),'NO FOOTPRINTS.','s',60)],
'28b':[SAY((.24,.14),'NO FINGERPRINTS.','s',60)],
'28c':[fx((.15,.80),'SLURP',130,rot=-8,fill=Wh,edge=K)],
'29a':[wind(3,5,.10,.45,a=.04)],
'29b':[SAY((.75,.85),"SOMEBODY'S BREATHING.",'s',60)],
'29c':[wind(5,3,.08,.75,a=.05)],
'30a':[wind(9,4,.06,.62,a=.022),fx((.50,.13),'WHOOSH!',400,rot=-9)],
'31a':[YELL((.20,.16),'HE TOOK\nYOUR HAT!','w',66),wind(4,6,.10,.70)],
'31b':[fx((.24,.24),'SQUEAK',140,rot=4,fill=Wh,edge=K),trail_((.60,.52),(.45,.55),4,34),wind(3,8,.08,.45)],
'31c':[SAY((.68,.13),'IT WAS THE WIND.','s',64)],
'32a':[SAY((.22,.20),'HE MOVED THE CART.\nHE LET ANOTHER MAN\nTAKE THE FALL.','s',54)],
'32b':[SAY((.30,.12),"AND THAT'S...",'w',60)],
'32c':[SAY((.30,.15),'...A CRIME.','s',78)],
'33a':[wind(4,11,.06,.5,x0=.45),YELL((.26,.14),'FREEZE!','s',96)],
'33b':[wind(7,2,.06,.70),jp((.93,.30),'ヒュー',150)],
'33c':[SAY((.76,.85),"HE'S GETTING AWAY.",'s',62)],
'34a':[wind(5,7,.05,.40,a=.022),flash(230),fx((.42,.15),'BANG!',520,rot=-8)],
'35a':[wind(4,3,.05,.98),trail_((.02,.60),(.33,.53),6,26)],
'35b':[wind(4,9,.05,.95),star(110,'hit'),fx((.72,.28),'PLIP.',130,rot=-4,fill=Wh,edge=K)],
'35c':[],
'36a':[fx((.52,.105),'SHLORP!',380,rot=-4)],
'37a':[fx((.50,.15),'FLUMP!',300,rot=-4)],
'37b':[SAY((.52,.12),'IS THAT OUR FRIDGE?','s',58)],
'37c':[SAY((.36,.17),"WELL, IT'S NOT MINE.",'b',58)],
'38a':[SAY((.62,.13),"IT'S JUST SPAGHETTI.",'v',58)],
'38b':[jp((.12,.22),'ニョキッ',84)],
'38c':[SAY((.36,.15),'DID I RETURN\nMY CART?','d',54)],
'38d':[SAY((.80,.80),'YOU DID.','s',66)],
'39a':[fx((.80,.24),'CLINK!',150,rot=-4,fill=Wh,edge=K)],
'39b':[],
'39c':[fx((.24,.30),'SNIFF.',120,rot=-5,fill=Wh,edge=K)],
'40a':[SAY((.24,.13),"HONEY, WE'RE HOME.",'w',60)],
'40b':[],
'40c':[SAY((.76,.24),'THEY TOOK\nEVERYTHING.','c',62)],
'41a':[b((.76,.20),'COUNTERFEIT.',None,size=62)],
'41b':[b((.22,.20),'COOKIE CRUMBS.',None,size=62)],
'41c':[b((.74,.88),'AND A KIDNAPPING.',None,size=62)],
'42a':[SAY((.76,.80),'THREE CRIMES.\nONE SUSPECT.','s',60)],
'42b':[SAY((.38,.13),'WHO?','w',80)],
'42c':[],
'43a':[SAY((.66,.085),"YOU'RE UNDER ARREST.",'s',88),SAY((.29,.215),"OH... SHRIMP DETECTIVE!\nI'VE MISSED YOU\nSO MUCH!",'w',80),fx((.42,.70),'CLICK!',190,rot=-5)],
}
from trim import at as AT
def cover(C): C.sfx(AT(1000,330),'HOUSE ARREST',360,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(AT(1000,585),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(AT(90,2620),'CHAPTER 18',size=74,dark=True)
def title(C): C.sfx(AT(1000,330),'SHRIMP HUSBAND',300,rot=-3,fill=R,edge=K,seed=9,jit=.07)
FX={'00':[cover],'03':[title]}
