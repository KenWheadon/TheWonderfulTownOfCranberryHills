"""FLIPPED, chapter 22: every word, sound and drawn line, panel by panel. The tools are those of the chapters before. s Shrimp Detective, w Salandra, b Brenda, dad and kid of the crab family, f Mr. Finley"""
import math,random,numpy as np
from letters21b import *
def arc(a='p0',b_='p',n=3,bend=.35):
    """the way it went: lines from the spatula up to it"""
    def f(C,w,h,PT):
        if a in PT and b_ in PT:
            (x0,y0),(x1,y1)=PT[a][:2],PT[b_][:2]; L=math.hypot(x1-x0,y1-y0); nx,ny=-(y1-y0)/L,(x1-x0)/L
            for i in range(n):
                o=(i-(n-1)/2)*L*.13; P=[(x0+nx*o+(x1-x0)*t+nx*bend*L*.5*math.sin(math.pi*t),y0+ny*o+(y1-y0)*t+ny*bend*L*.5*math.sin(math.pi*t)) for t in np.linspace(.18+.05*abs(i-1),.74-.05*abs(i-1),14)]; C.d.line([(p*C.k,q*C.k) for p,q in P],fill=K,width=max(2,int(9*C.k)),joint='curve')
    return('fn',f)
L={
'0a':[],
'1a':cap2((.085,.06),'THERE WAS ONE JOB LEFT','IN BURGERS.'),
'2a':[SAY((.72,.15),'THE BANK OWNS THIS\nPLACE NOW, HON.','b',52)],
'2b':[SAY((.27,.22),'WHO OWNS\nTHE BANK?','s',60)],
'2c':[SAY((.27,.22),'BURGERS.','b',64)],
'3a':[SAY((.72,.12),"YOU'RE FOUR HUNDRED\nAND FIFTY SHORT.",'b',56)],
'4a':[SAY((.70,.14),"HERE'S YOUR HAT.",'b',56)],
'4b':[SAY((.24,.15),'I HAVE\nA HAT.','s',56),SAY((.75,.17),'NOW YOU\nHAVE TWO.','b',58)],
'5a':cap2((.085,.06),'FOUR HUNDRED AND FIFTY SUSPECTS.','THEY ALL LOOKED GUILTY.'),
'6a':[SAY((.24,.20),'TALK.','s',72)],
'6b':[fx((.72,.26),'TSSS',120,rot=-5)],
'6c':[SAY((.77,.18),"I'VE GOT\nALL NIGHT.",'s',62)],
'7a':[fx((.24,.26),'TSSSSSS',120,rot=-6)],
'7b':[cap((.06,.08),"HE WOULDN'T FLIP.",size=62)],
'8a':[SAY((.73,.17),'YOU LOOK TIRED.\nCHEESE?','s',56)],
'8b':[YELL((.25,.22),'CHEESE IS\nFOR TALKERS!','s',60)],
'8c':[fx((.72,.26),'TSSS',110,rot=-5)],
'9a':[SAY((.60,.13),'YOUR FRIEND OVER THERE\nTOLD US EVERYTHING.','s',52)],
'9b':[cap((.06,.08),'HIS FRIEND HAD NOT.',size=60)],
'10a':cap2((.085,.06),'BY NINE THE WHOLE LINE','HAD GONE BLACK.'),
'11a':[SAY((.27,.14),'ONE BURGER, PLEASE.\nFOR THE FOUR OF US.','dad',50)],
'11b':[SAY((.27,.24),"THAT'S MINUS\nTEN DOLLARS.",'s',58)],
'11c':[SAY((.27,.24),"WE DON'T HAVE MINUS\nTEN DOLLARS.",'dad',52)],
'12a':[SAY((.66,.13),'YOU DO NOW.','s',64)],
'12b':[SAY((.30,.16),'CAN WE\nHAVE TWO?','kid',62)],
'13a':cap2((.085,.06),'THEY HAD SIXTY-ONE.',"THEY'D NEVER HAD SO MUCH MONEY."),
'14a':[cap((.06,.07),"I'D FED A FAMILY.",size=60)],
'14b':[cap((.06,.09),"I HADN'T FLIPPED ANYBODY.",size=60)],
'15a':[SAY((.27,.14),"IT'S CLOSING TIME,\nDEAR.",'w',56)],
'15b':[SAY((.73,.20),'NOT UNTIL\nSOMEBODY TALKS.','s',58)],
'16a':[SAY((.27,.15),"YOU'RE ASKING\nTHEM TOO HARD.",'w',56)],
'16b':[SAY((.27,.20),"THAT'S HOW\nI ASK.",'s',64)],
'17a':[SAY((.26,.17),'TRY THIS.','w',62)],
'17b':[SAY((.27,.20),'WHAT\nIS IT?','s',62)],
'17c':[SAY((.74,.20),"IT'S FOR GETTING\nUNDER PEOPLE, DEAR.",'w',52)],
'18a':[],
'18b':[SAY((.33,.15),"YOU DON'T HAVE TO\nSAY ANYTHING.",'s',54)],
'19a':[arc()],
'20a':[fx((.25,.28),'FLOP',150,rot=-6)],
'20b':[],
'20c':[SAY((.73,.15),'HE FLIPPED.','s',62)],
'21a':[arc(),SAY((.72,.17),"NOBODY'S MAD.",'s',54)],
'21b':[arc(),SAY((.27,.17),'TAKE YOUR TIME.','s',54)],
'21c':[arc(),SAY((.27,.17),'YOU TOO, BIG GUY.','s',54)],
'22a':[cap((.085,.06),'THEN THEY ALL WANTED TO.',size=70)],
'23a':[],
'24a':[],'24b':[],
'24c':[],
'25a':[SAY((.27,.15),"THAT'S THE\nFIRST ONE.",'w',56)],
'25b':[SAY((.30,.13),'I WAS HARD\nON YOU.','s',58)],
'26a':[arc()],
'27a':[],
'27b':[SAY((.73,.14),"YOU'RE AT ZERO, HON.",'b',56)],
'28a':[fx((.30,.18),'DING',140,rot=6)],
'28b':[SAY((.27,.20),"WE'RE CLOSED.",'s',62)],
'29a':[],
'30a':[FIN((.27,.15),"YOU'RE GOOD\nWITH HEAT.",size=58)],
'30b':[SAY((.77,.20),'I WAS JUST\nNICE TO IT.','s',58)],
'30c':[FIN((.73,.24),'COME AND\nSEE ME.',size=64)],
'31a':[SAY((.24,.14),'WHAT DOES\nIT SAY?','w',58)],
'31b':[SAY((.76,.16),'I ONLY GOT\nTHE "B".','s',60)],
'32a':[SAY((.26,.14),'NO MORE DEBT.','w',58)],
'32b':[SAY((.27,.20),'NO MORE\nBURGERS.','s',60)],
'33a':[SAY((.25,.15),'WE HAVE\nNOTHING.','w',66),SAY((.74,.23),"NOTHING'S\nGREAT.",'s',66),BOX('$0.00',112,(.62,.868))],
}
from trim import at as AT
def cover(C): C.sfx(AT(1000,370),'FLIPPED',500,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(AT(1000,665),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(AT(90,2620),'CHAPTER 22',size=74,dark=True)
FX={'00':[cover]}
