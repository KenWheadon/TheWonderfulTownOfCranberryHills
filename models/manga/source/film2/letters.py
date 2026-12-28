"""THE CUT: every word, sound and impact line, panel by panel. h Shrimp, d the dealer, b the boss, g the big one, k the small one, m the tourist."""
import math,random
from PIL import Image,ImageDraw
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k)
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07),**k}; return('sfx',at,t,size,k)
def bang(word,at,size,rot,ja,jat,js,n=130,r0=330,r1=2300,burst=95,**k):
    return [('focus','hit',r0,r1,n,dict(fill=K,seed=4,wd=17)),('burst','gun',burst*.42,burst*1.5,12,dict(core=R,w=6)),jp(jat,ja,js,vert=True,seed=7),fx(at,word,size,rot=rot,**k)]
SPEED=lambda at,r0=420,n=110,**k:('focus',at,r0,2300,n,dict(fill=K,seed=5,wd=12,**k))
def card(C,x,y,z,a,tilt,seed):
    r=random.Random(seed); c,s=math.cos(a),math.sin(a); f=lambda u,v:((x+z*(u*c*tilt-v*s))*C.k,(y+z*(u*s*tilt+v*c))*C.k); q=lambda k:[f(u*k,v*k) for u,v in((-.36,-.5),(.36,-.5),(.36,.5),(-.36,.5))]; back=r.random()<.35
    C.d.line(q(1)+q(1)[:2],fill=K,width=int(z*.05*C.k),joint='curve'); C.d.polygon(q(1),fill=Wh)
    if back: C.d.polygon(q(.84),fill=R); C.d.polygon([f(0,-.22),f(.14,0),f(0,.22),f(-.14,0)],fill=Wh)
    else:
        co=R if r.random()<.5 else K; P=lambda g,ox,oy,m:C.d.polygon([f(ox+u*m,oy+v*m) for u,v in g],fill=co); dia=[(0,-1),(.7,0),(0,1),(-.7,0)]; hz=[(16*math.sin(t/8)**3/16,-(13*math.cos(t/8)-5*math.cos(t/4)-2*math.cos(3*t/8)-math.cos(t/2))/16) for t in range(51)]; spd=[(u,-v) for u,v in hz]+[(.0,.3),(.35,1.1),(-.35,1.1),(0,.3)]
        g=r.choice([dia,hz] if co==R else [spd]); P(g,0,0,.17); P(g,-.24,-.37,.07); P(g,.24,.37,.07)
def cards(C,w,h,PT):
    r=random.Random(5)
    for i in range(30):
        a=r.uniform(0,6.283); d=r.uniform(.22,1.)**.8; x,y=w*.47+math.cos(a)*d*w*.56,h*.46+math.sin(a)*d*h*.60
        if any(abs(x-PT[k][0])<w*.055 and abs(y-PT[k][1]-h*.01)<h*.09 for k in 'dbgk' if k in PT): continue
        card(C,x,y,60+d**2*250,r.uniform(0,6.283),r.uniform(.35,1),i)
def bill(C,w,h,PT):        # the banknote he holds out
    x,y,a=w*.462,h*.80,-.16; W,H=h*.24,h*.115; c,s=math.cos(a),math.sin(a); f=lambda u,v:((x+u*W*c-v*H*s)*C.k,(y+u*W*s+v*H*c)*C.k); q=lambda m,n:[f(u*m,v*n) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))]
    C.d.polygon(q(1,1),fill=Wh); C.d.line(q(1,1)+q(1,1)[:2],fill=K,width=int(9*C.k),joint='curve'); C.d.line(q(.88,.78)+q(.88,.78)[:2],fill=K,width=int(4*C.k),joint='curve')
    C.d.polygon([f(.34*math.cos(i/6),.62*math.sin(i/6)) for i in range(38)],fill=K); C.text((x,y),'$',"sfx",H*1.1,Wh); [C.text((x+u*W*.68*c,y+u*W*.68*s),'100','talk',H*.42,K) for u in(-1,1)]
