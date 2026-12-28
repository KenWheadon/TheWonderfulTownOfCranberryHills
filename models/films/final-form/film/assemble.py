"""Final Form: joins the delivered clips, music, dialogue and effects. assemble.py out.mp4 [scene,scene] ; missing clips become a slate."""
import json,os,sys,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
SR=48000;D='~/w/share/';W=os.environ.get('WORK','~/w/asm');os.makedirs(W,exist_ok=True);rng=np.random.default_rng(3)
CUT=[('c0',80),('titles',20),('s1',45),('s2',65),('s3',70),('b1',25),('s4',45),('s5',45),('s6',40),('s7a',50),('s7b',15),('b2',25),('s8',45),('s9',50),('s10',60),('b3',25),('s11',45),('s12',75),('s13a',10),('s13b',30),('tag',35)]
bp=lambda x,lo,hi,o=2:sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
lp=lambda x,f,o=2:sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
hz=lambda m:440*2**((m-69)/12)
_c={}
def pluck(m,d=1.2,b=.5):
    """soft plucked string with a little body; b brighter"""
    if (m,d,b) not in _c:
        n=int(d*SR);t=np.arange(n)/SR;f=hz(m);x=sum(np.sin(2*np.pi*f*k*t*(1+.0002*k*k))*(b**(k-1))/k**.7*np.exp(-t*(2.2+1.5*k*b)/d**.6) for k in range(1,9) if f*k<16000);x*=np.minimum(1,t/.004)*np.minimum(1,(d-t)/.03);_c[m,d,b]=x/abs(x).max()
    return _c[m,d,b]
def tuba(m,d):
    n=int(d*SR);t=np.arange(n)/SR;f=hz(m);x=np.tanh(1.6*(np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)+.2*np.sin(6*np.pi*f*t)));return lp(x,700)*np.minimum(1,t/.03)*np.exp(-t/(d*.6))*np.minimum(1,(d-t)/.05)
def choir(ms,d,a=.8,r=1.2,v='aa'):
    """detuned voices through vowel resonances"""
    n=int(d*SR);t=np.arange(n)/SR;o=np.zeros((n,2));F={'aa':((730,1),(1090,.6),(2500,.25)),'oo':((320,1),(800,.35),(2300,.06))}[v]
    for m in ms:
        for k in range(5):
            f=hz(m)*(1+rng.normal(0,.0028));ph=2*np.pi*np.cumsum(f*(1+.006*np.sin(2*np.pi*(4.8+.3*k)*t+k*2)*np.minimum(1,t/1.)))/SR+rng.uniform(0,6);s=sum(np.sin(j*ph)/j for j in range(1,int(min(22,9000/f))));p=.5+.4*np.sin(k*2.1+m);o[:,0]+=s*(1-p);o[:,1]+=s*p
    y=sum(g*np.stack([bp(o[:,c],f/1.18,f*1.18,1) for c in(0,1)],1) for f,g in F);y/=abs(y).max();e=np.minimum(1,t/a)*np.minimum(1,(d-t)/r);return y*np.maximum(0,e)[:,None]
class Bus:
    def __init__(s,n):s.x=np.zeros((n+SR*5,2));s.n=n
    def put(s,t,x,g=1,pan=0):
        i=int(t*SR)
        if i<0 or i>=s.n:return
        x=np.asarray(x);x=x if x.ndim==2 else np.stack([x*np.sqrt((1-pan)/2)*1.41,x*np.sqrt((1+pan)/2)*1.41],1);x=x[:len(s.x)-i];s.x[i:i+len(x)]+=x*g
