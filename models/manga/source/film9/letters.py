"""MARKET PRICE, chapter 9: every word, sound and impact line, panel by panel. Most words are the film's; the ones that are new are listed in COMIC-README.md. Places are shares of the panel, or the name of a point in the picture.
s Shrimp Detective, g w y burglars, d the man in the coat, e Chief Eel, k first officer, j second officer, n the noisy man."""
import math,random
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k); RAIN=lambda n,seed=1,**k:('rain',n,dict(seed=seed,**k))
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07,vert=True),**k}; return('sfx',at,t,size,k)
RUSH=lambda at,r0=420,r1=2300,n=110,fill=K,**k:('focus',at,r0,r1,n,dict(fill=fill,**{'seed':5,'wd':12,**k}))
TICK=lambda at,r0,r1,n=30,**k:('ticks',at,r0,r1,n,dict(fill=K,**{'wd':9,'sq':.62,**k}))
def star(r=95): return('burst','gun',r*.42,r*1.5,12,dict(core=R,w=6))
fall_=lambda i=0,**k:('trail',f'u{i}',dict(tip=f'm{i}',rim=f'r{i}',**k))      # speed lines behind something that falls
def bangs(*x,lines=K,r0=520): return [RUSH('gun',r0,3000,130,lines,seed=4,wd=17),star(),*x]
def shake(at,n=3,gap=26,l=190,flip=1,fill=K,w=7,ang=0):      # curved strokes beside something that trembles or moves up and down
    def go(C,W_,H_,PT):
        x0,y0=at[0]*W_,at[1]*H_
        for i in range(n):
            q=[]; h=l*(1-.22*i)
            for j in range(13): u=j/12*2-1; dx,dy=flip*(i*gap+18*(1-u*u)),u*h/2; c,s=math.cos(ang),math.sin(ang); q.append(((x0+dx*c-dy*s)*C.k,(y0+dx*s+dy*c)*C.k))
            C.d.line(q,fill=fill,width=int(w*C.k),joint='curve')
    return('fn',go)
def wave(at,r0,step=230,n=5,w=30,fill=K,edge=Wh,ry=1.,a0=0,a1=360,seed=3):      # the BANG itself: rings, each one thinner than the last
    def go(C,W_,H_,PT):
        r=random.Random(seed); x0,y0=at[0]*W_,at[1]*H_
        for i in range(n):
            q=[]; R_=r0+step*i*(1+.12*i); ph=r.uniform(0,6)
            for j in range(181): a=math.radians(a0+(a1-a0)*j/180); k=1+.012*math.sin(a*9+ph)+.008*math.sin(a*23+ph); q.append(((x0+R_*k*math.cos(a))*C.k,(y0+R_*k*ry*math.sin(a))*C.k))
            t=w*(1-i/(n+1.5)); C.d.line(q,fill=edge,width=int((t+16)*C.k),joint='curve'); C.d.line(q,fill=fill,width=int(t*C.k),joint='curve')
    return('fn',go)
def lab(at,t,to):      # a word in his own hand, and a line to the thing
    def go(C,W_,H_,PT):
        a,c=(at[0]*W_,at[1]*H_),(to[0]*W_,to[1]*H_)
        for f,w in((Wh,22),(K,7)): C.d.line([(a[0]*C.k,a[1]*C.k),(c[0]*C.k,c[1]*C.k)],fill=f,width=int(w*C.k))
        C.text(a,t,'talk',58,K,stroke=14,sfill=Wh)
    return('fn',go)
def GLOOM(n=95,seed=4):      # the blood leaves his face: upright strokes over the top of the picture and his forehead, longer at the sides
    def go(C,W_,H_,PT):
        r=random.Random(seed)
        for i in range(n):
            x=(i+r.uniform(.1,.9))/n; l=(.20+.42*abs(x-.55)**.8*1.6+r.uniform(-.05,.07))*H_; w=r.uniform(4,10); C.d.polygon([(( x*W_-w)*C.k,-9),((x*W_+w)*C.k,-9),((x*W_)*C.k,l*C.k)],fill=K)
    return('fn',go)
