"""FLOPPY BUSINESS: every word and sound, panel by panel. s Shrimp Detective, w waiter, b Bernard, g Gold Suit Man."""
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
SAY=lambda at,t,who,size=60,**k:b(at,t,who,**{'size':size,'tail':.4,**k})
SH=lambda at,t,who,size=70,**k:SAY(at,t,who,size,kind='shout',**k)
def sub(at,t,size=60):
    """a subtitle: white on black, in the middle of the place given"""
    def f(C,w,h,PT):
        W_,H_=C.size(t,'ital',size*1.1); C.caption((at[0]*w-W_/2-size*.6,at[1]*h-H_/2-size*.46),t,size=size,dark=True)
    return('fn',f)
def eyes(P,r=26):
    def f(C,w=PWH[0],h=PWH[1],PT=None):
        for x,y,k,g in P:
            for s in(-1,1):
                X,Y=x*w+s*r*k*1.35,y*h; C.d.ellipse([(X-r*k)*C.k,(Y-r*k*.82)*C.k,(X+r*k)*C.k,(Y+r*k*.82)*C.k],fill=Wh); q=r*k*.42; X+=g[0]*r*k*.42; Y+=g[1]*r*k*.3; C.d.ellipse([(X-q)*C.k,(Y-q)*C.k,(X+q)*C.k,(Y+q)*C.k],fill=K)
    return f
PWH=(2138,3075)
def shake(P,n=3,k=46):
    """little arcs beside something that trembles"""
    def f(C,w,h,PT):
        for x,y,s in P:
            for i in range(n): r=k*(1+.55*i); C.d.arc([(x*w-r)*C.k,(y*h-r)*C.k,(x*w+r)*C.k,(y*h+r)*C.k],-38 if s>0 else 142,38 if s>0 else 218,fill=K,width=int(8*C.k))
    return('fn',f)
def sweat(P,k=1.):
    def f(C,w,h,PT):
        for x,y,s in P:
            z=30*k*s; X,Y=x*w,y*h; q=[(X,Y-z*1.9)]+[(X+z*math.cos(a),Y+z*math.sin(a)) for a in[math.radians(v) for v in range(-28,209,14)]]; q=[(a*C.k,b_*C.k) for a,b_ in q]; C.d.polygon(q,fill=Wh); C.d.line(q+q[:2],fill=K,width=int(6*C.k),joint='curve')
    return('fn',f)
def rush(seed=3,n=30,lo=0.,hi=1.,fill=Wh,wd=5,x=(0.,1.)):
    """speed: level strokes across the picture"""
    def f(C,w,h,PT):
        r=random.Random(seed)
        for i in range(n): y=r.uniform(lo,hi)*h; a=r.uniform(x[0]-.1,x[1]-.2)*w; l=r.uniform(.15,.5)*w; q=wd*r.uniform(.5,1.6); C.d.polygon([(v*C.k,u*C.k) for v,u in((a,y),(a+l*.7,y-q),(min(a+l,x[1]*w),y),(a+l*.7,y+q))],fill=fill)
    return('fn',f)
L={
'0a':[],
'1a':[cap((.09,.075),'SPAGHETTI USED TO COST TWELVE DOLLARS.',size=60),cap((.44,.90),'THEN IT WENT UP.',size=66)],
'2a':[SAY((.62,.13),'YOUR SPAGHETTI, SIR.','w',60)],
'2b':[jp((.90,.46),'ポツン',120)],
'2c':[SAY((.24,.13),"WHERE'S THE REST?",'s',62),SAY((.80,.88),"THAT'S THE FAMILY SIZE.",'w',56,tail=.3)],
'3a':[SAY((.72,.20),'FOUR THOUSAND DOLLARS.','s',60)],
'3b':[SAY((.28,.22),'SAUCE IS EXTRA.','w',66)],
'3c':[SAY((.30,.12),"THEN I'LL MAKE MY OWN.",'s',62)],
'4a':[flash(190),fx((.60,.20),'BANG!',420,rot=-7)],
'4b':[fx((.70,.20),'SHLORP!',250,rot=5,fill=Wh)],
'5a':[SAY((.74,.15),'SIR. NO OUTSIDE FOOD.','w',62),SAY((.22,.215),'IT WAS INSIDE.','s',66)],
'6a':[cap((.05,.07),'WORD GOT OUT.',size=58)],
'6b':[cap((.05,.07),'BY TWO O\u2019CLOCK, IT WAS EVERYWHERE.',size=56)],
'6c':[SAY((.24,.26),'FREE?!','b',90,kind='shout')],
'7a':[SAY((.38,.125),'TWELVE DOLLARS. FOUR THOUSAND. FREE.\nHOW ARE WE SUPPOSED TO DEAL\nWITH THESE FLUCTUATIONS?','b',54)],
'7b':[SAY((.50,.83),"THERE'S NO STABILITY\nIN WHAT WE DO!",'b',58,kind='shout',tail=.3)],
'8a':[SAY((.28,.16),'STABILITY?','w',66)],
'8b':[SAY((.74,.16),'BUT WE MAKE NOODLES.','w',62),jp((.12,.55),'ダラーン',120)],
'8c':[SAY((.25,.24),"AREN'T THEY\nSUPPOSED TO\nBE FLOPPY?",'w',60)],
'9a':[b((.50,.84),"FLOPPY BUSINESS\nISN'T GOOD BUSINESS.",'b',size=92,tail=.35)],
'10a':[b((.26,.14),'GOOD BUSINESS?',(-.05,.45),size=70,tail=.6),jp((.45,.42),'シーン',110,jit=.02)],
'10b':[fx((.80,.20),'TING!',150,rot=8,fill=Wh)],
'11a':[RUSH((.5,.45),1050,2600,120),fx((.50,.105),'BUSINESS',360,rot=-4),fx((.50,.885),'IS GOOD!',400,rot=-4)],
'12a':[fx((.17,.17),'KLONK.',170,rot=-5,fill=Wh)],
'12b':[fx((.20,.30),'KNOCK\u2009KNOCK',150,rot=-6,fill=Wh),SAY((.76,.16),"IT DOESN'T FLOP.",'b',64)],
'12c':[SAY((.76,.20),"IT'S HAM.",(1.02,.10),70)],
'13a':[],
'13b':[cap((.05,.07),'TUESDAY.',size=62),SAY((.76,.88),'HOW IS IT, SIR?','w',54,tail=.3)],
'14a':[cap((.05,.07),'WEDNESDAY. TWELVE DOLLARS.',size=62)],
'14b':[cap((.05,.07),'THURSDAY. TWELVE DOLLARS.',size=62)],
'15a':[cap((.09,.075),'FRIDAY. TWELVE DOLLARS.',size=66),SAY((.78,.20),"NOW THAT'S\nSTABILITY.",'b',62),b((.50,.88),'BUSINESS IS GOOD.','g',size=92,tail=.4)]}
def cover(C):
    C.sfx(at(1000,300),'FLOPPY',470,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.sfx(at(1000,640),'BUSINESS',470,rot=-3,fill=Wh,edge=K,halo=R,seed=4,jit=.07); C.text(at(1000,890),'A SHRIMP DETECTIVE BONUS COMIC','talk',74,Wh,stroke=12,sfill=K)
FX={'00':[cover]}
