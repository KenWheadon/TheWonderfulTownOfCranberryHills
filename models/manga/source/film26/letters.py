"""OPEN HOUSE, chapter 26: every word, sound and drawn line, panel by panel. The tools are those of the chapters before. s Shrimp Detective, w Salandra, dad, mum, teen and kid of the crab family"""
import math,random
from letters25b import *
def feel(D,x,y,k,wd=.016,col=K):
    """two long feelers"""
    for s in(-1,1): D.line([(x+s*k*(.10+.50*t**1.4),y-k*.62*math.sin(t*2.3)) for t in[i/12 for i in range(13)]],wd,col)
def shrimp_(D,x,y,k,hat=1.,gun=0,tip='r'):
    """a shrimp as a child draws one. x, y: the top of the head under the hat; k: how tall"""
    w=.020; D.poly([(x-.13*k,y),(x+.13*k,y),(x+.15*k,y+.22*k),(x+.12*k,y+.55*k),(x+.05*k,y+.80*k),(x-.05*k,y+.80*k),(x-.12*k,y+.55*k),(x-.15*k,y+.22*k)],Wh,w,R)
    for i in range(3): D.line([(x-.13*k,y+(.36+.13*i)*k),(x+.12*k,y+(.38+.13*i)*k)],w*.7,R)
    for s in(-1,1): D.line([(x+s*.06*k,y+.80*k),(x+s*.09*k,y+k)],w,R); D.ring((x+s*.055*k,y+.13*k),.014,K,.001)
    D.line([(x-.05*k,y+.20*k),(x,y+.225*k),(x+.05*k,y+.20*k)],w*.7,K); feel(D,x,y-.10*k*hat,k*.55,w*.8,R)
    D.poly([(x-.13*k*hat,y-.01*k),(x-.10*k*hat,y-.20*k*hat),(x+.10*k*hat,y-.20*k*hat),(x+.13*k*hat,y-.01*k)],K,w*.5); D.line([(x-.25*k*hat,y+.01*k),(x+.25*k*hat,y-.01*k)],w*(2.2 if k>.4 else 1.3),K)
def crayon_(D):
    shrimp_(D,.34,.42,.62); shrimp_(D,.72,.77,.29,1.45); D.line([(.44,.63),(.54,.58)],.022,R); D.line([(.53,.585),(.72,.555)],.034,K); D.line([(.56,.58),(.565,.64)],.028,K); [D.line([(.75,.55+.03*i),(.86+.03*(i%2),.52+.045*i)],.010,R) for i in(-1,0,1)]
    D.line([(.43,.68),(.55,.84),(.645,.90)],.018,R); D.line([(.80,.89),(.88,.84)],.015,R); D.line([(.03,1.075),(.28,1.06),(.62,1.08),(.97,1.065)],.014,K); [D.line([(.06+.07*i,1.07),(.07+.07*i,1.03)],.009,K) for i in range(14)]
    D.ring((.84,.16),.075,Wh,.014); [D.line([(.84+.10*math.cos(a),.16+.10*math.sin(a)),(.84+.14*math.cos(a),.16+.14*math.sin(a))],.012,R) for a in[2*math.pi*i/9 for i in range(9)]]
CREAK=lambda x,y,z=170,r=-5,t='CREAK':fx((x,y),t,z,rot=r,fill=Wh,edge=K)
def many(z=150):
    return('fn',lambda C,w,h,PT:[C.burst(PT[k][:2],z*.35*(1+.15*(i%3)),z*(1+.15*(i%3)),11,3+i,Wh,K,7,core=R) for i,k in enumerate(k for k in PT if re_(k))])
