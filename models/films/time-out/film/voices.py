"""voices.py KOKORO_FOLDER [names] : the spoken lines of Time Out. Doreen (d) and Mr. Noon (n) in the voices they already have  and Vice Principal Void (v): an English lady and an English gentleman at once, with something under the floor that says the same."""
import sys,os,json,re,subprocess,warnings,numpy as np; warnings.filterwarnings('ignore')
from singer import SR,mp3,words
from scipy.signal import butter,sosfilt
D='af_sarah+af_kore'; N='am_fenrir+am_onyx'; VO_='bf_emma+bm_lewis'
LINES=dict(
 d_last=(['Last slice.'],D,.86,-1), n_that=(["Ma'am.",.18,"I'd like that one."],N,.86,-1),
 v_point=(['We do not point.'],VO_,.86,-2), v_three=(['Three seconds.'],VO_,.86,-2), v_welcome=(['Welcome back.'],VO_,.86,-2),
 n_chair=(['I named the chair.'],N,.72,-2), d_what=(["What'd you name it, hon?"],D,.90,-1), n_name=(['Chair.'],N,.70,-2), d_fine=(["He'll be fine in a few minutes."],D,.92,-1),
 v_lean=(['We do not lean.'],VO_,.94,-2),
 v_crumbs=(['No crumbs.'],VO_,.86,-2), v_loud=(['Too loud.'],VO_,.86,-2), v_stare=(['No staring.'],VO_,.86,-2), v_elbows=(['No elbows.'],VO_,.86,-2),
 v_work=(['Did it work?'],VO_,.86,-1.5), d_dbl=(["I work doubles, hon."],D,.86,-1), v_pie=(['One pie, please.'],VO_,.86,-2),
 n_next=(['Excuse me.',.15,'I was next.'],N,.84,-1), v_cut=(['I cut in line.'],VO_,.86,-2), v_wrong=(['That is wrong.'],VO_,.86,-2), v_three2=(['Three seconds.'],VO_,.86,-2),
 d_how=(['How was it?'],D,.88,-1), v_short=(['Too short.'],VO_,.86,-2))
H=os.path.dirname(os.path.abspath(__file__))
def clean(s): return re.sub("[^a-z ]",'',s.lower()).strip()
def style(K,v):
    L=[(q.split('*')+['1'])[:2] for q in v.split('+')]; w=sum(float(x) for _,x in L); return sum(K.get_voice_style(n)*(float(x)/w) for n,x in L)
def under(v):
    """an octave lower and a moment later, only the bottom of it"""
    x=np.arange(len(v)); f=int(.04*SR); o=np.zeros(len(v)+f); w=np.hanning(f)      # grains, so that it stays as long as it was
    for i in range(0,len(v)-f,f//4):
        s=i; g=np.interp(s+np.arange(f)*.5,x,v)*w; o[i:i+f]+=g*.5
    o=sosfilt(butter(4,[70,900],'band',fs=SR,output='sos'),o)[:len(v)]; o=np.r_[np.zeros(int(.012*SR)),o][:len(v)]; return v+.42*o/(abs(o).max()+1e-9)*abs(v).max()
def say(K,parts,voice,speed,pitch,low=False):
    o=[];T=[];t=0
    for p in parts:
        if not isinstance(p,str): o.append(np.zeros(int(p*SR))); t+=p; continue
        v,_=K.create(p,voice=style(K,voice),speed=speed,lang='en-gb' if low else 'en-us'); v=np.asarray(v,float).squeeze(); on=np.where(np.convolve(abs(v),np.ones(240)/240,'same')>(.05 if low else .012)*abs(v).max())[0]; e_=np.where(abs(v)>.022*abs(v).max())[0][-1]; v=v[max(0,on[0]-240):(e_+300 if low else on[-1]+480)]; v=np.interp(np.arange(0,len(v)-1,2**(pitch/12)),np.arange(len(v)),v); j=int(.01*SR); v[:j]*=np.linspace(0,1,j); v[-j:]*=np.linspace(1,0,j); v=under(v) if low else v; v=v/abs(v).max(); o.append(v); d=len(v)/SR; T.append([round(t+.02,3),round(t+d-.04,3),clean(p)]); t+=d
    return np.concatenate(o),T
if __name__=='__main__':
    from kokoro_onnx import Kokoro; K=Kokoro(sys.argv[1]+'/kokoro-v1.0.onnx',sys.argv[1]+'/voices-v1.0.bin')
    for n,(parts,v,sp,pi) in LINES.items():
        if sys.argv[2:] and n not in sys.argv[2:]: continue
        y,T=say(K,parts,v,sp,pi,n[0]=='v'); mp3(f'{H}/../vo/{n}.mp3',y,.85); words(H,**{n:T}); print(n,round(len(y)/SR,2),T)