def BROW(a,m,b,t):      # one brow from its thick inner end a over m to its thin outer end b
    def go(C,W_,H_,PT):
        Q=[tuple((1-u)**2*p+2*u*(1-u)*(2*q-(p+r)/2)+u*u*r for p,q,r in zip(a,m,b)) for u in[i/24 for i in range(25)]]; Q=[(x*W_,y*H_) for x,y in Q]; U=[];D=[]; r=random.Random(3)
        for i,(x,y) in enumerate(Q):
            x0,y0=Q[max(0,i-1)]; x1,y1=Q[min(24,i+1)]; l=math.hypot(x1-x0,y1-y0); n=(-(y1-y0)/l,(x1-x0)/l); w=t*(1-.86*(i/24)**1.6)*(.62 if i==0 else 1)*r.uniform(.86,1.1); U.append(((x+n[0]*w)*C.k,(y+n[1]*w)*C.k)); D.append(((x-n[0]*w)*C.k,(y-n[1]*w)*C.k))
        C.d.polygon(U+D[::-1],fill=K)
    return('fn',go)
def CREASE(*q,w=7):      # thin bent strokes: from, bend, to
    def go(C,W_,H_,PT):
        for a,m,b in q:
            P=[tuple((1-u)**2*p+2*u*(1-u)*(2*o-(p+r)/2)+u*u*r for p,o,r in zip(a,m,b)) for u in[i/16 for i in range(17)]]; C.d.line([(x*W_*C.k,y*H_*C.k) for x,y in P],fill=K,width=max(1,int(w*C.k)),joint='curve')
    return('fn',go)
def SWEAT(*q):      # drops that fly off him: x, y, size
    def one(x,y,z):
        def go(C,W_,H_,PT):
            P=[(x*W_+z*.42*math.sin(a)*math.sin(a/2)**1.5,y*H_-z*.9*math.cos(a)*-1) for a in[2*math.pi*i/40 for i in range(41)]]; C.d.polygon([(a*C.k,b_*C.k) for a,b_ in P],fill=Wh); C.d.line([(a*C.k,b_*C.k) for a,b_ in P],fill=K,width=int(8*C.k),joint='curve')
        return('fn',go)
    return[one(*a) for a in q]
