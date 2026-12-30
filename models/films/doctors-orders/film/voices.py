"""voices.py KOKORO_FOLDER [LINE...] : every spoken line of DOCTOR'S ORDERS, made with Kokoro (free, on this computer).
c the Cheeto Clown, d the doctor. The first letter of a line's name is who says it."""
import sys,os,json,re,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); SR=24000
# voice, speed, pitch (semitones), lift (semitones, same size of head), loud (1 = shouted)
WHO=dict(c=('am_adam+am_puck',.92,0,1.5),d=('bm_lewis',.92,0,0))
L=dict(
 d_bags=('How many bags a day?',{}),
 c_one=('Just one.',{'lift':1,'speed':.86}),
 c_time=('At a time.',{'lift':2}),
 d_no=('No more of these.',{'speed':.86}),
 c_my=('My Cheetos?!',{'lift':5,'loud':.8}),
 d_back=('You get them back,',{'speed':.92}),
 d_when=("when you follow doctor's orders.",{'speed':.92}),
 d_one=('One. Cut down.',{'speed':.84}),
 c_okay=('Okay!',{'lift':4,'loud':.4}),
 c_timber=('Timber!',{'lift':5,'loud':1,'speed':.66}),
 d_chips=('I meant the chips.',{'speed':.86}),
 c_down=("It's down.",{'lift':2}),
 d_two=('Two. Drop ten pounds.',{'speed':.86}),
 d_ow=('Ow.',{'speed':.75}),
 d_three=('Three. Watch what you eat.',{'speed':.88}),
 c_saw=('I saw everything.',{'speed':.84,'lift':0}),
 d_four=('Four. Get in shape.',{'speed':.86}),
 d_year=('That one takes a year.',{'speed':.92}),
 c_min=('One minute.',{'lift':2,'speed':.88}),
 d_tri=("That's a triangle.",{'speed':.84}),
 c_shape=("That's a shape!",{'lift':4,'loud':.5,'speed':.86}),
 d_orders=("Doctor's orders.",{'speed':.82}),
 c_hello=('Hello, beautiful.',{'lift':1,'speed':.80}),
 d_out=("You're out of shape.",{'speed':.84}),
 c_trap=('Trapezoid!',{'lift':4,'loud':.4,'speed':.80}),
)
LOUD=([0,300,700,1200,2200,3600,5500,9000,12000],[-8,-4,2,5,7,6,2,0,-3])
def cut(v,th=.012): on=np.where(abs(v)>th*abs(v).max()*2)[0]; return v[max(0,on[0]-120):on[-1]+360].copy()
def world(v,lift,wide=1.,eq=0.):
    import pyworld as pw
    v=np.ascontiguousarray(v,dtype=np.float64); f,t=pw.harvest(v,SR,f0_floor=60,f0_ceil=700); sp=pw.cheaptrick(v,f,t,SR); ap=pw.d4c(v,f,t,SR); on=f>0
    if on.any(): m=np.exp(np.log(f[on]).mean()); f[on]=np.clip(m*(f[on]/m)**wide*2**(lift/12),70,520)
    if eq: q=np.fft.rfftfreq((sp.shape[1]-1)*2,1/SR); sp=np.ascontiguousarray(sp*10**(np.interp(q,*LOUD)*eq/10))
    return pw.synthesize(f,sp,ap,SR)
def press(y,k): e=np.sqrt(np.convolve(y*y,np.ones(960)/960,'same'))+1e-4; z=y*(np.maximum(e,.03*e.max())/e.max())**(-.45*k); z/=np.sqrt((z[abs(z)>.02*abs(z).max()]**2).mean()); return np.tanh(z*(.5+.4*k))
sentences=lambda s:re.findall(r'\S.*?(?:(?<!\bMa)[.!?]+(?=\s|$)|$)',s.replace('...',' ,, ')) if 0 else re.findall(r'\S.*?(?:[.!?]+(?=\s|$)|$)',s)
def main():
    import warnings; warnings.filterwarnings('ignore'); from kokoro_onnx import Kokoro
    K=Kokoro(sys.argv[1]+'/kokoro-v1.0.onnx',sys.argv[1]+'/voices-v1.0.bin'); only=sys.argv[2:]; os.makedirs(H+'/../vo',exist_ok=True); W={}
    def raw(tx,voice,speed,pitch):
        n=voice.split('+'); st=sum(K.get_voice_style(x) for x in n)/len(n); r=2**(pitch/12); v,_=K.create(tx,voice=st,speed=min(2,max(.5,speed/r)),lang='en-gb' if voice[0]=='b' else 'en-us'); v=np.asarray(v,float).squeeze(); return np.interp(np.arange(int(len(v)/r))*r,np.arange(len(v)),v)
    for n,(tx,o) in L.items():
        if only and n not in only: continue
        vo,sp,pi_,li=WHO[n[0]]; sp=o.get('speed',sp); li=o.get('lift',li); lo=o.get('loud',0)
        if 'carrier' in o:          # one short word: say a sentence that ends in it, keep the last word
            v=cut(raw(o['carrier'],vo,sp,pi_)); e=np.convolve(abs(v),np.ones(240)/240,'same'); d=len(v); a,b=int(d*.55),int(d*.88); i=a+int(np.argmin(e[a:b])); S=[(v[i:],tx)]
        else: S=[(cut(raw(s,vo,sp,pi_)),s) for s in ([tx] if '...' in tx or tx.startswith("Ma'am") and 0 else sentences(tx))]
        P=[np.zeros(int(.04*SR))]; at=.04; T=[]
        for k,(v,s) in enumerate(S):
            if li or lo: v=world(v,li,1.+.35*lo+.03*li,lo)
            if lo: v=press(v,lo)
            v=v/np.sqrt((v[abs(v)>.05*abs(v).max()]**2).mean()); j=int(.008*SR); v[:j]*=np.linspace(0,1,j); v[-j*3:]*=np.linspace(1,0,j*3)
            if k: g=o.get('gap',.22); P.append(np.zeros(int(g*SR))); at+=g
            P.append(v); T.append([round(at,2),round(at+len(v)/SR,2),re.sub('[^a-z ]','',s.lower()).strip()]); at+=len(v)/SR
        y=np.concatenate(P+[np.zeros(int(.08*SR))]); y=y/abs(y).max()*.85
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-q:a','2',f'{H}/../vo/{n}.mp3'],input=y.astype('<f4').tobytes(),check=True); json.dump(T,open(f'{H}/../vo/{n}.json','w')); print(n,round(at,2),flush=True)
def merge():
    W={}
    for n in L:
        p=f'{H}/../vo/{n}.json'
        if os.path.exists(p): W[n]=json.load(open(p))
    json.dump(W,open(H+'/words.json','w'))
if __name__=='__main__': main(); merge()
