"""SHELF LIFE, chapter 17: every word, sound and impact line, panel by panel. h Shrimp Detective, t Todd, w Salandra, n Nana Suplex, b Bean Can Woman, g the guard, d Daniel."""
import math,random
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k)
RUSH=lambda at,r0=420,r1=2300,n=110,fill=K,**k:('focus',at,r0,r1,n,dict(fill=fill,**{'seed':5,'wd':12,**k}))
TICK=lambda at,r0,r1,n=24,**k:('ticks',at,r0,r1,n,dict(fill=K,**{'wd':9,**k}))
def line(C,a,b,wa=15,wb=24,ka=8,kb=13):
    """one red line with a white edge, from a to b. wa, ka: half widths of the edge and the red at a; wb, kb: at b"""
    (x,y),(X,Y)=a,b; D=math.hypot(X-x,Y-y) or 1; c,q=(X-x)/D,(Y-y)/D
    for v,w,col in((wa,wb,Wh),(ka,kb,R)): C.d.polygon([(p*C.k,u*C.k) for p,u in((x-q*v,y+c*v),(x+q*v,y-c*v),(X+q*w,Y-c*w),(X-q*w,Y+c*w))],fill=col)
def flash(z=150,to=('hit',),mark=0):
    """the shot: a red line from the muzzle to each place in `to`, where it stops, and the star at the muzzle. mark: the size of the small star where it goes in"""
    def f(C,w,h,PT):
        if 'gun' not in PT: return
        x,y=PT['gun'][:2]; X,Y=PT[to[0]][:2]; D=math.hypot(X-x,Y-y) or 1; c,q=(X-x)/D,(Y-y)/D
        for k in to:
            line(C,(x,y),PT[k][:2])
            if mark: C.burst(PT[k][:2],mark*.36,mark,9,7,Wh,K,5,core=R)
        C.burst((x+c*z*.35,y+q*z*.35),z*.42,z*1.25,11,3,Wh,K,7,core=R)
    return('fn',f)
def shake(P,n=3,gap=30,l=150,wd=9):
    """short curved strokes on both sides of something that rattles. P: (share of the width, share of the height, angle)"""
    def f(C,w,h,PT):
        for px,py,an in P:
            a=math.radians(an); c,q=math.cos(a),math.sin(a)
            for i in range(n):
                L=l*(1-.18*i); o=i*gap; pts=[(px*w+c*(o+14*math.sin(u*3.14159))-q*(u-.5)*L,py*h+q*(o+14*math.sin(u*3.14159))+c*(u-.5)*L) for u in[j/14 for j in range(15)]]
                for col,t in((Wh,wd+12),(K,wd)): C.d.line([(x*C.k,y*C.k) for x,y in pts],fill=col,width=max(2,int(t*C.k)),joint='curve')
    return('fn',f)
SAY=lambda at,t,who,size=60,**k:b(at,t,who,**{'size':size,'tail':.4,**k})
YELL=lambda at,t,who,size=70,**k:SAY(at,t,who,size,kind='shout',**k)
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
    def f(C,w,h,PT): a,b=PT['gun'][:2],PT['tgt'][:2]; line(C,a,b,26,9,14,4); C.burst(a,z*.42,z*1.25,11,3,Wh,K,7,core=R); C.burst(b,z*.18,z*.55,9,5,Wh,K,5,core=R)
    return('fn',f)
OFF=dict(tail=.1)
def bangs(*Q):
    """a lot of small ones. Shares of the panel, size, how far it leans"""
    return [fx((x,y),'BANG!',z,rot=r,seed=3+i) for i,(x,y,z,r) in enumerate(Q)]