L={
'0a':[],
# ---- 1. a different city
'1a':[cap((.09,.075),'I CAME BACK...',size=66)],
'1b':[cap((.06,.80),'...TO A DIFFERENT CITY.',size=52)],
'1c':[jp((.13,.30),'ダダダ',130)],
'3a':[b((.27,.15),'GIVE ME\nYOUR SACK!','g',kind='shout',size=72,tail=.4)],
'3b':[b((.27,.80),'NO, GIVE ME\nYOUR SACK!','w',kind='shout',size=58,tail=.35)],
'3c':[jp((.47,.43),'……',110,jit=0)],
'4a':[jp((.93,.44),'スッ',130)],
'4b':[],
'4c':[b((.27,.17),'PLEASURE.','g',size=60,tail=.4)],
'4d':[b((.70,.84),'LIKEWISE.','w',size=60,tail=.4)],
'5a':[cap((.05,.05),'THE LAW WAS GONE.',size=62)],
'5b':[cap((.045,.08),'SO WAS THE\nSPAGHETTI.',size=62)],
'5c':[b((.77,.72),"THAT'S PER\nNOODLE.",'s',size=62,tail=.4)],
'6a':[b((.22,.30),'PSST.','d',size=74,tail=.4)],
'6b':[b((.27,.13),'SPAGHETTI?','d',size=78,tail=.4),jp((.90,.20),'バサッ',190)],
'7a':[b((.21,.16),'HOW MUCH?','s',size=62,tail=.4)],
'7b':[b((.42,.84),'HOW MUCH\nHAVE YOU GOT?','d',size=50,tail=.35)],
'7c':[lab((.17,.30),'LINT',(.40,.50)),lab((.83,.82),'BUTTON',(.60,.55))],
'7d':[b((.23,.30),"I'LL TAKE\nTHE BUTTON.",'d',size=62,tail=.4)],
# ---- 2. the chief
'8a':[cap((.05,.05),'ONE BUTTON. ONE NOODLE.',size=58),cap((.05,.74),'I WENT TO SEE THE CHIEF.',size=58)],
'8b':[b((.68,.15),'ONE NIGHT!','e',kind='shout',size=76,tail=.35)],
'9a':[b((.35,.17),'YOU WERE GONE\nONE NIGHT!','e',kind='shout',size=76,tail=.35)],
'9b':[],
'9c':[b((.50,.86),'COULD BE A\nCOINCIDENCE.','s',size=52,tail=.35)],
'10a':[b((.29,.12),'WE CHECKED EVERYBODY\nYOU EVER SHOT...','e',size=56,tail=.4)],
'10b':[jp((.13,.24),'ツル',130)],
'10c':[fx((.42,.88),'SLUUURP',170,rot=-6,fill=Wh)],
'11a':[jp((.92,.46),'チュル',110)],
'11b':[b((.24,.18),'THEY DID IT.','e',size=76,tail=.4),b((.72,.88),'ALL OF THEM.','e',size=64,tail=.35)],
'11c':[jp((.90,.46),'ゴクン',110)],
'12a':[b((.70,.16),'THE MIME?','s',size=54,tail=.4)],
'12b':[b((.38,.86),'ARSON.','e',size=66,tail=.4)],
'12c':[jp((.92,.24),'メラ メラ',130,fill=R,halo=Wh)],
'13a':[b((.74,.26),'THE LIBRARIAN?','s',size=62,tail=.4)],
'13b':[b((.80,.10),'GUNS.',(.99,.02),size=84,tail=.25),jp((.10,.30),'シーッ',150)],
'14a':[b((.72,.20),'THE MAN WITH\nTHE BREAD?','s',size=60,tail=.4)],
'14b':[jp((.13,.32),'……',95,jit=0)],
'14c':[b((.27,.16),'NO.','e',size=72,tail=.4)],
'14d':[b((.76,.20),'THAT WAS\nJUST BREAD.',(.99,.05),size=60,tail=.25)],
'15a':[b((.66,.13),'AND THE SPAGHETTI\nFED THE WHOLE CITY.','e',size=58,tail=.4)],
'15b':[b((.24,.22),'YOU ATE\nTHEM?','s',size=78,tail=.35)],
'15c':[b((.27,.24),"WE DON'T TALK\nABOUT IT.",'e',size=54,tail=.4)],
# ---- 3. the square
'16a':[fx((.50,.14),'WOOHOO!',400,rot=-5),b((.66,.86),'LOUDER!','n',kind='shout',size=110,tail=.25),jp((.09,.46),'ドドドド',210,grow=.3)],
'17a':[b((.27,.13),'STAY BACK!','k',kind='shout',size=72,tail=.4)],
'17b':[b((.40,.84),"I'VE GOT\nA NOODLE!",'k',kind='shout',size=54,tail=.25)],
'17c':[jp((.88,.24),'ジュル',110)],
'18a':[jp((.55,.24),'スッ',120)],
'18b':[fx((.25,.80),'SLURP!',230,rot=-7)],
'18c':[b((.76,.72),'YUMMY!','g',kind='shout',size=84,tail=.4)],
'19a':[jp((.90,.40),'シーン',120,jit=.02)],
'19b':[b((.36,.12),'SHRIMP DETECTIVE!','k',kind='shout',size=60,tail=.4),b((.64,.89),'DID YOU GET THE BULLETS?','k',size=58,tail=.25)],
'20a':[b((.76,.72),'ONE.','s',size=90,tail=.4)],
'20b':[b((.32,.15),'ONE?','k',size=80,tail=.4)],
'20c':[b((.50,.86),'WHO WON?','j',kind='shout',size=66,tail=.35)],
'21a':[cap((.09,.075),'ONE BULLET.',size=74),cap((.09,.135),'FOUR HUNDRED CRIMES.',size=74),cap((.66,.83),'AND HIM.',size=84)],
'22a':[],
'22b':[fx((.24,.24),'BOOM BOOM',150,rot=-6,fill=Wh)],
'22c':[cap((.05,.16),'THEN I HAD AN IDEA.',size=66)],
# ---- 4. the stage
'23a':[jp((.92,.24),'ピタッ',150)],
'23b':[b((.24,.16),'OH, HI.','n',size=74,tail=.4),b((.74,.86),'IS IT THE NOISE?','n',size=62,tail=.35)],
'24a':[b((.72,.80),'HOW LOUD\nDOES IT GO?','s',size=72,tail=.4)],
'24b':[],'24c':[],
'24d':[BROW((.505,.372),(.43,.386),(.355,.414),11),BROW((.612,.376),(.69,.392),(.775,.422),11),],
'25a':[GLOOM(),BROW((.492,.322),(.410,.346),(.312,.383),38),BROW((.578,.348),(.662,.379),(.745,.434),38),CREASE(((.520,.318),(.526,.334),(.518,.350)),((.548,.322),(.542,.340),(.549,.356)),((.355,.452),(.400,.462),(.445,.452)),((.600,.487),(.640,.498),(.690,.487))),*SWEAT((.86,.40,96),(.16,.46,84),(.13,.60,64),(.84,.60,70)),shake((.10,.52),4,30,420,flip=1,w=9),shake((.93,.60),4,30,420,flip=-1,w=9),jp((.91,.55),'ガーン',250),b((.30,.085),"NOBODY'S EVER...",'n',size=78,tail=.2),b((.68,.915),'...ASKED ME THAT.','n',size=84,tail=.25)],
'26a':[b((.24,.84),"LET'S FIND OUT.",(-.02,.60),size=58,tail=.3)],
'26b':[fx((.20,.62),'CLICK.',170,rot=6,fill=Wh)],
'26c':[fx((.76,.25),'CLACK!',270,rot=-6)],
'27a':[('flash','mic',330,520,17,5,Wh,Wh),RUSH('mic',470,2600,120,fill=Wh,seed=7,wd=13),jp((.40,.20),'スッ',150)],
'27b':[b((.34,.13),"THERE'S BEEN...",'s',size=60,tail=.4),b((.42,.88),'...A NOISE COMPLAINT.','s',size=56,tail=.3)],
'27c':[],
'28a':bangs(fx((.50,.84),'BANG!',760,rot=-7),jp((.86,.17),'ドンッ',300)),
# ---- 5. the loudest bang there is
'29a':[wave((.515,.50),430,step=265,n=6,w=34,fill=Wh,edge=K,ry=.92),jp((.12,.80),'ドドドド',170)],
'30a':[RUSH((.60,.50),600,2600,130,seed=6,wd=17),jp((.90,.22),'ドロッ',180)],
'30b':[jp((.13,.22),'ドロ ドロ',110)],
'30c':[fx((.32,.17),'PLOP. PLOP.',110,rot=-5),TICK((.5,.62),420,600,26)],
'31a':[b((.26,.16),'GIVE ME BACK\nMY SACK!','g',kind='shout',size=54,tail=.3),b((.78,.80),'WHICH ONE?','w',size=54,tail=.35)],
'31b':[RUSH((.55,.50),620,2600,140,seed=6,wd=17),jp((.92,.24),'ドロッ',180)],
'31c':[fx((.24,.24),'PLOP.',150,rot=-6),fx((.78,.24),'PLOP.',150,rot=5)],
'32a':[wave((.5,1.12),560,step=250,n=7,w=36,fill=Wh,edge=K,ry=.72,a0=200,a1=340)],
# ---- 6. quiet
'33a':[jp((.92,.30),'シーン',160,jit=.02),cap((.09,.075),'IT RAINED THAT NIGHT.',size=62)],
'33b':[],
'33c':[b((.40,.86),'YUMMY!','k',size=74,tail=.35)],
'34a':[b((.24,.22),'THAT WAS...','n',size=66,tail=.4)],
'34b':[jp((.92,.40),'……',110,jit=0)],
'34c':[b((.72,.80),'...A LITTLE LOUD.','n',size=66,tail=.4)],
'35a':[b((.24,.17),'SHHH.','s',size=150,tail=.35)]}
# places on whole pages are written for a 2000 x 2900 sheet; at() puts them on the print page
def title(C):
    C.sfx(at(1000,2500),'MARKET PRICE',345,rot=-3,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2760),'A SHRIMP DETECTIVE MYSTERY','talk',64,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,320),'MARKET PRICE',345,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,560),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 9',size=74,dark=True)
def end(C):
    (x0,y0),(x1,y1)=at(210,2590),at(1790,2860); C.d.rectangle([v*C.k for v in(x0,y0,x1,y1)],fill=Wh,outline=K,width=6*C.k)
    C.text(at(1000,2670),'From the mind of Ken Wheadon,\nThe Wonderful Town of Cranberry Hills','talk',52,K,gap=1.2); C.text(at(1000,2800),'Motion capture data from mocap.cs.cmu.edu,\ncreated with funding from NSF EIA-0196217.','talk',34,K,gap=1.25)
FX={'02':[title],'00':[cover],'35':[end]}
