"""THE CUT: every word, sound and impact line, panel by panel. Places are shares of the panel, or the name of a point in the picture. h Shrimp, d the dealer, b the boss, g the big one, k the small one, m the tourist."""
import math,random
from PIL import Image,ImageDraw
from trim import at,PW,PH
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k)
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07),**k}; return('sfx',at,t,size,k)
def bang(word,at,size,rot,ja,jat,js,n=130,r0=330,r1=2300,burst=95,lines=K,**k):
    return [('focus','hit',r0,r1,n,dict(fill=lines,seed=4,wd=17)),('burst','gun',burst*.42,burst*1.5,12,dict(core=R,w=6)),jp(jat,ja,js,vert=True,seed=7),fx(at,word,size,rot=rot,**k)]
LINES=lambda at,r0=420,n=110,**k:('focus',at,r0,2600,n,dict(fill=Wh,seed=5,wd=12,**k))
fall_=lambda i,**k:('trail',f'u{i}',dict(tip=f'm{i}',rim=f'r{i}',**k))      # speed lines behind something that falls
def card(C,x,y,z,a,tilt,seed):
    r=random.Random(seed); c,s=math.cos(a),math.sin(a); f=lambda u,v:((x+z*(u*c*tilt-v*s))*C.k,(y+z*(u*s*tilt+v*c))*C.k); q=lambda k:[f(u*k,v*k) for u,v in((-.36,-.5),(.36,-.5),(.36,.5),(-.36,.5))]; back=r.random()<.35
    C.d.line(q(1)+q(1)[:2],fill=K,width=int(z*.05*C.k),joint='curve'); C.d.polygon(q(1),fill=Wh)
    if back: C.d.polygon(q(.84),fill=R); C.d.polygon([f(0,-.22),f(.14,0),f(0,.22),f(-.14,0)],fill=Wh)
    else:
        co=R if r.random()<.5 else K; S=lambda g,ox,oy,m:C.d.polygon([f(ox+u*m,oy+v*m) for u,v in g],fill=co); dia=[(0,-1),(.7,0),(0,1),(-.7,0)]; hz=[(16*math.sin(t/8)**3/16,-(13*math.cos(t/8)-5*math.cos(t/4)-2*math.cos(3*t/8)-math.cos(t/2))/16) for t in range(51)]; spd=[(u,-v) for u,v in hz]+[(.0,.3),(.35,1.1),(-.35,1.1),(0,.3)]
        g=r.choice([dia,hz] if co==R else [spd]); S(g,0,0,.17); S(g,-.24,-.37,.07); S(g,.24,.37,.07)
def cards(C,w,h,PT):
    """a storm of cards that gets bigger towards the reader; the faces stay clear"""
    r=random.Random(5); F=[PT[k] for k in 'dbgk' if k in PT]
    for i in range(46):
        a=r.uniform(0,6.283); d=r.uniform(.22,1.)**.8; x,y=w*.5+math.cos(a)*d*w*.62,h*.46+math.sin(a)*d*h*.62; z=60+d**2.4*430
        if any(math.hypot(x-f[0],y-f[1]+h*.02)<w*.085+z*.45 for f in F): continue
        for g in range(3): l=z*(.55+.25*g); o=(g-1)*z*.22; c,s=math.cos(a),math.sin(a); C.d.line([((x-c*z*.3-s*o)*C.k,(y-s*z*.3+c*o)*C.k),((x-c*(z*.3+l)-s*o)*C.k,(y-s*(z*.3+l)+c*o)*C.k)],fill=Wh,width=int(max(3,z*.018)*C.k))
        card(C,x,y,z,r.uniform(0,6.283),r.uniform(.35,1),i)