re_=lambda k:len(k)==2 and k[0]=='h' and k[1].isdigit()
L={
'0a':[],
'1a':cap2((.085,.06),'THE SIGN SAID OPEN HOUSE.',"IT WASN'T. YET."),
'2a':[Bc((.72,.13),"COME IN.\nIT'S OPEN.",'dad',58)],
'2b':[Bc((.72,.20),'NOT YET.','s',64)],
'3a':[Bc((.70,.16),'WHO LIVED HERE\nBEFORE YOU?','s',54)],
'3b':[Bc((.22,.22),'SOMEBODY\nELSE.','dad',58)],
'3c':[Bc((.79,.16),"THAT'S WHAT\nTHEY ALL SAY.",'s',48)],
'4a':cap2((.085,.06),'A HOUSE REMEMBERS EVERYTHING.','YOU JUST HAVE TO OPEN IT.'),
'5a':[Bc((.17,.18),'NOTHING.','s',58)],
'5b':[Bc((.17,.18),'NOTHING.','s',58)],
'5c':[Bc((.17,.18),'COOKIES.','s',58)],
'6a':[fx((.74,.20),'CRACK!',230,rot=-8)],
'6b':[Bc((.70,.14),'THAT WAS\nA GOOD FLOOR.','dad',56)],
'7a':[RIP(.80,.20)],
'7b':[RIP(.80,.20,210,6)],
'7c':[RIP(.22,.84,220,-8),Bc((.72,.16),'THAT WAS\nA GOOD WALL.','dad',52)],
'8a':cap2((.085,.06),'SOMEBODY IN THIS HOUSE','HAD BEEN GETTING TALLER.'),
'9a':[cap((.05,.07),'HE STARTED SMALL.',size=58)],
'9b':[cap((.05,.06),'THEN HE GOT TO MY HEIGHT.',size=58),cap((.05,.87),'AND STOPPED.',size=58)],
'10a':[Bc((.30,.14),'DOES HE REMIND YOU\nOF ANYBODY?','w',52)],
'10b':[Bc((.28,.20),'HE HAD FEELERS.\nTHAT NARROWS\nIT DOWN.','s',50)],
'11a':[onsheet(crayon_),cap((.085,.06),'THE SUSPECT COULD DRAW.',size=72)],
'12a':[onsheet(crayon_),Bc((.66,.13),'TWO OF THEM.\nONE GUN.','s',54)],
'12b':[onsheet(crayon_),Bc((.27,.14),"AND WHO'S THE\nSMALL ONE?",'w',54),Bc((.74,.17),'THE\nACCOMPLICE.','s',54)],
'13a':[Bc((.70,.17),'WE NEVER FOUND\nTHE SWITCH.','dad',56)],
'13b':[fx((.60,.44),'CLICK',150,rot=-6,fill=Wh,edge=K),Bc((.66,.10),'HOW DID YOU KNOW?','dad',50),Bc((.17,.26),'INSTINCT.','s',54)],
'14a':[],
'14b':[CREAK(.25,.80,190),Bc((.68,.13),'EVERYBODY SKIPS\nTHAT ONE.','s',54)],
'15a':[Bc((.30,.10),"IT'S HIDING\nSOMETHING.",'s',62),Bc((.73,.15),"IT'S A WALL.",'dad',62)],
'16a':[fx((.40,.15),'BANG!',430,rot=-6),hit(170)],
'17a':[YELL((.50,.13),'AGAIN!','kid',84)],
'17b':[Bc((.68,.13),'THAT ONE WAS\nLOAD-BEARING.','dad',54)],
'18a':[Bc((.30,.10),"YOU'VE SEEN A LOT.",'s',62)],
'19a':[CREAK(.62,.18,190,-5,'CREEEEAK')],
'19b':[Bc((.70,.16),"IT'S SETTLING.",'dad',56)],
'19c':[Bc((.72,.20),'NO DEALS.','s',62)],
'20a':[Bc((.72,.14),'WHO ARE YOU\nCOVERING FOR?','s',54)],
'20b':[Bc((.72,.14),'NOT THE FRONT.','dad',58)],
'21a':[many(105),fx((.30,.10),'BANG!',290,rot=-8),fx((.72,.17),'BANG!',330,rot=6),fx((.27,.25),'BANG!',250,rot=-4)],
'22a':[cap((.085,.06),'NOW IT WAS AN OPEN HOUSE.',size=72)],
'23a':[Bc((.70,.14),'THAT WAS\nA GOOD HOUSE.','dad',56)],
'23b':[Bc((.72,.16),"IT DIDN'T\nSAY A WORD.",'s',56)],
'24a':[Bc((.66,.13),'ARE YOU LOOKING FOR\nTHE LADY BEFORE US?','mum',50)],
'24b':[Bc((.28,.19),'WE STILL GET\nHER MAIL.','mum',56)],
'25a':[Bc((.72,.20),'I HAD ASKED\nTHE WALLS.','s',56)],
'25b':[Bc((.68,.13),'YOU COULD HAVE\nASKED ME.','mum',56)],
'26a':[],'26b':[],'26c':[],
'27a':[Bc((.72,.13),'WHAT DOES\nIT SAY?','s',58)],
'27b':[Bc((.72,.20),'WHERE\nSHE LIVES.','w',58)],
'28a':[Bc((.27,.09),'IS THAT\nSPAGHETTI?','kid',66),Bc((.73,.20),'WASH\nYOUR CLAWS.','mum',66)],
'29a':[Bc((.70,.11),'THIS IS\nA GOOD WALL.','dad',66)],
'30a':[Bc((.30,.13),"I'LL PAY FOR\nTHE FRONT.",'s',56)],
'30b':[Bc((.27,.20),'KEEP IT.\nWE LIKE\nTHE VIEW.','dad',56)],
'31a':[Bc((.62,.07),'WHO IS SHE?','s',66),Bc((.25,.19),"YOU'LL\nKNOW HER.",'w',66)],
'32a':[Bc((.70,.13),'YOUR THUMB IS\nON THE NAME.','s',54)],
'32b':[Bc((.72,.20),'I KNOW,\nDEAR.','w',60)],
'33a':[cap((.085,.06),'WE HAD AN ADDRESS.',size=76)],
}
from trim import at as AT
def cover(C): C.sfx(AT(1000,290),'OPEN',430,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.sfx(AT(1000,600),'HOUSE',430,rot=-3,fill=Wh,edge=K,halo=R,seed=4,jit=.07); C.text(AT(1000,850),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(AT(90,2620),'CHAPTER 26',size=74,dark=True)
FX={'00':[cover]}
