"""SOME ASSEMBLY REQUIRED, chapter 19: every word, sound and drawn line, panel by panel. The tools are chapter 18's. s Shrimp Detective, w Salandra, c Chief Eel, k the cashier, z the man in the bed"""
import math,numpy as np
from letters18 import *
def onsheet(draw,keys=('q0','q1','q2','q3')):
    """draws on a sheet of paper that lies anywhere in the picture: draw(D) works on a page that is 1 wide and 1.3 high, from its top left corner"""
    def f(C,w,h,PT):
        if any(k not in PT for k in keys): return
        import cv2; M=cv2.getPerspectiveTransform(np.float32([(0,0),(1,0),(1,1.3),(0,1.3)]),np.float32([PT[k][:2] for k in keys])); k=math.dist(PT['q0'][:2],PT['q1'][:2])
        T_=lambda P:[tuple(v*C.k for v in q) for q in cv2.perspectiveTransform(np.float32([P]),M)[0]]
        class D:
            line=staticmethod(lambda P,wd=.010,col=K:C.d.line(T_(P),fill=col,width=max(1,int(wd*k*C.k)),joint='curve'))
            poly=staticmethod(lambda P,fill=Wh,wd=.010,col=K:(C.d.polygon(T_(P),fill=fill),C.d.line(T_(list(P)+list(P[:2])),fill=col,width=max(1,int(wd*k*C.k)),joint='curve') if wd else None))
            text=staticmethod(lambda at,t,z,fill=K:C.text(tuple(v/C.k for v in T_([at])[0]),t,'talk',z*k,fill))
        D.ring=staticmethod(lambda c,r,fill=Wh,wd=.010,sq=1.:D.poly([(c[0]+r*math.cos(a),c[1]+r*sq*math.sin(a)) for a in[2*math.pi*i/40 for i in range(40)]],fill,wd)); draw(D)
    return('fn',f)
def man(D,x,y,k=1.,arms=((-.11,.13),(.11,.13)),wd=.011):
    """the man in the drawings: no hair, no clothes, and he smiles. x, y: the top of his head"""
    q=lambda a,b:(x+a*k,y+b*k); w=wd*k
    for sx,(ax,ay) in zip((-1,1),arms): D.line([q(sx*.045,.115),q(ax*.8,(ay+.115)/2+.01),q(ax,ay)],w*3.0+.004*k); D.line([q(sx*.045,.115),q(ax*.8,(ay+.115)/2+.01),q(ax,ay)],w*1.2,Wh)
    D.poly([q(-.055,.10),q(.055,.10),q(.065,.24),q(.062,.40),q(.012,.40),q(.0,.28),q(-.012,.40),q(-.062,.40),q(-.065,.24)],Wh,w); D.ring(q(0,.05),.055*k,Wh,w)
    for sx in(-1,1): D.ring(q(sx*.019,.043),.0055*k,K,.001)
    D.line([q(.030*math.cos(a),.055+.022*math.sin(a)) for a in[math.pi*(.08+.84*i/12) for i in range(13)]],w*.8)
def tab(D,x,y,k=1.,legs=4,top=1):
    q=lambda a,b:(x+a*k,y+b*k)
    for a,b in((-.14,.02),(.10,.02),(-.10,-.03),(.14,-.03))[:legs]: D.poly([q(a-.009,b),q(a+.009,b),q(a+.009,b+.15),q(a-.009,b+.15)],Wh,.007*k+.002)
    if top: D.poly([q(-.17,.03),q(.11,.03),q(.17,-.05),q(-.11,-.05)],Wh,.009*k+.002)
def arr(D,a,b,wd=.014):
    d=math.dist(a,b); c,s=(b[0]-a[0])/d,(b[1]-a[1])/d; e=(b[0]-c*.03,b[1]-s*.03); D.line([a,e],wd); D.poly([b,(b[0]-c*.05-s*.026,b[1]-s*.05+c*.026),(b[0]-c*.05+s*.026,b[1]-s*.05-c*.026)],K,.002)
def steps(D):
    """four pictures and not one word"""
    for a,b in(((.04,.64),(.96,.64)),((.5,.05),(.5,1.25))): D.line([a,b],.008)
    for n,(x,y) in enumerate(((.09,.10),(.57,.10),(.09,.71),(.57,.71))): D.text((x,y),str(n+1),.085)
    man(D,.19,.13,1.0,((-.07,.22),(.12,.13))); D.poly([(.30,.47),(.46,.47),(.46,.51),(.30,.51)]); [D.poly([(.30+.045*i,.30),(.315+.045*i,.30),(.315+.045*i,.44),(.30+.045*i,.44)],Wh,.006) for i in range(4)]; D.ring((.40,.22),.035); D.line([(.385,.22),(.415,.22)],.006)
    tab(D,.74,.30,.95); arr(D,(.74,.12),(.74,.22)); D.line([(.90,.14),(.90,.24),(.86,.24)],.016); D.line([(.935,.16+.01*i) if i%2 else (.95,.16+.01*i) for i in range(6)],.005)
    man(D,.17,.80,.95,((-.12,.06),(.13,.03))); tab(D,.335,1.02,.72); D.line([(.30,.78),(.30,.87),(.27,.87)],.016)
    man(D,.66,.80,.95,((-.13,.02),(.13,.02))); tab(D,.83,.98,.75); [D.line([(.83+.15*math.cos(a),.90+.10*math.sin(a)),(.83+.20*math.cos(a),.90+.14*math.sin(a))],.008) for a in[math.pi*(1.38+.14*i) for i in range(5)]]