def past(n,seed,keep,r0,flat=.9):
    """cards that whip past somebody: at the edges only, with streaks"""
    def go(C,w,h,PT):
        r=random.Random(seed); kx,ky=PT[keep][:2] if isinstance(keep,str) else (keep[0]*w,keep[1]*h)
        for i in range(n):
            a=r.uniform(0,6.283); d=r.uniform(r0,1.15); x,y=kx+math.cos(a)*d*w*.62,ky+math.sin(a)*d*h*.62; z=70+d**2*250; c,s=math.cos(a),math.sin(a)
            for g in range(3): o=(g-1)*z*.24; q=z*.35; l=z*(.8+.3*g); C.d.line([((x-c*q-s*o)*C.k,(y-s*q+c*o)*C.k),((x-c*(q+l)-s*o)*C.k,(y-s*(q+l)+c*o)*C.k)],fill=Wh,width=int(max(3,z*.02)*C.k))
            card(C,x,y,z,r.uniform(0,6.283),r.uniform(.35,flat),i+seed)
    return('fn',go)
def bill(C,w,h,PT):        # the banknote he holds out, right under your nose
    x,y,a=w*.50,h*.80,-.12; W,H=h*.40,h*.19; c,s=math.cos(a),math.sin(a); f=lambda u,v:((x+u*W*c-v*H*s)*C.k,(y+u*W*s+v*H*c)*C.k); q=lambda m,n:[f(u*m,v*n) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))]
    C.d.polygon(q(1,1),fill=Wh); C.d.line(q(1,1)+q(1,1)[:2],fill=K,width=int(12*C.k),joint='curve'); C.d.line(q(.90,.80)+q(.90,.80)[:2],fill=K,width=int(5*C.k),joint='curve')
    C.d.polygon([f(.34*math.cos(i/6),.62*math.sin(i/6)) for i in range(38)],fill=K); C.text((x,y),'$',"sfx",H*1.1,Wh); [C.text((x+u*W*.68*c,y+u*W*.68*s),'100','talk',H*.42,K) for u in(-1,1)]
