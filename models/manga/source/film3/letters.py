"""FINGER FOOD: every word, sound and impact line, panel by panel. Places are shares of the panel, or the name of a point in the picture. s Shrimp, h Spaghetti Hands, hx the same man when he still had hands."""
from trim import at
R=(226,52,38); K=(9,9,9); Wh=(255,255,255)
b=lambda at,t,tip=None,**k:('bubble',at,t,dict(tip=tip,**k)); cap=lambda at,t,**k:('caption',at,t,k); fx=lambda at,t,size,**k:('sfx',at,t,size,k)
def jp(at,t,size,**k): k={**dict(fn='jp',fill=Wh,edge=K,halo=None,w1=.07,vert=True),**k}; return('sfx',at,t,size,k)
RAIN=lambda n=70,**k:('rain',n,k)
def bang(word,at,size,rot,ja,jat,js,n=130,r0=330,r1=2300,burst=95,lines=K,**k):
    return [('focus','gun',r0,r1,n,dict(fill=lines,seed=4,wd=17)),('burst','gun',burst*.42,burst*1.5,12,dict(core=R,w=6)),jp(jat,ja,js,seed=7),fx(at,word,size,rot=rot,**k)]
fall_=lambda i,**k:('trail',f'u{i}',dict(tip=f'm{i}',rim=f'r{i}',**k))      # speed lines behind something that falls
RAYS=lambda at=(.5,.45),r0=700,n=130,fill=K,**k:('focus',at,r0,3000,n,dict(fill=fill,seed=6,wd=18,**k))
def waveblur(C,w,h,PT,id,sweep=40,n=46):
    """motion blur for the two waving hands: each hand is swung round its wrist. What it passes over is drawn as streaks along the swing, with a pale hand at either end"""
    import numpy as np,cv2,json,math,page as G
    im=np.array(C.im); H,W=im.shape[:2]; z=np.load(G.D+id+'.npz'); J=json.load(open(G.D+id+'.json')); k=[int(i) for i,m in J['ob'].items() if m in J['fg'] and not m.startswith('runner_')]; m=np.isin(z['oi'],k).astype(np.uint8)*255; m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA); m=cv2.dilate(m,np.ones((5,5))); out=im.copy(); yy,xx=np.mgrid[0:H,0:W]; hands=[]
    for S_ in 'LR':
        px,py=[v*G.S for v in PT['w'+S_][:2]]; tx,ty=[v*G.S for v in PT['t'+S_][:2]]; r=math.hypot(tx-px,ty-py); d=np.hypot(xx-px,yy-py); up=((xx-px)*(tx-px)+(yy-py)*(ty-py))/r; hm=(m>127)&(up>-.05*r)&(d<1.35*r); a=np.dstack([hm*255.]).astype(np.float32); a=a.reshape(H,W); hands.append((hm,))
        # streaks: rings of ink round the wrist, kept inside the fan the hand sweeps, broken up at random
        an=np.degrees(np.arctan2(yy-py,xx-px)-math.atan2(ty-py,tx-px)); an=(an+180)%360-180; rg=np.random.default_rng(5); cover=np.zeros((H,W),np.float32); T=np.linspace(-sweep,sweep,n)
        for t in T: cover=np.maximum(cover,cv2.warpAffine(a,cv2.getRotationMatrix2D((px,py),-t,1.),(W,H)))
        fan=cover>127; rings=np.clip(d/r*26,0,59).astype(int); lo=-sweep*1.25+rg.uniform(-4,18,60); hi=sweep*1.25-rg.uniform(-4,18,60); th=rg.uniform(.16,.42,60); fr=d/r*26-rings; ink=(np.abs(fr-.5)<th[rings]*np.clip(1-np.abs(an)/(sweep*1.6),.25,1))&(an>lo[rings])&(an<hi[rings])
        out[fan]=255; out[fan&ink&(d>.30*r)]=9
        for t in(-sweep,sweep):          # where the hand was, and where it goes: outline only, broken
            M=cv2.getRotationMatrix2D((px,py),-t,1.); g=cv2.warpAffine(a,M,(W,H))>127; e=(cv2.dilate(g.astype(np.uint8),np.ones((3,3)),iterations=int(3*G.S*max(.5,w/1600)))>0)&~g; q=cv2.warpAffine(im,M,(W,H)); dot=((xx//(4*G.S)+yy//(4*G.S))%2==0); out[g]=np.where((q[g].max(1)<90)[:,None],110,out[g]//2+127); out[e]=9
    for (hm,) in hands:
        e=(cv2.dilate(hm.astype(np.uint8),np.ones((3,3)),iterations=int(3*G.S))>0); out[e]=255; out[hm]=im[hm]
    C.im.paste(G.Image.fromarray(out))
L={
'0a':[],
'1a':[RAIN(170,ln=(60,260)),cap((.10,.10),'SOMEBODY WAS\nROBBING THIS CITY.',size=58)],
'1b':[RAIN(40),cap((.10,.12),'AND LEAVING IT...',size=50)],
'1c':[cap((.40,.80),'...DAMP.',size=54)],
'2a':[b((.70,.13),'A HANDPRINT.','s',size=60,tail=.4),b((.26,.88),'LONG FINGERS.','s',size=56,tail=.3)],
'2b':[b((.40,.88),'NO BONES.',(1.1,.55),size=54,tail=.5)],
'2c':[b((.66,.14),'NOW FOR A TASTE.','s',size=56,tail=.5)],
'3a':[fx((.62,.86),'SWIPE!',160,rot=-7),jp((.08,.66),'ヌルッ',95)],
'3b':[jp((.88,.40),'タラー',95)],
'3c':[fx((.20,.80),'SLLLP!',190,rot=-8),jp((.09,.36),'ペロッ',120)],
'3d':[b((.82,.70),'MARINARA.','s',size=62,tail=.4)],
'3e':[b((.19,.26),"THAT'S BLOOD...",'s',size=54,tail=.5),b((.81,.74),'...FOR PASTA.','s',size=58,tail=.45)],
'4a':[RAIN(170,ln=(80,300),w=(1.5,3.4)),b((.26,.10),'GOOD EVENING,\nDETECTIVE.','h',size=72,tail=.5)],
'5a':[RAIN(60),jp((.90,.35),'ダラン',150)],
'5b':[fall_(0,fill=Wh,seed=2),jp((.80,.30),'ポトッ',110)],
'5c':[('ticks','m0',120,230,18,dict(fill=K,wd=8,sq=.7)),fx((.70,.22),'PLOP!',150,rot=6)],
'5d':[b((.78,.24),"YOU DON'T\nREMEMBER ME.",'h',size=56,tail=.5)],
'6a':[RAIN(70),b((.24,.16),'HANDS UP.','s',size=76,tail=.5),jp((.90,.24),'チャキッ',140)],
'6b':[('focus',(.5,.55),520,2000,90,dict(fill=K,seed=5,wd=14)),fx((.24,.86),'SWOOSH!',130,rot=-6)],
'6c':[jp((.88,.34),'ペチャッ',130),fx((.30,.89),'FLOP!',180,rot=6)],
'7a':[b((.78,.80),"THEY'RE UP.",'h',size=58,tail=.45)],
'7b':[b((.82,.74),'HIGHER.','s',size=60,tail=.45)],
'7c':[('focus',(.5,.72),560,2400,110,dict(fill=K,seed=4,wd=13)),jp((.91,.30),'グググッ',150,grow=.3),b((.23,.82),'THIS IS AS HIGH\nAS THEY GO.','h',size=58,tail=.5)],
'8z':[b((.81,.72),'RESISTING.','s',size=66,tail=.45)],
'8a':bang('BANG!',(.27,.86),380,-6,'バン',(.90,.24),230,r0=560,r1=2800),
'9a':[('focus',(.5,.45),700,2400,80,dict(fill=K,seed=8,wd=10)),('trail','bu',dict(tip='b0',rim='br',fill=R,ghosts=0,n=9,w=3)),fx((.20,.80),'ZIP!',210,rot=-6),jp((.90,.72),'スカッ',150)],
'9b':[RAYS(r0=720),jp((.11,.38),'ドロッ',180),fx((.72,.88),'SPROING!',250,rot=-6,fill=Wh,halo=K)],
'10a':[*[fall_(i,fill=Wh,seed=i) for i in range(3)],jp((.80,.22),'ヒュー',120)],
'10b':[b((.80,.16),'!','h',size=84,tail=.4)],
'10c':[fx((.30,.88),'SLUUURP',260,rot=-4),jp((.92,.34),'ズルズルッ',130)],
'11a':[jp((.08,.40),'ムクッ',130)],
'11b':[b((.24,.18),'OH.','h',size=70,tail=.5),fx((.76,.86),'BLOOP!',170,rot=6)],
'11c':[b((.80,.26),'THANK YOU.','h',size=64,tail=.5)],
'12a':[('burst','gun',50,175,12,dict(core=R,w=6,seed=3)),RAIN(40),fx((.24,.76),'BANG!',230,rot=-7)],
'12b':[('trail','bu',dict(tip='b0',rim='br',fill=R,ghosts=0,n=9,w=3)),fx((.25,.80),'WIGGLE!',210,rot=-6,fill=Wh,halo=K),jp((.90,.34),'クネッ',170)],
'12c':[RAYS(r0=560),fx((.80,.80),'SPLAT!',210,rot=6,fill=Wh,halo=K)],
'13a':[RAYS(r0=700),('trail','bu',dict(tip='b0',rim='br',fill=R,ghosts=0,n=9,w=3)),fx((.40,.12),'BANG!',200,rot=-5),jp((.13,.45),'グニャッ',130)],
'13b':[('focus',(.5,.5),420,1700,80,dict(fill=Wh,seed=4,wd=11)),fx((.55,.88),'SPLUT!',170,rot=5)],
'13c':[RAIN(50),('trail','bu',dict(tip='b0',rim='br',fill=Wh,ghosts=0,n=9,w=3)),fx((.24,.86),'BLAM!',300,rot=-6),jp((.91,.36),'クネクネ',160,jit=.1)],
'14a':[RAYS(r0=1000),fx((.42,.88),'KA-SPLAT!',430,rot=-5),jp((.88,.22),'ドバァ',260)],
'15a':[fx((.40,.87),'SLUUUUURP',270,rot=-6),jp((.92,.34),'ズズズズ',150,grow=.4)],
'15b':[jp((.10,.40),'モコモコ',110)],
'15c':[jp((.86,.50),'…',150,jit=0)],
'16a':[cap((.085,.075),'IN HINDSIGHT...',size=72),cap((.44,.885),'...I WAS FEEDING HIM.',size=72),jp((.90,.56),'ゴゴゴゴ',200,grow=.3)],
'17a':[RAYS(r0=760,fill=Wh,over=False),fx((.40,.86),'GRAB!',560,rot=-7),jp((.545,.17),'ガシッ',250)],
'18a':[RAIN(60),jp((.10,.34),'フワッ',150)],
'18b':[jp((.88,.42),'プラーン',130)],
'19a':[b((.27,.24),'TEN YEARS AGO,','h',size=62,tail=.5)],
'19b':[b((.72,.84),'YOU SHOT\nMY HANDS!','h',kind='shout',size=88,tail=.4)],
'20a':[b((.24,.26),'I WAS A\nCONCERT PIANIST!','h',size=58,tail=.5)],
'20b':[b((.79,.22),'WHAT WAS\nTHE CHARGE?','s',size=60,tail=.5)],
'20c':[jp((.12,.45),'シーン',95,jit=.02)],
'20d':[b((.70,.84),'WAVING.','h',size=54,tail=.45)],
'21a':[cap((.09,.10),'TEN YEARS AGO.',size=58),b((.24,.40),'HELLO!','hx',size=86,tail=.5)],
'21b':bang('BANG!',(.24,.87),320,6,'バン',(.60,.24),190,r0=520,r1=2600),
'22a':[RAYS(r0=640),fx((.60,.20),'SPLURT!',360,rot=-5,fill=Wh,halo=K),jp((.10,.34),'ドロッ',200)],
'22b':[jp((.90,.42),'ダラン',120)],
'23a':[fx((.24,.84),'SPLAT!',230,rot=-7),fx((.76,.16),'SPLUT!',190,rot=6),jp((.92,.62),'ベチャッ',120)],
'23b':[fx((.26,.20),'PLINK',130,rot=-6,fill=Wh),fx((.74,.82),'PLONK',130,rot=5,fill=Wh)],
'23c':[],
'24a':[b((.18,.30),'IT WAS A\nBIG WAVE.','s',size=60,tail=.5)],
'24b':[jp((.09,.42),'ジャキッ',170),b((.70,.12),'AND NOW, DETECTIVE,','h',size=62,tail=.4),b((.66,.87),"IT'S YOUR TURN!",'h',kind='shout',size=72,tail=.4)],
'25a':[jp((.92,.40),'ググッ',130),b((.20,.24),'COME ON...','h',size=54,tail=.4)],
'25b':[jp((.09,.40),'フニャ〜',150),fx((.80,.84),'FLOP!',210,rot=-6,fill=Wh,halo=K)],
'25c':[b((.40,.15),'MY NOODLE FINGERS\nARE JUST TOO LIMP,','h',size=46,tail=.4)],
'25d':[b((.42,.88),"AND THE TRIGGER'S\nJUST TOO HARD!",'h',size=56,tail=.4)],
'26a':[b((.20,.26),'I COULD HELP.','s',size=62,tail=.5)],
'26b':[b((.78,.30),'OH! COULD YOU?','h',size=58,tail=.45)],
'26c':[jp((.93,.30),'スッ',130)],
'27a':[b((.24,.16),'OH, LIKE THIS?','s',size=68,tail=.5),jp((.91,.30),'チャキッ',140)],
'27b':bang('BLAM!',(.30,.88),480,-6,'バァン',(.90,.24),240,r0=620,r1=3000,burst=190),
'28a':[RAYS(r0=640),('trail','bu',dict(tip='b0',rim='br',fill=Wh,ghosts=0,n=9,w=3)),fx((.26,.84),'SPLUT!',330,rot=-6,fill=Wh,halo=K),jp((.90,.26),'ビチャッ',150)],
'28b':[('ticks','rip',190,330,26,dict(fill=K,wd=9)),fx((.30,.86),'BLOBBLE',210,rot=-5),jp((.74,.13),'ボコボコボコ',120,vert=False,grow=.5)],
'29a':[('ticks','rip',230,380,24,dict(fill=Wh,wd=9)),b((.84,.16),'!','h',size=92,tail=.4)],
'29b':[('focus','arm',520,2600,120,dict(fill=Wh,seed=5,wd=14)),fx((.34,.88),'SHLORRRP!',330,rot=-6),jp((.91,.40),'ドロドロッ',160)],
'30a':[RAYS(r0=820,n=150),fx((.52,.88),'POOF!',640,rot=-5,fill=Wh,halo=K),jp((.89,.22),'ドバァ',240)],
'31a':[jp((.80,.24),'ズルズル',130)],
'31b':[*[fall_(i,fill=Wh,seed=i) for i in range(3)],jp((.86,.28),'ヒュー',130)],
'31c':[('ticks',(.5,.40),380,580,34,dict(fill=K,wd=9,sq=.62)),('focus',(.5,.45),720,1800,70,dict(fill=K,seed=2,wd=10,sq=.6)),fx((.82,.76),'PLOP!',190,rot=6)],
'31d':[jp((.10,.42),'シーン',100,jit=.02)],
'32a':[jp((.10,.36),'ニュルッ',120)],
'32b':[('focus',(.5,.42),360,1500,80,dict(fill=Wh,seed=8,wd=10)),fx((.60,.88),'SHLOOP!',150,rot=-5)],
'32c':[('focus',(.5,.55),620,2600,110,dict(fill=K,seed=8,wd=14)),fx((.22,.78),'POP!',260,rot=-8),jp((.90,.62),'ニョキッ',130),b((.24,.12),'HANDS!',(.40,.62),size=78,tail=.55),b((.72,.17),'I HAVE HANDS!',(.58,.62),kind='shout',size=66,tail=.5)],
'33a':[('fn',lambda C,w,h,PT:waveblur(C,w,h,PT,'33a')),b((.50,.11),'HELLO!',(.50,.60),size=90,tail=.5),jp((.08,.36),'フリフリ',130),jp((.92,.36),'フリフリ',130,seed=5)],
'33b':[b((.50,.80),'WAVING.','s',size=60,tail=.3)],
'33c':[b((.77,.76),'SOME PEOPLE\nNEVER LEARN.','s',size=62,tail=.45)],
'34a':[('burst','gun',120,420,15,dict(core=R,w=9,seed=5)),fx((.50,.86),'BANG!',700,rot=6),jp((.88,.16),'バァン',250,edge=K,fill=R,halo=Wh)],
'35a':[]}
# places on whole pages are written for a 2000 x 2900 sheet; at() puts them on the print page
def title(C):
    C.sfx(at(1000,2500),'FINGER FOOD',330,rot=-4,fill=R,edge=K,halo=Wh,seed=5,jit=.07); C.text(at(1000,2745),'A SHRIMP DETECTIVE MYSTERY','talk',66,Wh,stroke=11,sfill=K)
def cover(C):
    C.sfx(at(1000,300),'FINGER FOOD',385,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.text(at(1000,620),'A SHRIMP DETECTIVE MYSTERY','talk',78,Wh,stroke=12,sfill=K); C.caption(at(90,2650),'CHAPTER 3',size=74,dark=True)
def end(C):
    C.sfx(at(1000,560),'THE END',300,rot=-3,fill=Wh,edge=K,halo=R,seed=3); (x0,y0),(x1,y1)=at(210,2460),at(1790,2800); C.d.rectangle([v*C.k for v in(x0,y0,x1,y1)],fill=Wh,outline=K,width=6*C.k)
    C.text(at(1000,2560),'From the mind of Ken Wheadon,\nThe Wonderful Town of Cranberry Hills','talk',62,K,gap=1.2); C.text(at(1000,2725),'Motion capture data from mocap.cs.cmu.edu,\ncreated with funding from NSF EIA-0196217.','talk',36,K,gap=1.25)
FX={'04':[title],'00':[cover],'35':[end]}