def BOX(t,size=92,at=(.655,.868)):
    """what they have"""
    return('fn',lambda C,w,h,PT:C.caption((at[0]*w,at[1]*h),t,size=size))
def hit(z=150,key='hit'):
    """the red line from the gun to what it hits, and no farther"""
    def f(C,w,h,PT):
        if 'gun' not in PT or key not in PT: return
        (x,y),(X,Y)=PT['gun'][:2],PT[key][:2]; D=math.hypot(X-x,Y-y) or 1; c,q=(X-x)/D,(Y-y)/D
        for wd,col in((15,Wh),(8,R)): C.d.polygon([(v*C.k,u*C.k) for v,u in((x-q*wd,y+c*wd),(x+q*wd,y-c*wd),(X+q*wd,Y-c*wd),(X-q*wd,Y+c*wd))],fill=col)
        C.burst((x+c*z*.35,y+q*z*.35),z*.42,z*1.25,11,3,Wh,K,7,core=R); C.burst((X,Y),z*.20,z*.55,9,5,Wh,K,5,core=R)
    return('fn',f)
HOP=('fn',lambda C,w,h,PT:[C.d.arc([(w*.56-90-50*i)*C.k,(h*(.80+.045*i))*C.k,(w*.56+90+50*i)*C.k,(h*(.80+.045*i)+70)*C.k],20,160,fill=K,width=int(9*C.k)) for i in range(2)])
L={
'0a':[],
'1a':[cap((.085,.07),'THE WIND WAS BEHIND BARS.',size=70),cap((.085,.135),'WE WENT HOME TO SIT DOWN.',size=70)],
'2a':[],
'2b':[SAY((.70,.24),"SOMEBODY'S\nBEEN CLEANING.",'s',66)],
'3a':[],
'4a':[SAY((.27,.25),'THEY TOOK\nTHE CHAIR.','c',62)],
'4b':[SAY((.68,.15),'DID YOU SEE WHICH\nWAY THEY WENT?','s',58)],
'4c':[SAY((.24,.25),'I HELD\nTHE DOOR.','c',66)],
'5a':[SAY((.30,.15),'THE COUCH WAS\nLAST SEEN HERE.','s',60)],
'5b':[DARK((.04,.15),'THE COUCH.',56)],
'6a':[SAY((.72,.22),'I NEVER LIKED\nTHAT COUCH.','w',64)],
'6b':[SAY((.27,.26),'THEN IT WAS\nA FAVOR.','s',70)],
'7a':[SAY((.25,.14),'THEY LEFT THE RUG.','w',54),SAY((.74,.15),'EVERYBODY HAS A LINE\nTHEY WON\'T CROSS.','s',54)],
'7b':[SAY((.25,.17),"I'LL WATCH\nTHE HOUSE.",'c',60)],
'8a':[cap((.085,.90),'SO WE WENT TO GET A COUCH.',size=72)],
'9a':[cap((.04,.05),'SOMEBODY HAD LEFT A TRAIL.',size=58)],
'9b':[SAY((.27,.17),'IT ONLY GOES\nONE WAY.','w',58),SAY((.72,.15),'THEY NEVER EXPECT YOU\nTO COME BACK.','s',52)],
'10a':[cap((.04,.05),'EVERYBODY WAS MEASURING THE SCENE.',size=54),cap((.62,.84),'PROFESSIONALS.',size=54)],
'10b':[SAY((.27,.15),'WRITE DOWN\nWHAT YOU WANT, DEAR.','w',54)],
'11a':[],
'11b':[],
'12a':[cap((.085,.07),'SOMEBODY LIVED HERE.',size=70),cap((.085,.885),'AND SOMEBODY HAD TAKEN THE FOURTH WALL.',size=62)],
'13a':[SAY((.68,.15),'FORTY COPIES OF\nTHE SAME BOOK.','s',58)],
'13b':[SAY((.25,.20),"THEY'RE BLANK.\nSOMEBODY GOT\nTO THEM FIRST.",'s',58)],
'14a':[],
'14b':[SAY((.72,.17),"HE'S HOME.",'s',60)],
'15a':[fx((.64,.24),'RIIIING!',230,rot=-6),TICK_('clock')],
'15b':[fx((.60,.20),'BANG!',280,rot=-7),hit(170)],
'16a':[fx((.68,.24),'SHLORP',150,rot=5)],
'16b':[SAY((.70,.20),'FIVE MORE MINUTES.','z',58)],
'16c':[SAY((.76,.24),'TAKE TEN.','s',66)],
'17a':[cap((.085,.07),'THEN WE FOUND THE BODIES.',size=78)],
'18a':[SAY((.32,.15),'SOMEBODY TOOK\nTHIS TABLE APART.','s',60)],
'18b':[onsheet(steps),SAY((.27,.17),'AND THEY DREW\nPICTURES OF IT.','s',60)],
'19a':[onsheet(steps)],
'20a':[SAY((.25,.20),'HE LOOKS\nHAPPY.','w',62),SAY((.77,.17),"NO HAIR. NO CLOTHES.\nHE WON'T GET FAR.",'s',50)],
'20b':[SAY((.27,.20),'AND HERE IS\nTHE WEAPON.','s',62)],
'21a':[SAY((.30,.14),'IT COMES WITH\nTHE TABLE, DEAR.','w',58)],
'21b':[SAY((.27,.24),'THEN THE TABLE\nKNEW ITS KILLER.','s',60)],
'22a':[SAY((.24,.19),'A LAMP?','w',56),SAY((.66,.16),'FOR QUESTIONING.','s',56)],
'22b':[SAY((.24,.18),'A BED?','w',56),SAY((.66,.15),'I LIKE TO SLEEP ON A CASE.','s',52)],
'22c':[SAY((.24,.18),'A CLOCK?','w',56),SAY((.68,.16),'I OWE SOMEBODY A CLOCK.','s',52)],
'23a':[],
'24a':[],
'25a':[SAY((.73,.17),"IT'S PERFECT.",'w',66)],
'25b':[SAY((.25,.17),'NO PRIORS.','s',66)],
'26a':[],
'27a':[],
'27b':[SAY((.25,.17),'OURS WAS\nUGLIER.','w',62),SAY((.62,.14),'MUCH.','s',66)],
'28a':[SAY((.72,.14),'DID YOU FIND\nEVERYTHING?','k',58)],
'28b':[SAY((.64,.16),'I ALWAYS DO.','s',66)],
'29a':[SAY((.26,.20),'DECLINED.','k',66)],
'29b':[SAY((.73,.24),'SEARCH IT\nAGAIN.','s',66)],
'29c':[SAY((.25,.25),"THERE'S NOTHING\nIN IT, SIR.",'k',60)],
'30a':[SAY((.27,.17),"THEN WHAT'S IT DOING\nIN MY WALLET?",'s',58)],
'30b':[SAY((.27,.84),"THAT'S LOITERING.",'s',72)],
'31a':[fx((.50,.17),'BANG!',470,rot=-7),hit(165)],
'32a':[fx((.30,.20),'SHLORP',140,rot=-5)],
'32b':[SAY((.27,.20),'SIR, THAT WAS\nYOUR CARD.','k',58)],
'32c':[SAY((.25,.20),'THAT WAS OUR\nONLY CARD.','w',58)],
'33a':[],
'34a':[cap((.04,.05),'SO WE WALKED THE WHOLE STORE BACKWARDS.',size=52)],
'34b':[SAY((.70,.15),"YOU'RE FREE TO GO.",'s',60)],
'35a':[SAY((.27,.17),'REST IN PIECES.','s',62)],
'35b':[fx((.62,.28),'RIIIING!',140,rot=-6),SAY((.30,.14),"THAT'S TEN.",'s',66)],
'36a':[cap((.085,.07),'SOME YOU HAVE TO LET GO\nWITH A WARNING.',size=70)],
'37a':[DARK((.04,.05),'THAT NIGHT.',54),SAY((.20,.32),'FIND\nANYTHING?','c',56),SAY((.72,.14),'A REASONABLE AMOUNT.','s',52)],
'37b':[SAY((.27,.17),"I'LL SEE\nMYSELF OUT.",'c',56),fx((.36,.58),'HOP',110,rot=-8),fx((.42,.76),'HOP',130,rot=5)],
'38a':[SAY((.25,.17),'YOU KEPT IT?','w',60),SAY((.75,.15),"IT'S EVIDENCE.",'s',60)],
'38b':[SAY((.26,.15),"IT'S A GOOD RUG.",'w',60)],
'39a':[SAY((.40,.33),'WHAT ARE WE\nGOING TO DO?','w',92),BOX('$0.00',118)],
}
from trim import at as AT
def cover(C): C.sfx(AT(1000,270),'SOME ASSEMBLY',318,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.sfx(AT(1000,560),'REQUIRED',318,rot=-3,fill=Wh,edge=K,halo=R,seed=4,jit=.07); C.text(AT(1000,780),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(AT(90,2620),'CHAPTER 19',size=74,dark=True)
FX={'00':[cover]}
