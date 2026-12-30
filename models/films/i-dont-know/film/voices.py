"""voices.py KOKORO_FOLDER [names] : the spoken lines of I Don't Know, made with Kokoro."""
import sys,os,json,re,subprocess,warnings,numpy as np; warnings.filterwarnings('ignore')
from singer import SR,mp3,words
JUG='af_river*.6+af_heart*.4'; COP='am_eric'; SEC='af_sky+bf_lily'; BIG='am_onyx+bm_lewis'; THI='am_liam+am_michael'; ROB='am_puck'
# j Juggernaut, o the first officer, c the second, t the third, b the big one, r the burglar. s, Shrimp Detective, is a recording (cutvo.py); the lines here are a stand-in for the rough cut
LINES=dict(
 j_back=(['You can have it back.'],JUG,.84,-2),j_lunch=(['Oh, good.',.30,'Lunch.'],JUG,.86,-2),j_does=(['It does that.'],JUG,.84,-2),j_way=(['I know the way there.'],JUG,.84,-2),
 j_dont1=(["I don't know."],JUG,.80,-2),j_dont2=(["I don't know."],JUG,.92,-1.6),j_dont3=(["I don't know."],JUG,.86,-2.3),j_dont4=(["I don't know."],JUG,.70,-2.2),
 j_plant=(['Is that plant loitering?'],JUG,.86,-2),j_day=(['All day.'],JUG,.80,-2),j_next=(['Next time...',.45,"you don't know."],JUG,.80,-2.2),
 o_again=(['Juggernaut.',.15,'Again.'],COP,.95,1),o_hat=(["Hey.",.15,"That's my hat!"],COP,.84,0),o_how1=(["How'd you do that?"],COP,1.02,1.3),o_look=(['Nobody look away.'],COP,.95,1),o_tape=(['We have it on tape.'],COP,.95,1),o_how4=(["How'd you do that?"],COP,.84,.6),o_even=(["Even she doesn't know."],COP,.90,1),
 c_right=(['Right.'],SEC,1.,0),t_right=(['Got it.'],THI,1.05,0),b_right=(['Not once.'],BIG,.9,-1),b_how2=(["How'd you do that?"],BIG,.92,-1),b_bow=(["It's a bow."],BIG,.88,-1),c_how3=(["How'd you do that?!"],SEC,1.05,.6),
 r_did=(['I did it!'],ROB,1.0,1.5),r_pin=(['With a hairpin!'],ROB,1.0,1.5),o_how5=(["How'd you do that?"],COP,1.0,1.2),
 s_sun=(['Juggernaut.',.4,"You're standing in my sun."],'am_michael',.82,-1),s_theft=(["That's theft."],'am_michael',.82,-1),s_fur=(['Your fur...',.3,'is resisting arrest.'],'am_michael',.82,-1),s_blink=(['I never blink.'],'am_michael',.82,-1),s_long=(['How long has it been there?'],'am_michael',.84,-1),s_good=(['Good.',.3,'Still there.'],'am_michael',.82,-1))
# Shrimp Detective's lines in his ElevenLabs recording (vo/master/shrimp-detective.mp3): words, start, end
CUTS=dict(s_sun=("Juggernaut... You're standing in my sun.",.24,2.92),s_theft=("That's theft.",3.68,4.58),s_fur=('Your fur... is resisting arrest.',5.60,8.02),s_blink=('I never blink.',9.20,9.96),s_long=('How long has it been there?',11.12,12.36),s_good=('Good... Still there.',13.44,14.96))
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
