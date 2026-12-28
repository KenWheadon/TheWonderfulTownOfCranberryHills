# effects and room tone for s12 and s13b, all synthesised; also writes the line start times
import numpy as np,json,sys,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;ED={}
for f in 'sob':
    for n,a,k in json.load(open(f'~/w/g7/edit_{f}.json')):ED[n]=k/24
rng=np.random.default_rng(7)
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,min(hi,23000)],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,fs=SR,output='sos'),x)
def nz(d):return rng.standard_normal(int(d*SR))
def env(d,a,r,p=1):n=int(d*SR);t=np.arange(n)/SR;return np.minimum(1,t/max(a,1e-4))*np.minimum(1,(d-t)/max(r,1e-4)).clip(0)**p
def dec(d,tau):return np.exp(-np.arange(int(d*SR))/SR/tau)
class Mix:
    def __init__(s,order):
        s.at={};t=0
        for n in order:s.at[n]=t;t+=ED[n]
        s.T=t;s.b=np.zeros((int(round(t*SR)),2))
    def add(s,x,t,g=1,pan=0):
        i=int(t*SR);x=np.asarray(x)*g;x=x[:max(0,len(s.b)-i)];th=(pan+1)*np.pi/4;s.b[i:i+len(x),0]+=x*np.cos(th)*1.2;s.b[i:i+len(x),1]+=x*np.sin(th)*1.2
    def on(s,n,x,t=0,g=1,pan=0):s.add(x,s.at[n]+t,g,pan)
    def out(s,fn,peak=10**(-7/20)):
        m=abs(s.b).max();s.b*=min(1,peak/m);print(fn,round(s.T,3),'peak dB',round(20*np.log10(abs(s.b).max()),1));sf.write(fn,s.b,SR,subtype='PCM_16')
def crackle(d,k=1):
    x=bp(nz(d),90,900)*.05*(1+.5*np.sin(np.arange(int(d*SR))/SR*7.3))
    for _ in range(rng.poisson(16*d*k)):
        i=rng.integers(0,len(x)-900);x[i:i+800]+=bp(nz(800/SR),900,9000,1)*dec(800/SR,.0022)*rng.uniform(.05,.35)
    return x*env(d,.04,.05)
def tss(d=1.1):return bp(nz(d),2500,12000)*env(d,.008,d*.9,2)
def snap():return bp(nz(.12),700,9000)*dec(.12,.010)+.7*np.sin(2*np.pi*1900*np.arange(int(.12*SR))/SR)*dec(.12,.008)
def thud(f=90,tau=.09,click=.3):t=np.arange(int(.5*SR))/SR;return np.sin(2*np.pi*(f*t+f*.02*(1-np.exp(-t*40))))*np.exp(-t/tau)+click*bp(nz(.5),300,4000)*np.exp(-t/.012)
def step_(k=1):return thud(75*k,.045,.5)*.6
def bell(d=5.4):
    t=np.arange(int(d*SR))/SR;f0=196.;x=0
    for r,a,ta in((.5,.5,3.2),(1,.9,2.2),(1.19,.55,1.6),(1.5,.45,1.2),(2,.6,1.0),(2.52,.25,.6),(3.01,.22,.45),(4.1,.12,.25)):x=x+a*np.sin(2*np.pi*f0*r*t+r)*np.exp(-t/ta)
    return (x*np.minimum(1,t/.002)+.4*bp(nz(d),800,5000)*np.exp(-t/.015))*env(d,.001,.4)
def slurp(d,k=1):
    t=np.arange(int(d*SR))/SR;f=500+900*(t/d)**2+160*np.sin(t*31);c=np.sin(2*np.pi*np.cumsum(f)/SR);n=bp(nz(d),500,3800);return (n*(.55+.45*np.sin(t*2*np.pi*17+3*np.sin(t*5)))+.25*c*lp(abs(nz(d)),40))*env(d,.10,.05)*k