def cover(C):
    C.sfx((1000,430),'THE CUT',640,rot=0,fill=Wh,edge=K,halo=R,seed=9,jit=.05); C.text((1000,830),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption((90,2650),'CHAPTER 2',size=74,dark=True)
    im=C.im.copy(); k=C.k; W,H=im.size; A,B=(0,640*k),(W,250*k); up=Image.new('L',im.size,0); ImageDraw.Draw(up).polygon([(0,0),(W,0),B,A],fill=255); g=26*k; dx=int(70*k)
    top=Image.new('RGB',im.size,R); top.paste(im,(-dx,int(dx*.195)-int(g))); m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon([(0,0),(W,0),(W,B[1]-g),(0,A[1]-g)],fill=255); C.im.paste(top,(0,0),m)
    C.d.polygon([(0,A[1]-g),(W,B[1]-g),(W,B[1]+2*k),(0,A[1]+2*k)],fill=Wh); C.d.line([(0,A[1]-g),(W,B[1]-g)],fill=K,width=int(6*k)); C.d.line([A,B],fill=K,width=int(6*k))
L={
'1a':[cap((.045,.06),'THEY RAN A CARD GAME\nIN THE BACK OF A BAR.',size=56)],
'1b':[cap((.07,.08),"I DON'T LIKE CARDS.",size=48)],
'1c':[cap((.12,.07),"I DON'T LIKE BARS.",size=48)],
'1d':[cap((.04,.10),"AND I DON'T TRUST THE BACK OF ANYTHING.",size=50)],
'2a':[b((.20,.16),'THIS...','d',size=58),b((.78,.86),'...IS A DECK OF CARDS.','d',size=56,tail=.4)],
'2b':[b((.25,.18),'OKAY.','m',size=54)],
'2c':[b((.76,.20),'NOW.','d',size=54)],
'2d':[b((.85,.80),'WE CUT\nTHE DECK.','d',size=58,tail=.5),jp((.08,.36),'スラッ',110,vert=True)],
'3a':[fx((.70,.18),'SHING!',250,rot=-9),jp((.10,.62),'ズバッ',170,vert=True)],
'3b':[],
'3c':[b((.77,.22),'AND THEN\nWHAT?','m',size=62)],
'4a':[fx((.25,.17),'THWIP!',230,rot=7),jp((.92,.30),'ベロッ',130,vert=True)],
'4b':[jp((.86,.32),'！？',120,vert=True,jit=0)],
'4c':[fx((.24,.16),'GULP',130,rot=-7,fill=Wh)],
'4d':[b((.19,.30),'AND THEN,','d',size=56),b((.80,.66),'WE HAVE\nYOUR MONEY.','d',size=62,tail=.5)],
'5a':[b((.40,.14),'WAIT. WHAT WAS\nTHE GAME?','m',size=58,tail=.7)],
'5b':[b((.80,.76),'THAT WAS\nTHE GAME.','b',size=62)],
'5c':[jp((.90,.48),'シーン',120,vert=True,jit=.02)],
'6a':[b((.27,.12),'NOBODY MOVE.','h',size=78,tail=.55),b((.22,.52),'THIS IS\nA CRIME.','h',size=78,tail=.35),jp((.90,.30),'ドドドド',210,vert=True,grow=.3)],
'7a':[b((.50,.12),'WHICH PART?','d',size=58)],
'7b':[b((.80,.72),'ALL OF IT.','h',size=66,tail=.5)],
'7c':[b((.27,.20),'THAT STOOL.','h',size=54,tail=.8)],
'8a':[jp((.86,.36),'シーン',90,vert=True,jit=.02)],
'8b':[b((.22,.80),'LOITERING.','h',size=60,tail=.5)],
'8c':bang('BANG!',(.70,.80),300,6,'バン',(.80,.24),150),
'8d':[fx((.66,.20),'PLOP',110,rot=6,fill=Wh)],
'8e':[b((.24,.24),'THAT WAS A\nGOOD STOOL.','b',size=52)],
'9a':[b((.19,.24),'DETECTIVE.','b',size=54),b((.80,.66),'RELAX.','b',size=58,tail=.5)],
'9b':[b((.27,.24),"IT'S ONLY A\nDECK OF CARDS.",(.42,-.10),size=52,tail=.5),jp((.88,.42),'スッ',100,vert=True)],
'9c':[b((.24,.11),'FOUR SUITS.','h',size=52),b((.56,.87),'THIRTEEN\nTO A GANG.','h',size=52,tail=.35)],
'9d':[b((.52,.87),"THAT'S\nORGANIZED CRIME.",'h',size=54,tail=.35)],
'10a':[fx((.74,.24),'SHING!',210,rot=-8),jp((.09,.45),'ズバッ',130,vert=True)],
'10b':[b((.42,.10),'AND THEN\nWHAT?','h',size=48)],
'10c':[fx((.30,.15),'THWIP!',190,rot=6),jp((.89,.35),'ベロッ',110,vert=True)],
'10d':[fx((.15,.50),'PAT',90,rot=-8,fill=Wh),fx((.70,.80),'PAT',90,rot=8,fill=Wh)],
'10e':[b((.76,.84),'MY WALLET.','h',size=60,tail=.4)],
'11a':[jp((.50,.18),'ゴゴゴゴ',150,vert=False,grow=.3)],
'11b':[],'11c':[],'11d':[jp((.13,.40),'プクー',90,vert=True)],'11e':[jp((.88,.36),'パチッ',85,vert=True)],
'12a':[b((.22,.24),'SHOULD I GO?','m',size=60)],
'12b':[b((.80,.30),'NO.','g',size=74)],
'12c':[],
'12d':[b((.17,.24),'RIBBIT.','g',size=58)],
'13a':[SPEED((.45,.42),520,150),('fn',cards),fx((.28,.13),'FWIP',190,rot=-10),fx((.74,.86),'FWIP FWIP',200,rot=7),jp((.93,.30),'シュッ',160,vert=True)],
'13b':[SPEED('h',430,120),jp((.09,.40),'スッ',150,vert=True)],
'14a':bang('BLAM!',(.70,.82),380,-6,'バン',(.92,.27),180,burst=1)[:1]+[jp((.92,.27),'バン',190,vert=True,seed=7),fx((.70,.83),'BLAM!',380,rot=-6)],
'14b':[fx((.30,.14),'BLAM!',190,rot=6)],
'14c':[fx((.72,.86),'PLOP',130,rot=-6,fill=Wh)],
'15a':[fx((.30,.76),'THWIP!',200,rot=-5)],
'15b':[jp((.13,.40),'ギュッ',100,vert=True)],
'15c':bang('BANG!',(.30,.82),240,5,'バン',(.91,.27),120,burst=75),
'15d':[jp((.12,.36),'ニュルッ',90,vert=True)],
'15e':[b((.70,.12),'OH, COME ON.','d',size=50)],
'16a':[jp((.13,.35),'ズルズル',90,vert=True)],
'16b':[b((.22,.24),'HYAAAH!','b',kind='shout',size=62)],
'16c':bang('BANG!',(.27,.80),290,-6,'バン',(.92,.32),160,burst=1)[:1]+[jp((.92,.30),'バン',160,vert=True,seed=7),fx((.27,.80),'BANG!',290,rot=-6)],
'16d':[jp((.12,.45),'フニャ',130,vert=True),jp((.88,.45),'シーン',100,vert=True,jit=.02)],
'17a':[b((.20,.22),'SIX SHOTS.','b',size=62),b((.80,.70),'I COUNTED.','b',size=62,tail=.5)],
'17b':[],
'17c':[b((.50,.86),'MISCOUNTING.','h',size=54,tail=.35)],
'17d':[b((.80,.78),"THAT'S A CRIME.",'h',size=62,tail=.4)],
'18a':[('focus','hit',330,2300,140,dict(fill=K,seed=4,wd=17)),jp((.90,.20),'バァン',210,vert=True,seed=7),fx((.34,.84),'BLAM!',430,rot=5)],
'18b':[jp((.14,.35),'ズルズル',110,vert=True)],
'18c':[fx((.70,.87),'PLOP',140,rot=-6,fill=Wh)],
'19a':[b((.22,.22),'YOU SAVED ME!','m',size=62)],
'19b':[('fn',bill),b((.17,.30),'HOW CAN I\nEVER THANK YOU?','m',size=50,tail=.8)],
'19c':[],
'19d':[b((.74,.84),'BRIBERY.','h',size=64,tail=.45)],
'20a':[SPEED('gun',380,130),('burst','gun',95,330,14,dict(core=R,w=8,seed=5)),fx((.68,.82),'BANG!',360,rot=5),jp((.92,.24),'バン',180,vert=True)],
'20b':[jp((.90,.24),'シーン',150,vert=True,jit=.02)],
'21a':[],'21b':[],
'21c':[b((.66,.86),'COUNTERFEIT.','h',size=62,tail=.4)],
'0a':[]}
def last(C):       # the lights go out on the final shot
    x0,y0,x1,y1=80,1950,1920,2820; C.focus((1000,2330),330,1500,120,5,(60,60,60),14) if 0 else None
    C.burst((1000,2270),180,480,17,5,Wh,K,0,.62,core=R); C.sfx((1000,2270),'BANG!',310,rot=-5)
    C.text((1000,2660),'From the mind of Ken Wheadon,\nthe wonderful town of Cranberry Hills','talk',52,Wh,gap=1.2); C.text((1000,2775),'Motion capture data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217.','talk',30,Wh)
FX={'21':[last],'00':[cover]}