def cover(C):
    (cx,ty),(_,sy)=at(1000,430),at(1000,840)
    C.sfx((cx,ty),'THE CUT',620,rot=0,fill=Wh,edge=K,halo=R,seed=9,jit=.05); C.text((cx,sy),'A SHRIMP DETECTIVE MYSTERY','talk',76,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 2',size=74,dark=True)
    k=C.k; im=C.im.copy(); W,H=im.size; A,B=(0,680*k),(W,285*k); g=26*k; dx=int(70*k)      # the page itself is cut, and slides
    top=Image.new('RGB',im.size,R); top.paste(im,(-dx,int(dx*.185)-int(g))); m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon([(0,0),(W,0),(W,B[1]-g),(0,A[1]-g)],fill=255); C.im.paste(top,(0,0),m)
    C.d.polygon([(0,A[1]-g),(W,B[1]-g),(W,B[1]+2*k),(0,A[1]+2*k)],fill=Wh); C.d.line([(0,A[1]-g),(W,B[1]-g)],fill=K,width=int(6*k)); C.d.line([A,B],fill=K,width=int(6*k))
def slash(p0,p1,wd,seed=1,slide=60,line=9):
    """a panel cut in two along p0-p1: the upper half has slid"""
    def go(C,w,h,PT):
        k=C.k; im=C.im.copy(); W,H=im.size; A,B=(p0[0]*W,p0[1]*H),(p1[0]*W,p1[1]*H); q=(B[1]-A[1])/(B[0]-A[0]); dx=int(slide*k); y=lambda x:A[1]+q*(x-A[0]); top=Image.new('RGB',im.size,Wh); top.paste(im,(dx,int(q*dx-wd*k))); m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon([(0,0),(W,0),(W,y(W)-wd*k),(0,y(0)-wd*k)],fill=255); C.im.paste(top,(0,0),m)
        C.d.polygon([(0,y(0)-wd*k),(W,y(W)-wd*k),(W,y(W)),(0,y(0))],fill=Wh); [C.d.line([(0,y(0)-e*k),(W,y(W)-e*k)],fill=K,width=int(line*k)) for e in(0,wd)]
    return('fn',go)
L={
'1a':[cap((.09,.10),'THEY RAN A CARD GAME\nIN THE BACK OF A BAR.',size=58)],
'1b':[cap((.10,.08),"I DON'T LIKE CARDS.",size=48)],
'1c':[cap((.16,.76),"I DON'T LIKE BARS.",size=48)],
'1d':[cap((.10,.72),"AND I DON'T TRUST THE BACK OF ANYTHING.",size=52)],
'2a':[b((.20,.15),'THIS...','d',size=66),b((.77,.86),'...IS A DECK OF CARDS.','d',size=60,tail=.4)],
'2b':[b((.22,.24),'OKAY.','m',size=56)],
'2c':[b((.78,.20),'NOW.','d',size=60)],
'2d':[b((.84,.82),'WE CUT\nTHE DECK.','d',size=62,tail=.5),jp((.09,.40),'スラッ',140,vert=True)],
'3a':[LINES((.42,.25),560,90),jp((.90,.42),'ゴゴゴ',150,vert=True,grow=.3)],
'3b':[('focus','hit',330,2600,150,dict(fill=K,seed=4,wd=17)),slash((0,.74),(1,.30),22,slide=70),fx((.74,.20),'SHING!',290,rot=-7),jp((.10,.30),'ズバッ',210,vert=True)],
'3c':[],
'3d':[b((.70,.17),'AND THEN\nWHAT?','m',size=60)],
'4a':[LINES('m',330,120),fx((.27,.22),'THWIP!',300,rot=9),jp((.90,.42),'ベロッ',170,vert=True)],
'4b':[jp((.88,.22),'！？',130,vert=True,jit=0)],
'4c':[fx((.28,.20),'GULP',170,rot=-7,fill=Wh)],
'4d':[b((.20,.18),'AND THEN,','d',size=62),b((.79,.82),'WE HAVE\nYOUR MONEY.','d',size=66,tail=.5)],
'5a':[b((.72,.16),'WAIT. WHAT WAS\nTHE GAME?','m',size=60,tail=.7)],
'5b':[b((.76,.80),'THAT WAS\nTHE GAME.','b',size=68)],
'5c':[jp((.90,.48),'シーン',120,vert=True,jit=.02)],
'6a':[b((.28,.12),'NOBODY MOVE.','h',size=84,tail=.55),b((.25,.60),'THIS IS\nA CRIME.','h',size=84,tail=.35),jp((.885,.34),'ドドドド',250,vert=True,grow=.3)],
'7a':[b((.50,.12),'WHICH PART?','d',size=62)],
'7b':[b((.80,.74),'ALL OF IT.','h',size=66,tail=.5)],
'7c':[b((.72,.16),'THAT STOOL.','h',size=62,tail=.8),jp((.10,.40),'シーン',110,vert=True,jit=.02)],
'8a':[b((.80,.22),'LOITERING.','h',size=66,tail=.5)],
'8b':bang('BANG!',(.38,.83),440,8,'バン',(.87,.28),250,r0=560,r1=3000,burst=170,lines=Wh),
'9a':[('focus',(.5,.5),640,2600,120,dict(fill=Wh,seed=6,wd=15)),jp((.11,.40),'ドロッ',170,vert=True),fx((.76,.86),'SPROING!',210,rot=-7,fill=Wh,halo=K)],
'9b':[*[fall_(i,fill=Wh,seed=i) for i in range(3)],jp((.86,.30),'ヒュー',115,vert=True)],
'9c':[('ticks',(.5,.55),330,520,30,dict(fill=K,wd=9,sq=.6)),fx((.74,.20),'PLOP!',150,rot=6)],
'9d':[b((.23,.20),'THAT WAS A\nGOOD STOOL.','b',size=56),jp((.93,.45),'シーン',95,vert=True,jit=.02)],
'10a':[b((.20,.22),'DETECTIVE.','b',size=60),b((.80,.78),'RELAX.','b',size=66,tail=.5)],
'10b':[('focus',(.5,.55),420,1900,80,dict(fill=K,seed=2,wd=9,sq=.5)),b((.24,.20),"IT'S ONLY A\nDECK OF CARDS.",(.40,-.10),size=54,tail=.5),jp((.91,.40),'スッ',130,vert=True)],
'10c':[b((.26,.11),'FOUR SUITS.','h',size=54),b((.25,.62),'THIRTEEN\nTO A GANG.','h',size=52,tail=.35)],
'10d':[b((.50,.86),"THAT'S\nORGANIZED CRIME.",'h',size=56,tail=.35)],
'11f':[b((.20,.20),"IT'S JUST\nA GAME.",'b',size=56),b((.78,.76),'YOU SHOULD SEE\nHOW IT PLAYS.','b',size=56,tail=.5)],
'11a':[('focus','hit',330,2400,130,dict(fill=K,seed=4,wd=16)),slash((0,.30),(1,.78),20,slide=60),fx((.72,.42),'SHING!',190,rot=9),jp((.10,.62),'ズバッ',130,vert=False)],
'11b':[b((.40,.10),'AND THEN\nWHAT?','h',size=54)],
'11c':[LINES('h',330,120),fx((.24,.17),'THWIP!',180,rot=-8),jp((.88,.40),'ベロッ',150,vert=True)],
'11d':[fx((.24,.30),'PAT',120,rot=-10,fill=Wh),fx((.72,.80),'PAT',120,rot=9,fill=Wh)],
'11e':[b((.68,.84),'MY WALLET.','h',size=66,tail=.4)],
'12a':[jp((.27,.17),'ゴゴゴゴ',150,vert=False,grow=.3),b((.68,.16),"WE'RE DEADLY WITH\nTHESE CARDS, SHRIMP.",'d',size=58,tail=.8)],
'12b':[jp((.14,.42),'チャッ',110,vert=True)],
'12c':[fx((.76,.24),'FWIP!',170,rot=8)],
'13a':[],'13b':[],'13c':[jp((.90,.48),'プクー',90,vert=True)],'13d':[jp((.10,.50),'パチッ',85,vert=True)],
'13e':[b((.27,.20),'SHOULD I GO?','m',size=62)],
'13f':[b((.60,.17),"NO. YOU'LL MAKE\nGOOD COVER.",'g',size=54)],
'14a':[jp((.90,.40),'シーン',150,vert=True,jit=.02)],
'14b':[b((.24,.20),'RIBBIT.','g',size=80)],
'15a':[('focus',(.5,.42),700,3200,170,dict(fill=Wh,seed=5,wd=14)),('fn',cards),fx((.28,.10),'FWIP',300,rot=-10),fx((.66,.90),'FWIP FWIP',330,rot=7),jp((.90,.30),'シュッ',240,vert=True)],
'16a':[past(26,3,'h',.55),jp((.10,.44),'シュッ',180,vert=True)],
'16b':[jp((.16,.62),'スッ',130,vert=True),fx((.70,.16),'TCHK',120,rot=-8,fill=Wh)],
'16c':bang('BANG!',(.40,.86),270,-7,'バン',(.86,.27),190,r0=420,burst=150,lines=Wh),
'17a':[('focus',(.5,.42),800,3200,160,dict(fill=K,seed=6,wd=20)),fx((.50,.90),'BLAM!',560,rot=-5,fill=Wh,halo=K),jp((.12,.24),'ドバァ',270,vert=True)],
'18a':[('focus',(.5,.42),560,2400,120,dict(fill=Wh,seed=8,wd=14)),fx((.34,.88),'BLAM!',250,rot=6),jp((.88,.24),'バン',150,vert=True)],
'18b':[*[fall_(i,seed=i) for i in(0,1,'t')],jp((.89,.30),'ヒュー',125,vert=True)],
'18c':[('ticks',(.5,.50),520,760,34,dict(fill=K,wd=11,sq=.6)),fx((.80,.80),'PLOP!',250,rot=-7)],
'19a':[LINES('gun',300,110),fx((.30,.20),'THWIP!',230,rot=-6)],
'19b':[jp((.62,.24),'ギュッ',130,vert=True)],
'19c':bang('BANG!',(.27,.84),180,6,'バン',(.89,.27),130,r0=300,burst=110,lines=Wh),
'19e':[jp((.50,.15),'ニュルルルッ',100,vert=False),fx((.62,.84),'SHLUP!',150,rot=-5)],
'19d':[fx((.24,.82),'SHLUP SHLUP!',150,rot=7)],
'20a':[b((.21,.22),'OH, COME ON.','d',size=60),b((.80,.72),'JUST THE\nTONGUE?','d',size=60,tail=.6)],
'20c':[b((.27,.17),'ALL RIGHT.','h',size=60,tail=.5)],
'20d':[LINES('gun',300,120),('burst','gun',70,240,14,dict(core=R,w=7,seed=5)),fx((.17,.22),'BANG!',120,rot=-10),fx((.22,.80),'BANG!',135,rot=5),fx((.78,.82),'BANG!',150,rot=-6)],
'20b':[('focus',(.5,.42),700,2800,140,dict(fill=K,seed=6,wd=19)),jp((.11,.30),'ドバァ',230,vert=True),fx((.72,.88),'FWUMP!',330,rot=-5,fill=Wh,halo=K)],
'21a':[*[fall_(i,fill=Wh,seed=i) for i in range(3)],jp((.86,.32),'ヒュー',115,vert=True)],
'21c':[jp((.85,.70),'キッ',120,vert=True)],
'21b':[LINES((.5,.32),700,140),b((.27,.80),'HYAAAH!','b',kind='shout',size=104,tail=.5),jp((.89,.60),'ブンッ',230,vert=True)],
'22a':[('focus','hit',330,2400,130,dict(fill=Wh,seed=4,wd=17)),('burst','hit',70,250,14,dict(core=R,w=7,seed=5)),fx((.28,.80),'BANG!',330,rot=-6),jp((.90,.62),'バン',180,vert=True)],
'22b':[jp((.13,.40),'フニャ',160,vert=True)],
'22c':[jp((.88,.42),'シーン',120,vert=True,jit=.02)],
'23a':[b((.20,.20),'SIX SHOTS.','b',size=66)],
'23b':[b((.62,.82),'I COUNTED.','b',size=62,tail=.4)],
'23c':[b((.62,.86),'MISCOUNTING.','h',size=60,tail=.35)],
'23d':[b((.78,.84),"THAT'S A CRIME.",'h',size=70,tail=.4)],
'24a':[('focus',(.5,.42),800,3200,170,dict(fill=Wh,seed=6,wd=18)),fx((.50,.90),'BLAM!',600,rot=5),jp((.88,.22),'バァン',270,vert=True)],
'25a':[jp((.13,.38),'ズルズル',120,vert=True)],
'25b':[*[fall_(i,fill=Wh,seed=i) for i in range(3)],jp((.86,.32),'ヒュー',125,vert=True)],
'25c':[('ticks',(.5,.52),480,700,32,dict(fill=K,wd=11,sq=.6)),fx((.20,.76),'PLOP!',230,rot=-7)],
'26a':[b((.24,.24),'YOU SAVED ME!','m',size=68)],
'26b':[b((.24,.17),'HOW CAN I\nEVER THANK YOU?','m',size=60,tail=.8),('fn',bill)],
'26c':[],
'26d':[b((.66,.84),'BRIBERY.','h',size=76,tail=.45)],
'27a':[LINES('gun',420,130),('burst','gun',130,430,14,dict(core=R,w=8,seed=5)),fx((.32,.83),'BANG!',360,rot=-5),jp((.90,.62),'バン',200,vert=True)],
'27b':[('focus',(.5,.42),700,2600,130,dict(fill=K,seed=6,wd=17)),jp((.11,.36),'ドバァ',210,vert=True),fx((.74,.86),'SHLORP!',300,rot=6)],
'28a':[jp((.88,.22),'シーン',260,vert=True,jit=.02)],
'28b':[jp((.13,.40),'ズボッ',130,vert=True)],
'28c':[b((.70,.84),'MY WALLET.','h',size=60,tail=.4)],
'29a':[fx((.24,.80),'FLOP!',170,rot=-8)],'29b':[jp((.86,.40),'パカッ',110,vert=True)],
'29c':[b((.62,.85),'COUNTERFEIT.','h',size=64,tail=.4)],
'0a':[]}
def last(C):       # the lights go out on the final shot
    (cx,y),_=at(1000,2235),0; C.burst((cx,y),190,440,17,5,Wh,K,0,.60,core=R); C.sfx((cx,y),'BANG!',330,rot=-5)
    C.text(at(1000,2580),'From the mind of Ken Wheadon,\nThe Wonderful Town of Cranberry Hills','talk',56,Wh,gap=1.2); C.text(at(1000,2690),'Motion capture data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217.','talk',32,Wh)
FX={'29':[last],'00':[cover]}