def squelch(d=.3,f=300):t=np.arange(int(d*SR))/SR;q=np.sin(2*np.pi*np.cumsum(f*(1+1.6*t/d))/SR);return (q*.5+bp(nz(d),300,2500)*.6)*np.sin(np.pi*t/d)**2
def scrape(d,lo=250,hi=2600):x=bp(nz(d),lo,hi);return x*(.6+.4*lp(nz(d),14)*8).clip(0,1.6)*env(d,.06,.12)
def rustle(d=.4):return bp(nz(d),1800,9000)*abs(lp(nz(d),25))*14*env(d,.05,.2)
def tone(m,g=.02):
    n=len(m.b)
    for c in(0,1):m.b[:,c]+=lp(rng.standard_normal(n),260)*g+bp(rng.standard_normal(n),300,1500)*g*.18
def bird(f=3200):t=np.arange(int(.16*SR))/SR;return np.sin(2*np.pi*np.cumsum(f+900*np.sin(t*55))/SR)*np.sin(np.pi*t/.16)**2
def rumble(d):t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*31*t)+.6*np.sin(2*np.pi*62.4*t+.5)+.3*np.sin(2*np.pi*93*t))*(1+.25*np.sin(2*np.pi*11*t))*env(d,.1,.1)+lp(nz(d),200)*.8*env(d,.1,.1)
O12='tear wet pen snap last write step bite five time ask slide enough gnomes butt filed read again hat cry'.split();O13='bath kid office eelw eelc'.split()
def s12():
    m=Mix(O12);tone(m,.05)
    for n in('tear','wet','pen','snap','last','write','step','ask','again'):m.on(n,crackle(ED[n]),0,.55,-.15)
    for n in('bite','five','slide','enough','butt','filed'):m.on(n,crackle(ED[n],.5),0,.14)
    m.on('tear',tss(1.1),4.65,.30,.15);m.on('wet',squelch(.10,900),.20,.35);m.on('wet',tss(1.4),.24,.42)
    for i,s in enumerate((0,.17,.34,.51)):m.on('snap',step_(1+.05*(i%2)),s,.40,.5)
    m.on('snap',rustle(.4),.3,.10,.4)
    for s in(.95,1.95,2.85):m.on('snap',snap(),s,.75,-.1);m.on('snap',snap(),s+.45,.10,.1)
    m.on('last',tss(.8),2.36,.34,-.2)
    for i in range(13):m.on('write',scrape(.13,1500,7000),.3+i*.195,.12+.06*(i%3==0))
    for i in range(3):m.on('step',step_(),.08+i*.36,.40,.6-.2*i)
    for s in(1.46,1.53,1.62):m.on('step',snap(),s,.40,.1)
    m.on('step',scrape(.15,300,2500),2.55,.16);m.on('step',squelch(.35,240),3.02,.30);m.on('step',squelch(.5,200),3.6,.36);m.on('step',squelch(.45,330),3.95,.34);m.on('step',slurp(.7),4.2,.22);m.on('step',thud(210,.05,.8),5.06,.45);m.on('step',thud(240,.03,.8),5.2,.2)
    b0=m.at['five']+.50;b5=m.at['filed']+.05
    for i in range(5):m.add(bell(),b0+(b5-b0)*i/4,.23 if i else .30,.1)
    m.on('five',snap(),.44,.18)
    for n,g in(('time',.16),('gnomes',.13),('cry',.08)):m.on(n,rumble(ED[n]),0,g)
    m.on('time',scrape(.5,900,5000),1.4,.16,-.3);m.on('time',thud(120,.05,.5),1.95,.25,-.3)
    m.on('slide',scrape(1.2,200,2400),.55,.34,-.1);m.on('slide',thud(150,.04,.4),1.76,.22,-.3)
    m.on('enough',bp(nz(.35),200,1800)*env(.35,.15,.18),.33,.28);m.on('enough',thud(48,.3,.0),.55,.30)
    for k in range(150):
        t=rng.uniform(.05,5.0);m.on('gnomes',thud(rng.uniform(150,260),.018,.9),t,.07+.10*np.exp(-((t-1.3)/.9)**2),rng.uniform(-.7,.7))
    m.on('enough',np.concatenate([thud(200,.018,.9)[:3600]*(.1+.9*i/14) for i in range(14)]),1.5,.16,-.3)
    m.on('gnomes',slurp(3.55),1.55,.42);m.on('gnomes',squelch(.16,700),5.12,.6);m.on('gnomes',thud(320,.05,.2),5.18,.35)
    m.on('butt',bp(nz(.18),200,1500)*env(.18,.12,.04),.88,.25);m.on('butt',thud(82,.13,.9),1.05,1.05);m.on('butt',thud(180,.05,.7),1.05,.5)
    m.on('read',rustle(.5),.15,.20,-.1);m.on('read',rustle(.3),4.2,.10);m.on('hat',rustle(.4),.4,.10);m.on('hat',scrape(.45,400,3000),2.65,.10,.1);m.on('hat',thud(140,.05,.4),3.6,.24)
    for s in(1.2,2.15,3.0):m.on('cry',bp(nz(.28),1300,5000)*env(.28,.10,.14),s,.13)
    m.out('~/w/g7/s12_sfx.wav')
    A=m.at;L=dict(s12_01=('pen',.55),s12_02=('step',4.05),s12_03=('bite',.85),s12_04=('time',.45),s12_05=('ask',.35),s12_06=('ask',2.55),s12_07=('enough',.55),s12_08=('read',.5),s12_09=('read',4.55),s12_10=('again',.45),s12_11=('hat',4.0))
    json.dump(dict(lines=[[k,round(A[n]+o,3)] for k,(n,o) in L.items()]),open('~/w/g7/s12.json','w'))
