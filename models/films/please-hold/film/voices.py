"""voices.py KOKORO_FOLDER [names] : the spoken lines of Please Hold: Madame Hem (h), the first officer (o) and the big one (b)."""
import sys,os,json,re,subprocess,warnings,numpy as np; warnings.filterwarnings('ignore')
from singer import SR,mp3,words
HEM='bf_isabella+bf_emma'
LINES=dict(h_snail=(['Police?',.18,'There is a snail in my shop.'],HEM,.88,-1.2),o_buy=(['Is he buying anything?'],'am_eric',1.0,1),h_no=(['No.'],'HEM_',.8,-1.2),h_not=(['No. He is not.'],HEM,.84,-1.2),o_hold=(['Please hold.'],'am_eric',.95,1),b_call=(['Your call...',.45,'is very important...',.45,'to us.'],'am_onyx+bm_lewis',.78,-2),o_help=(['Police.',.12,'How can we help?'],'am_eric',1.0,1),h_back=(['Could you put me back on hold?'],HEM,.84,-1.2))
LINES.pop('h_no')
H=os.path.dirname(os.path.abspath(__file__))
def clean(s): return re.sub('[^a-z ]','',s.lower()).strip()
def style(K,v):
    """'a+b' an even blend, 'a*.6+b*.4' not"""
    L=[(q.split('*')+['1'])[:2] for q in v.split('+')]; w=sum(float(x) for _,x in L); return sum(K.get_voice_style(n)*(float(x)/w) for n,x in L)
def say(K,parts,voice,speed,pitch):
    """parts: words, or a number of seconds of silence -> samples and [start, end, words]"""
    o=[];T=[];t=0
    for p in parts:
        if not isinstance(p,str): o.append(np.zeros(int(p*SR))); t+=p; continue
        v,_=K.create(p,voice=style(K,voice),speed=speed); v=np.asarray(v,float).squeeze(); on=np.where(abs(v)>.02*abs(v).max())[0]; v=v[max(0,on[0]-240):on[-1]+480]; v=np.interp(np.arange(0,len(v)-1,2**(pitch/12)),np.arange(len(v)),v); j=int(.01*SR); v[:j]*=np.linspace(0,1,j); v[-j:]*=np.linspace(1,0,j); v=v/abs(v).max(); o.append(v); d=len(v)/SR; T.append([round(t+.02,3),round(t+d-.04,3),clean(p)]); t+=d
    return np.concatenate(o),T
if __name__=='__main__':
    from kokoro_onnx import Kokoro; K=Kokoro(sys.argv[1]+'/kokoro-v1.0.onnx',sys.argv[1]+'/voices-v1.0.bin')
    for n,(parts,v,sp,pi) in LINES.items():
        if sys.argv[2:] and n not in sys.argv[2:]: continue
        y,T=say(K,parts,v,sp,pi); mp3(f'{H}/../vo/{n}.mp3',y,.85); words(H,**{n:T}); print(n,round(len(y)/SR,2),T)
