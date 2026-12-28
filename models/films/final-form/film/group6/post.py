"""sound, line times, clip and contact sheet for scenes 8 and 10 : post.py s8|s10 snd|vid ..."""
import sys,json,subprocess,os;sys.path.insert(0,'~/w/g6')
from sfx import *
from PIL import Image
N=sys.argv[1];W=f'~/w/g6/{N}/';O='~/w/g6/out/';ed=json.load(open(W+'edit.json'));ED={n:(a/24,k/24) for n,a,k in ed};TOT=sum(k for *_,k in ed);e=lambda n:ED[n][0]
LN=dict(s8=[('s8_01','dry',1.45),('s8_02','sewc',.55),('s8_03','finc',.35)],
 s10=[('s10_01','two',1.15),('s10_02','finB',.4),('s10_03','clkA',.45),('s10_04','finC',.75),('s10_05','clkB',.30),('s10_06','finD',.40),('s10_07','clkC',.35),('s10_08','nice',2.25),('s10_09','five',.4),('s10_10','chief',.4),('s10_11','dad',.95)])[N]
def fire(m,a,b,g=.05):
    n=int((b-a)*SR);x=bp(noise(b-a),90,900)[:n];w=1+.5*lp(rng.standard_normal(n),6)*60;m.put(a,x*np.clip(w,.3,2)*np.minimum(1,np.minimum(np.arange(n),n-np.arange(n))/SR/.15),g)
    t=a
    while t<b:m.put(t,tap(1200,7000,.004,.05),g*rng.uniform(.4,1.8),rng.uniform(-.4,.4));t+=rng.exponential(.13)