BAS=[45,48,52,51,50,53,57,56,45,48,52,54,52,50,47,44];TOP=[(None,69),(72,None),(None,76),(75,None),(None,74),(77,None),(76,74),(None,71),(None,69),(72,74),(None,76),(None,78),(76,None),(None,74),(71,None),(None,None)]
def walk(B,a,b,beat=.52,g=.3,mel=1,tr=0,start=0):          # Finley: the walking bass of his shorts
    t=a;i=start
    while t<b-.1:
        B.put(t,pluck(BAS[i%16]+tr,1.,.2),g)
        if mel:
            for q,m in enumerate(TOP[i%16]):
                if m:B.put(t+q*beat*.62,pluck(m+tr,.5,.7),g*.4,.3)
        x=bp(rng.standard_normal(int(.05*SR)),5000,12000)*np.exp(-np.arange(int(.05*SR))/SR/.012);B.put(t+beat*.62,x,g*.10,-.2);t+=beat;i+=1
def waltz(B,a,b,beat=.44,g=.3,mel=1,tr=0):                   # the Bureau and Sewer Man: tired municipal waltz
    C=[(45,57,60,64),(40,56,59,62),(45,57,60,64),(38,57,62,65),(43,55,59,62),(36,55,60,64),(40,56,62,64),(45,57,60,64)];M=[76,None,72,74,71,68,69,None,72,77,None,74,74,71,None,72,None,67,71,74,None,69,None,None];t=a;i=0
    while t<b-.1:
        c=C[i//3%8]
        if i%3==0:B.put(t,tuba(c[0]+tr,.7),g*.55)
        else:
            for m in c[1:]:B.put(t,pluck(m+tr,.3,.3),g*.22,-.25)
        m=M[i%24]
        if mel and m:B.put(t,pluck(m+tr,.8,.75),g*.5,.25)
        t+=beat;i+=1
def scamper(B,a,b,beat=.155,g=.3):                             # gnomes
    P=[57,60,64,60,58,61,65,61,59,62,66,62,60,63,67,63];t=a;i=0
    while t<b-.1:
        k=(t-a)/(b-a);B.put(t,pluck(P[i%16]+12*(i//32%2),.22,.75),g*(.4+.5*k),.3*(-1)**i)
        if i%4==0:B.put(t,tuba(33+(i//4%4),.3),g*.6)
        t+=beat;i+=1
def drone(B,a,b,ms=(33,40,45),g=.12):B.put(a,choir(ms,b-a,1.5,1.5,'oo'),g)
def love(B,a,b,g=.3):
    C=[(45,52,60,64),(41,53,57,64),(48,55,60,64),(43,50,59,62)];t=a;i=0
    while t<b-.4:
        c=C[i%4];B.put(t,choir(c,min(3.4,b-t),.7,1.,'oo'),g*.35)
        for k,m in enumerate(c+(c[2]+12,)):B.put(t+k*.36,pluck(m+12,1.6,.35),g*.42,(-.3,.3)[k%2])
        t+=2.9;i+=1
def jingle(B,a,b,g=.4):
    M=[72,76,79,76,77,81,79,None,72,76,79,84,83,79,76,None];C=[48,53,48,43];t=a;i=0
    while t<b-.05:
        c=C[i//4%4]
        if i%2==0:B.put(t,tuba(c-12+(7 if i%4 else 0),.22),g*.5)
        else:
            for m in(12,16,19):B.put(t,pluck(c+m,.16,.7),g*.25,-.3)
        if M[i%16]:B.put(t,pluck(M[i%16],.35,.85),g*.6,.2)
        t+=.19;i+=1
def chord(B,t,ms,d=3,g=.4):B.put(t,choir(ms,d,.12,d*.6),g)
def sting(B,t,g=.45):
    for m in(33,45,48,52,54):B.put(t,pluck(m,2.2,.6),g*.6,rng.uniform(-.4,.4))
def music(n,B,d,L):
    """L: start seconds of the lines, so that music gets out of the way of the jokes"""
    at=lambda k,o=0,df=0:L.get(k,df)+o
    if n=='c0':walk(B,.3,at('c0_01',-1.4,12),.56,.26);walk(B,at('c0_08',0,50),d-2.5,.60,.13,0);sting(B,d-1.2)
    if n=='titles':
        X=[0,3.21,5.29,7.38,9.46,11.54,13.54,16.13];H=[(45,57,61,64,69),(42,54,61,64,69),(38,54,57,62,66),(40,52,59,64,68),(45,57,61,64,73),(38,54,62,66,74),(40,56,59,64,71),(40,56,59,62,68,76)]
        for t,u,m in zip(X,X[1:]+[17.4],H):B.put(t,choir(m,u-t+.5,.25,.5),.26);B.put(t,tuba(m[0]-12,.8),.2)
        B.put(17.25,choir((33,45,57,64,69,73,76,81),2.7,.06,1.9),.5);B.put(17.25,tuba(33,2.),.35)
    if n=='s1':walk(B,0,d-.6,.54,.17,0)
    if n=='s2':drone(B,0,min(16,at('s2_03',0,16)),(38,45,50),.12);chord(B,at('s2_07',-2.2,38),(45,52,57,61,64),3.2,.22);walk(B,at('s2_13',.6,58),d-.3,.5,.2)
    if n=='s3':waltz(B,0,at('s3_02',-.8,55),.46,.26);sting(B,d-3.6,.4);chord(B,d-3.5,(33,45,52,57,60),3.4,.2)
    if n=='b1':jingle(B,0,19.4,.32)
    if n=='s4':waltz(B,0,d-2.4,.50,.13,0)
    if n=='s5':drone(B,0,d,(36,43,48),.10);B.put(at('s5_04',1.3,16),pluck(48,2.4,.3),.3)
    if n=='s6':walk(B,.4,at('s6_01',-.5,20),.62,.2,1,3);walk(B,at('s6_03',3.4,33),d-.3,.62,.16,0,3)
    if n=='s7a':waltz(B,0,at('s7_01',-.7,9),.50,.18);t=at('s7_03',2.,26);chord(B,t+2,(45,57,64,69,73),4.5,.32);love(B,t+6.2,at('s7_04',-.7,41),.22)
    if n=='s7b':drone(B,0,at('s7_05',-.3,6),(38,41,44),.14);scamper(B,at('s7_05',2.8,9),d-.05,.17,.22)
    if n=='b2':jingle(B,0,11.3,.34);jingle(B,19.8,d-.4,.28)
    if n=='s8':scamper(B,0,at('s8_01',-1.2,24),.15,.30);drone(B,at('s8_02',-1,30),d,(33,40,45),.10)
    if n=='s9':chord(B,.6,(45,52,57,61,64,69),6,.30);drone(B,at('s9_04',.8,27),d,(32,39,44),.13)
    if n=='s10':love(B,1.5,at('s10_09',-2.6,40),.17);scamper(B,at('s10_10',2.8,48),d-2.2,.2,.18);sting(B,d-1.9,.4)
    if n=='b3':love(B,0,d-5,.16)
    if n=='s11':drone(B,0,at('s11_03',-.2,20),(32,39,44),.12);love(B,at('s11_05',-1.6,28),d,.20)
    if n=='s12':
        drone(B,0,at('s12_01',-.4,12),(38,45,50),.12);walk(B,at('s12_01',1.6,14),at('s12_02',-.5,30),.36,.22,0)
        for k in range(5):B.put(at('s12_04',-1.2,38)+k*(at('s12_08',-4,52)-at('s12_04',-1.2,38))/5,pluck(40,3.,.8),.30)
        scamper(B,at('s12_07',1.1,45),at('s12_08',-4.5,51),.145,.28);love(B,at('s12_10',1.6,66),d,.22)
    if n in('s13a','s13b'):love(B,0,d,.22)
    if n=='tag':waltz(B,.5,at('t_02',-1.6,22),.56,.24,1);chord(B,at('t_02',-7,16),(48,55,60,64,67),4.5,.16);scamper(B,at('t_02',3.2,27),d-1.6,.15,.32);sting(B,d-1.2,.35)
ir=np.stack([rng.standard_normal(int(1.1*SR))*np.exp(-np.arange(int(1.1*SR))/SR/.24) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
rev=lambda x,w:x+w*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1)
WET=dict(s3=.34,s4=.30,s7a=.22,s7b=.32,s8=.32,s9=.24,s11=.30,s5=.16)
def rs(p):
    x,r=sf.read(p,always_2d=True);return x if r==SR else resample_poly(x,SR,r)
def dur(p):return float(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',p]).split()[0].strip(b','))/24
def clear(x):
    # phone-friendly voice: cut rumble, lift the 2-5 kHz consonants, even out loud and quiet words, then set every line to one level
    x=x-lp(x,90);x=x+.55*bp(x,2000,5200);e=np.sqrt(np.maximum(lp(x**2,9),1e-9));r=np.sqrt((x[abs(x)>.02]**2).mean());x=x*np.clip(r/np.maximum(e,.12*r),.5,2.2)**.55
    return x*.13/np.sqrt((x[abs(x)>.02]**2).mean())
def scene(n,plan):
    v=D+f'clips/{n}.mp4';ok=os.path.exists(v);d=dur(v) if ok else plan;j=D+f'clips/{n}.json';ls=json.load(open(j))['lines'] if os.path.exists(j) else [];N=round(d*SR)
    V,M,F=Bus(N),Bus(N),Bus(N);act=np.zeros(N+SR*5)
    for k,t in ls:
        x=rs(D+f'voices/{k}.wav')[:,0];x=clear(x)
        if k in('s5_09',):x=np.tanh(bp(x,420,3200)*3)*.4
        V.put(t,x);i=int(t*SR);act[max(0,i-SR//8):i+len(x)+SR//5]=1
    music(n,M,d,dict(map(tuple,ls)));s=D+f'clips/{n}_sfx.wav'
    if os.path.exists(s):
        x=rs(s);x=x if x.shape[1]==2 else np.repeat(x,2,1);F.put(0,x)
    duck=1-.72*np.clip(lp(act,5),0,1)[:,None];y=rev(V.x,.4*WET.get(n,.08))   # little echo, so words stay clear on a phone
    y=y+M.x*duck*.62+F.x*.75*(1-.5*(1-duck)/.72);return y,d,ok
if __name__=='__main__':
    out=sys.argv[1];pick=sys.argv[2].split(',') if len(sys.argv)>2 else None;C=[(n,p) for n,p in CUT if not pick or n in pick];parts=[];pos=0;au=[]
    for n,p in C:
        y,d,ok=scene(n,p);au.append((pos,y,round(d*SR)));q=f'{W}/{n}.mp4'
        if ok:q=(W+f'/st/{n}.mp4') if os.path.exists(W+f'/st/{n}.mp4') else D+f'clips/{n}.mp4'
        else:subprocess.run(['ffmpeg','-y','-v','error','-f','lavfi','-i',f'color=0x202024:s=1280x720:r=24:d={d},drawtext=text=\'{n}\':fontcolor=white:fontsize=60:x=(w-tw)/2:y=(h-th)/2','-c:v','libx264','-preset','ultrafast','-pix_fmt','yuv420p',q],check=True)
        parts.append(q);print(f'{int(pos//60)}:{pos%60:05.2f} {n} {d:.2f}s','' if ok else 'MISSING',flush=True);pos+=d
    A=np.zeros((round(pos*SR)+SR*6,2))
    for t,y,n in au:
        i=round(t*SR);e=n+int(.35*SR);y=y[:e].copy();y[n:]*=np.linspace(1,0,len(y)-n)[:,None];A[i:i+len(y)]+=y     # tails ring over the cut a little
    A=A[:round(pos*SR)];sf.write(W+'/mix_raw.wav',A/max(1,abs(A).max()/.95),SR,subtype='PCM_24')
    open(W+'/l.txt','w').write(''.join(f"file '{q}'\n" for q in parts))
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',W+'/l.txt','-i',W+'/mix_raw.wav','-af','acompressor=threshold=-20dB:ratio=2:attack=12:release=220:makeup=1.5,loudnorm=I=-14:TP=-2:LRA=7,alimiter=limit=0.7:level=0:attack=3:release=60','-ar','48000','-c:v','copy' if len({1})==1 else 'libx264','-c:a','aac','-b:a','256k','-aac_pns','0','-aac_tns','0','-movflags','+faststart',out],check=True);print('TOTAL',pos,out)
