"""strut.py : the Zebra's own music, a 1980s strut in E minor, as it was played in Nobody in My House. from strut import *"""
from sound import *
hz=lambda m:440*2**((m-69)/12)
def pluck(m,d,br=.5,dec=.9965):
    n=int(SR/hz(m)); L=int(d*SR); o=np.empty(L); buf=filt(rng.normal(size=max(n,16)*4),0,2500+6000*br)[:n]; buf/=abs(buf).max()+1e-9; k=0
    while k<L: m_=min(n,L-k); o[k:k+m_]=buf[:m_]; buf=dec*(.5*buf+.5*np.roll(buf,1)) if br<.8 else dec*(.78*buf+.22*np.roll(buf,1)); k+=n
    return fade(o,.001,.04)
def vibes(m,d=1.4): x=np.arange(int(d*SR))/SR; return fade((np.sin(2*np.pi*hz(m)*x)+.25*np.sin(2*np.pi*4*hz(m)*x)*np.exp(-x*9))*np.exp(-x*2.6)*(1+.25*np.sin(2*np.pi*5*x)),.002,.2)
def snap(): x=np.arange(int(.06*SR))/SR; return fade(filt(rng.normal(size=len(x)),1400,5200)*np.exp(-x*75),.001,.02)
def hat(l=.05): return fade(filt(rng.normal(size=int(l*SR)),6000,15000)*np.exp(-np.arange(int(l*SR))/SR*60),.001,.02)

def saw(f,L): x=np.arange(L)/SR; return 2*((f*x)%1)-1
def sbass(m,d):         # slap synth bass
    L=int(d*SR); x=np.arange(L)/SR; a=np.sign(np.sin(2*np.pi*hz(m)*x))*.5+saw(hz(m)*1.004,L)*.6; lo=filt(a,30,420); br=filt(a,30,2400); return fade((lo+br*np.exp(-x*16)*.8)*np.exp(-x*2.2),.002,.03)
def kik(): x=np.arange(int(.28*SR))/SR; return fade(np.sin(2*np.pi*np.cumsum(48+120*np.exp(-x*38))/SR)*np.exp(-x*11),.001,.04)
def snr():              # big gated snare
    x=np.arange(int(.26*SR))/SR; return fade((filt(rng.normal(size=len(x)),400,8000)*.5+.5*np.sin(2*np.pi*190*x)*np.exp(-x*30))*np.where(x<.19,1.-.9*x/.19*.5,np.exp(-(x-.19)*90)*.5),.001,.02)
def clav(m,d=.16,w=1200): L=int(d*SR); x=np.arange(L)/SR; a=filt(saw(hz(m),L)*np.exp(-x*9),250,w+1800); return fade(a,.001,.03)
def brass(ms,d,g=1.):   # stab
    L=int(d*SR); x=np.arange(L)/SR; a=sum(saw(hz(m)*q,L) for m in ms for q in(.997,1.003)); return fade(filt(a,180,1400+2400*g)*np.minimum(1,x/.02)*(.55+.45*np.exp(-x*6))/len(ms),.008,.06)
def lead(m,d): L=int(d*SR); x=np.arange(L)/SR; f=hz(m)*(1+.006*np.sin(2*np.pi*5.5*x)*np.clip((x-.12)/.15,0,1)); return fade(filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.6,150,2600),.01,.05)
KI,SN,HT,HO_=kik(),snr(),hat(.05),hat(.14)
BL=[(0,28),(.75,28),(1.5,40),(2.,31),(2.75,33),(3.25,34),(3.5,35)]; BL2=[(0,33),(.75,33),(1.5,45),(2.,31),(2.75,31),(3.25,30),(3.5,29)]
CH=[(.5,(64,67,71)),(1.75,(64,67,74)),(2.5,(62,67,71)),(3.75,(64,69,73))]
MEL=[(0,76,.45),(.75,79,.2),(1,76,.2),(1.5,74,.45),(2.5,71,.9),(4,69,.45),(4.75,71,.2),(5,74,.45),(6,76,1.4)]
def groove(L,bpm=102,mel=1,br=1,dr=1,cl=1,start=0):
    B=60/bpm; o=np.zeros((int(L*SR)+3*SR,2))
    def ad(a,t,g,p=0.):
        i=int(round(t*SR))
        if 0<=i<int(L*SR): a=a[:len(o)-i]; o[i:i+len(a),0]+=a*g*(1-max(0,p)); o[i:i+len(a),1]+=a*g*(1+min(0,p))
    for bar in range(-1,int(L/(4*B))+2):
        z=lambda q:(bar*4+q-start)*B
        for q,m in(BL2 if bar%4==3 else BL): ad(sbass(m,.42*B*1.6),z(q),.42)
        if dr:
            for q in(0,1.75,2.5): ad(KI,z(q),.75)
            for q in(1,3): ad(SN,z(q),.34)
            for k in range(8): ad(HO_ if k==7 else HT,z(k*.5),.10 if k%2 else .06,-.3)
        if cl: [ad(clav(m-12,.15),z(q),.09,.4) for q,c in CH for m in c]
        if br and bar%2==1: [ad(brass((64,67,71,76),d*B),z(q),.20,-.25) for q,d in((2.5,.22),(3.,.22),(3.5,.45))]
        if mel and bar%2==0: [ad(lead(m,d*B),z(q),.10,.1) for q,m,d in MEL]
    return o[:int(L*SR)]
def chase(L,bpm=164,up=0):
    B=60/bpm; o=np.zeros((int(L*SR)+2*SR,2))
    def ad(a,t,g,p=0.):
        i=int(round(t*SR))
        if 0<=i<int(L*SR): a=a[:len(o)-i]; o[i:i+len(a),0]+=a*g*(1-max(0,p)); o[i:i+len(a),1]+=a*g*(1+min(0,p))
    for b in range(int(L/B)+1):
        for k in(0,.5): ad(sbass((28,28,31,33,34,33,31,30)[b%8]+(12 if k else 0)+up,.4*B),(b+k)*B,.40); ad(HT,(b+k)*B,.10,-.3)
        ad(KI,b*B,.6)
        if b%2: ad(SN,b*B,.30)
        if b%4==0: ad(brass((64+up,67+up,70+up),.3*B),b*B,.17,-.2)
        if b%4==2: ad(brass((65+up,68+up,71+up),.3*B),(b+.5)*B,.17,.2)
    return o[:int(L*SR)]
def lay(x,a,g,i=.01,o=.05): x=x.copy()*g; m,k=int(o*SR),int(i*SR); x[-m:]*=np.linspace(1,0,m)[:,None]; x[:k]*=np.linspace(0,1,k)[:,None]; j=int(a*SR); x=x[:N-j]; mu[j:j+len(x)]+=x
def stab(t,ms=(52,58,64,70),g=.26,d=.5): put(mu,brass(ms,d),t,g); put(mu,KI,t,.7); put(mu,SN,t,.28)          # the needle comes off the record