def s13():
    m=Mix(O13);tone(m,.03);d=ED['bath'];sh=bp(nz(d+.3),700,11000)*env(d+.3,.02,.3);m.on('bath',sh,0,.085,-.5);m.on('bath',lp(nz(d),500)*env(d,.05,.1),0,.05,-.4)
    for _ in range(60):m.on('bath',squelch(.05,rng.uniform(900,2200)),rng.uniform(0,d-.1),.05,-.5)
    m.on('bath',scrape(.45,150,1200),1.0,.30,.2);m.on('bath',rustle(.4),1.25,.18,.2)
    for s in(2.0,2.3,2.6):m.on('bath',scrape(.18,900,6000),s,.13,.2)
    m.on('kid',crackle(ED['kid']),0,.45,-.35);m.on('kid',thud(300,.02,1.2),5.35,.34,-.05);m.on('kid',rustle(.2),5.1,.10)
    m.on('office',crackle(ED['office']),0,.45,-.35);t=np.arange(int(ED['office']*SR))/SR;m.on('office',(np.sin(2*np.pi*120*t)+.4*np.sin(2*np.pi*240*t))*env(ED['office'],.05,.05),0,.012);m.on('office',rustle(.35),.1,.16,.4)
    for n,ts in(('kid',(.9,1.15,4.7,7.2)),('eelw',(.8,1.05,2.9,4.6,4.8,6.7)),('eelc',(.4,3.9,4.1))):
        for s in ts:m.on(n,bird(rng.uniform(2700,3800)),s,.035,rng.uniform(-.8,.8))
    e=m.at['eelw'];w=ED['eelw']+ED['eelc'];m.add(bp(nz(w),200,900)*(.6+.4*np.sin(np.arange(int(w*SR))/SR*.9))*env(w,.8,.05),e,.05);m.on('eelc',squelch(.16,520),2.62,.42);m.on('eelc',squelch(.10,800),2.80,.25)
    m.out('~/w/g7/s13b_sfx.wav');A=m.at;L=dict(s13_03=('bath',3.05),s13_04=('kid',.4),s13_05=('kid',2.05),s13_06=('kid',3.15),s13_07=('kid',5.35),s13_08=('office',.35),s13_09=('office',2.36),s13_10=('office',3.88),s13_11=('eelc',.85),s13_12=('eelc',3.25))
    json.dump(dict(lines=[[k,round(A[n]+o,3)] for k,(n,o) in L.items()]),open('~/w/g7/s13b.json','w'))
s12();s13()