L={
'1a':[cap((.05,.045),'I USED TO SOLVE CRIMES.',size=66)],
'1b':[cap((.05,.05),'NOW I SOLVE DINNER.',size=66)],
'2a':[SAY((.25,.20),"REMEMBER, DON'T\nSHOOT ANYTHING.",'w',58)],
'2b':[SAY((.76,.80),"BUT WHAT IF\nIT'S GUILTY?",'h',62)],
'2c':[SAY((.74,.86),"IT'S JUST GROCERIES.",'w',56)],
'3a':[b((.62,.905),"ALWAYS OPEN. THAT'S SUSPICIOUS.",(.48,.72),size=74,tail=.35)],
'4a':[SAY((.30,.13),'HEY, WHAT HAPPENS\nIF I RETURN IT?','h',56)],
'4b':[SAY((.25,.22),"THERE'S A\nUNICORN.",'t',64)],
'4c':[SAY((.34,.11),"AND IF I DON'T?",'h',54),SAY((.72,.87),"THEN THERE ISN'T.",'t',54)],
'5a':[cap((.05,.045),"A MAN WHO DOESN'T RETURN HIS CART...",size=60)],
'5b':[cap((.36,.86),'...IS CAPABLE OF ANYTHING.',size=60)],
'6a':[cap((.34,.05),'AND THAT INCLUDES CRIME.',size=60)],
'6b':[],
'6c':[SAY((.77,.22),'FOUR DOLLARS?\nFAIR.','h',62)],
'7a':[],
'7b':[SAY((.80,.13),'SAME\nTOMATOES.','h',60)],
'7c':[SAY((.50,.13),'DIFFERENT STORY.',(-.01,.10),60,**OFF)],
'8a':[SAY((.78,.21),"FEELS LIKE\nTHE SMALL ONE'S\nTRYING TO\nSCAM ME.",'h',54)],
'8b':[],
'9a':[RUSH('hit',1000,2900,120,K,wd=14),flash(120),fx((.66,.15),'BANG!',330,rot=-6)],
'10a':[SAY((.56,.14),"SIR, YOU'RE GOING TO HAVE\nTO PAY FOR THAT.",'t',54)],
'10b':[],
'10c':[SAY((.24,.78),'BUT IT WAS\nA CRIME.','h',62)],
'11a':[SAY((.20,.12),'SO?','t',84)],
'11b':[SAY((.76,.78),'FINE PRINT.','h',72)],
'12a':[SAY((.66,.11),"I GUESS I'LL TAKE IT.",'h',60)],
'12b':[fx((.80,.52),'FLOP.',230,rot=-7,fill=Wh)],
'13a':[cap((.05,.05),'THE NEXT AISLE.',size=60),SAY((.70,.17),'A DOZEN EGGS. HONEST.',(1.01,.05),56,**OFF)],
'13b':[SAY((.30,.13),"13? THAT'S NOT EVEN\nA GOOD NUMBER.",(-.01,.05),58,**OFF)],
'14a':[SAY((.17,.17),'AND 40 CENTS\nAN EGG.',(-.01,.40),60,**OFF)],
'14b':[SAY((.76,.80),"THAT'S NOT\nA VALUE PACK.",'h',60)],
'14c':[SAY((.27,.78),'EXCEPT FOR THE\nCRIMINALS PROFITING\nOFF OF IT.','h',54)],
'15a':[flash(110),fx((.74,.17),'BANG!',240,rot=5)],
'15b':[SAY((.25,.24),'SIR, THE\nMERCHANDISE--','t',58)],
'15c':[SAY((.16,.16),'I KNOW.','h',62),fx((.84,.62),'FLOP.',170,rot=6,fill=Wh)],
'16a':[('fn',lambda C,w,h,PT:C.sfx(PT['head'][:2],'?',300,rot=8,fill=R,edge=K,halo=Wh,seed=3))],
'16b':[SAY((.24,.14),"WHICH ONE'S\nFREE?",'h',62),SAY((.80,.14),'EITHER ONE.','t',62)],
'17a':[SAY((.27,.17),"SO THEY'RE\nALL FREE.",'h',56)],
'17b':[SAY((.70,.17),"THAT'S NOT\nWHAT I SAID.",'t',54)],
'17c':[SAY((.30,.10),'THAT MEANS SOME OF\nTHESE BEANS ARE LYING.','h',60),SAY((.20,.88),'NOW TALK.','h',72)],
'18a':[],
'18b':[SAY((.76,.80),'THE SILENT\nTYPE, EH?','h',62)],
'19a':[RUSH('b',620,2300,90,K,wd=11),fx((.85,.16),'POP!',230,rot=8,fill=Wh),SAY((.20,.14),'THERE ARE\nNO BEANS.','b',68)],
'19b':[SAY((.225,.68),"THAT'S ALL I\nNEEDED TO HEAR.",'h',62)],
'19c':[fx((.80,.24),'CLICK. CLICK.',120,rot=-5,fill=Wh)],
'20a':[RUSH('gun',1500,3000,120,K,wd=13),flash(170,to=('h0','h1','h2','h3','h4','h5','h6'),mark=60),*bangs((.20,.10,190,-10),(.52,.17,160,7),(.82,.09,175,-5),(.84,.33,150,9),(.50,.47,165,-8),(.80,.60,185,6),(.62,.90,200,-6))],
'21a':[fx((.72,.64),'CLINK CLINK CLINK',110,rot=-5,fill=Wh)],
'21c':[flash(170,to=('h0','h1','h2','h3','h4','h5','h6'),mark=60),*bangs((.16,.13,130,-9),(.43,.10,115,6),(.70,.13,140,-6),(.90,.27,110,8),(.56,.40,120,-7),(.86,.62,135,5),(.45,.88,150,-6))],
'22a':[fx((.52,.12),'SHLOOORP!',380,rot=-4),SAY((.80,.285),'YOU KNOW\nTHE DRILL.','t',66,tail=.6)],
'23a':[SAY((.24,.11),'OOH, SPAGHETTI.','h',64)],
'23b':[SAY((.19,.42),"THAT'S TWICE\nTHE SPAGHETTI,\nTWICE THE PRICE.\nPLUS A CENT.",(-.01,.90),52,**OFF)],
'24a':[SAY((.77,.20),'THEY THOUGHT\nNO ONE WOULD\nCHECK.','h',58)],
'24b':[flash(95),fx((.56,.20),'BANG!',220,rot=-6)],
'24c':[SAY((.64,.14),'BUT SIR, IT WAS\nALREADY SPAGHETTI.','t',56)],
'25a':[SAY((.25,.78),"NOW IT'S\nCOOKED.",'h',62)],
'25b':[SAY((.27,.34),"WE'VE GOT A\nSPAGHETTI SHRIMP\nIN AISLE NINE.",'g',54)],
'25c':[SAY((.66,.14),"SIR, YOU'RE GOING\nTO HAVE TO LEAVE.",'g',54)],
'26a':[SAY((.76,.14),'BUT WHAT ABOUT\nTHE SPAGHETTI?','h',56)],
'26b':[SAY((.23,.26),"WE'LL MAKE IT\nHALF OFF.",'t',56),SAY((.82,.24),'JUST GO.','t',56)],
'26c':[cap((.05,.05),'I WAS ASKED TO LEAVE.',size=62),cap((.24,.90),"I DIDN'T WANT THE SPAGHETTI ANYWAY.",size=62)],
'27a':[SAY((.72,.13),"THAT'S A LOT\nOF SPAGHETTI.",'t',60)],
'27b':[SAY((.74,.18),'IT WAS\nON SALE.','n',66)],
'28a':[cap((.05,.045),"MAYBE I'M NOT A HUSBAND.",size=62)],
'28b':[cap((.05,.085),"MAYBE I'M JUST A DETECTIVE IN AN APRON.",size=58)],
'29a':[cap((.05,.05),'AND THEN I SAW HIM.',size=62)],
'29b':[cap((.05,.06),'A MAN WITH A CHOICE.',size=58)],
'29c':[cap((.05,.06),'HIS CAR WAS RIGHT THERE.',size=58)],
'30a':[cap((.10,.075),'BUT HE WALKED',size=78),cap((.44,.885),'THE WHOLE WAY.',size=78)],
'31a':[fx((.24,.20),'CLANK.',190,rot=-6,fill=Wh)],
'31b':[],
'31c':[SAY((.74,.80),"THERE'S ONE GOOD\nMAN IN THIS TOWN.",'h',54)],
'32a':[],
'32b':[wind(5,3,.08,.50),shake(((.37,.62,0),(.05,.62,180))),fx((.56,.84),'SQUEAK.',170,rot=4,fill=Wh)],
'32c':[wind(3,5,.08,.40)],
'32d':[wind(3,9,.08,.40),fx((.62,.30),'PLOP.',190,rot=-7,fill=Wh)],
'33a':[SAY((.50,.10),"THAT MAN DIDN'T\nRETURN HIS CART.",'h',84,tail=.3)],
'34a':[SAY((.70,.13),"SIR, IT'S HALF A FOOT.",'g',56)],
'34b':[*[fx((x,y),'CLICK.',100,rot=r,fill=Wh,seed=4+i) for i,(x,y,r) in enumerate(((.12,.30,-6),(.12,.66,5),(.89,.13,6),(.73,.31,-5),(.89,.47,4),(.73,.65,-6),(.89,.82,5)))]],
'34c':[SAY((.25,.80),"THAT'S HOW\nIT STARTS.",'h',62)],
'35a':[flash(120,to=('h0','h1','h2','h3','h4','h5','h6'),mark=44),*bangs((.22,.08,250,-8),(.66,.075,290,5),(.30,.215,230,7),(.78,.215,260,-6),(.83,.665,240,6),(.70,.785,270,-7),(.80,.915,300,5))],
'36a':[RUSH((.52,.46),900,2600,110,K,wd=13),fx((.42,.13),'SHLORP!',300,rot=-4)],
'36b':[fx((.80,.42),'FLOP.',190,rot=-6,fill=Wh)],
'37a':[],
'37b':[SAY((.72,.13),'CASE CLOSED.','h',66)],
'38a':[fx((.50,.55),'CLOP CLOP CLOP',210,rot=-4,fill=Wh,edge=K)],
'38b':[],
'39a':[fx((.22,.16),'CLOP CLOP CLOP',130,rot=-5,fill=Wh)],
'39b':[]}
def cover(C):
    C.sfx(at(1000,330),'SHELF LIFE',440,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,600),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2620),'CHAPTER 17',size=74,dark=True)
FX={'00':[cover]}