def door(m,t,g=.3):m.put(t,swish(.7,120,700),g*.5);m.put(t+.62,add(thud(58,.22,.9),thud(95,.10),.3*tap(200,1800,.03)),g)
def tear(t,g=1):return add(*[np.concatenate([np.zeros(int(q*SR)),swish(.05,2200,9000)*rng.uniform(.4,1)]) for q in np.arange(0,t,.028)])*g
def can(g=1):return add(thud(105,.06),ring([310,742,1290],[.07,.05,.03],[.35,.22,.12],.35),.4*tap(500,3000,.015))*g
if 'snd' in sys.argv:
    if N=='s8':
        m=Mix(TOT/24,room=1.2,wet=.30,tone=.010,hum=.002);a,b=e('est'),e('herd');door(m,a+.55,.35);m.boots(a+.5,b,.004,.30,p=1.6);m.boots(b,e('files'),.36,.34)
        f=e('files');m.boots(f,e('eat')-.4,.10,.08,den=(.02,.07));m.boots(e('eat')-.4,e('eat')+3.5,.07,.03,den=(.03,.09));m.chew(f,e('post'),.17,.05,.75);m.chew(e('post'),e('wait'),.12,.09,.7)
        for i in range(9):m.put(f+.2+i*.45+rng.uniform(0,.2),tear(rng.uniform(.18,.4)),.075,rng.uniform(-.6,.6))
        for i in range(5):m.put(e('post')+.3+i*.75,tear(.3),.07,-.1)
        m.put(e('fern')+1.18,tear(.28),.15,.1);m.chew(e('fern')+1.4,e('wait'),.17,.11,.2,.8)
        fire(m,e('wait'),e('gone'),.05);m.chew(e('eat')+.3,e('eat')+4.6,.22,.085,.2,.6)
        for i in range(8):m.put(e('eat')+.35+i*.53,tear(.24),.10,.15)
        m.chew(e('dry')+.02,e('dry')+.85,.17,.12,.15,.4);m.put(e('dry')+.95,lp(swish(.18,120,600),500),.18)
        g=e('gone');m.boots(g,g+2.1,.28,.02,p=.7);m.put(g+.45,swish(.3,2500,8000),.05);m.put(g+2.0,swish(.6,120,700),.12);m.put(g+2.66,add(thud(55,.3,1.2),thud(92,.12),.3*tap(200,1600,.03)),.42)
        fire(m,e('sewc'),e('finc'),.018);fire(m,e('finc'),e('push')+3.9,.05);m.put(e('sewc')+3.9,ring([2093,4186],[.5,.2],[.25,.08],.9),.0)
    else:
        m=Mix(TOT/24,room=.30,wet=.08,tone=.016,hum=0);x=lp(noise(TOT/24),300)*.05*(1+.4*np.sin(T(TOT/24)*.5));m.put(0,x,.5)
        for t_ in(3.1,9.4,18.7,27.5):m.put(t_,swish(3.4,90,500),.045,rng.uniform(-.5,.5))
        for t_ in(1.2,1.5,7.9,14.6,22.2,31.):m.put(t_,np.sin(2*np.pi*(2900*T(.13)+500*np.sin(T(.13)*60)))*np.hanning(int(.13*SR)),.010,.6)
        L=e('fall');fire(m,0,L,.045);m.put(e('est')+2.9,swish(.9,120,700),.10)
        hp=10;h0=e('out')-.12
        for i in range(1,hp+1):
            q=h0+i*.458
            if q<e('two'):m.put(q,can(),.16+.012*i,.15)
        b=e('beans')
        for t0,t1,g in((b+.5,e('nice'),.10),(e('nice'),e('love'),.05),(e('love'),e('clk'),.05)):
            t=t0
            while t<t1:u=(t-t0)/(t1-t0);r=T(.09);f0=rng.uniform(160,420);m.put(t,np.sin(2*np.pi*(f0*r+f0*3*r*r))*np.exp(-r/.025),g*rng.uniform(.4,1)*(min(1,u*2) if t0==b+.5 else 1),rng.uniform(-.2,.2));t+=rng.exponential(.06 if g>.06 else .11)
        l=e('love')+2.9;r=T(2.9);sir=np.sin(2*np.pi*np.cumsum(620+260*np.sin(2*np.pi*r*.9-1.2))/SR)*np.interp(r,[0,1.6,2.2,2.9],[.25,1,.6,0]);m.put(l-.9,bp(sir,400,2600),.085,-.3)
        r=T(2.6);eng=bp(np.sign(np.sin(2*np.pi*np.cumsum(np.interp(r,[0,1.9,2.6],[58,34,28]))/SR)),30,400)*np.interp(r,[0,1.2,2.6],[.2,1,.5]);m.put(l-.1,eng,.12);m.put(l+1.55,swish(.6,1500,5200),.06);m.put(l+2.15,swish(.45,2500,9000,2),.16)
        z=e('clk');r=T(L-z);m.put(z,bp(np.sign(np.sin(2*np.pi*27*r)),30,300)*np.minimum(1,(L-z-r)/.2),.055);m.put(z+.3,tap(1500,6000,.02),.10);m.put(z+.8,tap(1500,6000,.02),.08)
        h=e('hoses')
        for i,(q,p) in enumerate(((.35,-.2),(.55,.35),(.72,0))):m.put(h+q,add(tap(700,4000,.02),ring([880,1720],[.05,.03],[.3,.2],.2)),.20,p)
        m.put(h+.2,swish(.6,200,1200),.10);m.put(e('chief')+.5,swish(.3,2500,8000),.05)
        for i in range(5):m.put(L+.02+i*.18,add(thud(75,.05),.5*tap(150,900,.03)),.24)
        for i,q in enumerate((1.40,1.62,1.78)):m.put(L+q,add(thud(48+10*i,.16,.7),lp(swish(.25,80,500),400)),.50/(1+i))
        w=e('eelw')
        for q in(.25,.9):m.put(w+q,add(thud(85,.05),.6*tap(1500,6000,.02)),.12,.3)
        c=e('eelc');m.put(w+1.05,lp(swish(1.0,150,900),700),.10,.3);r=T(.9);m.put(c-.02,bp(np.sign(np.sin(2*np.pi*np.cumsum(np.interp(r,[0,.9],[26,48]))/SR)),200,2200)*np.hanning(len(r)),.035,.2)
        m.put(c+.55,add(swish(.55,250,1700),bp(noise(.6),900,3500)*np.hanning(int(.6*SR))*.5),.20,.1);m.put(c+1.14,add(tap(900,4500,.02),tap(300,1500,.03)),.25)
        for q in(1.5,1.95,2.4,3.1,3.9):m.put(c+q,np.sin(2*np.pi*(700*T(.06)-2600*T(.06)**2))*np.exp(-T(.06)/.015),.045,.1)
    m.write(O+N+'_sfx.wav',.04)
json.dump(dict(lines=[[l,round(e(s)+o,3)] for l,s,o in LN]),open(O+N+'.json','w'));print(N,TOT,TOT/24)
if 'vid' in sys.argv:
    miss=[i for i in range(TOT) if not os.path.exists(W+f'fr/{i:05d}.jpg')];assert not miss,('missing',len(miss),miss[:5])
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',W+'fr/%05d.jpg','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','-r','24','-movflags','+faststart',O+N+'.mp4'],check=True)
    ks=[int(a+k*.6) for n,a,k in ed];ims=[Image.open(W+f'fr/{k:05d}.jpg').resize((480,270)) for k in ks];S=Image.new('RGB',(1920,270*-(-len(ims)//4)));[S.paste(x,(i%4*480,i//4*270)) for i,x in enumerate(ims)];S.save(O+N+'.jpg',quality=88)
