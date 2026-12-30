"""Blind Spot: every line, recorded with Kokoro. python voices.py [names]"""
import json,sys,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
W='~/w/'
E_,K_,D_='bm_lewis','af_heart','am_michael'
L=[('e1',E_,"I can't find a gummy bear.",.84),('e2',E_,"I've looked everywhere.",.82),
('k1',K_,"That's a walk-in.",.84),('k2',K_,"Name, please?",.86),('e3',E_,"Dry Eye Eel.",.80),('k3',K_,"Reason for visit?",.90),('e4',E_,"The first two words.",.82),
('k4',K_,"No food in here.",.84),('e5',E_,"I've noticed.",.78),('e6',E_,"Are those gummy bears?",.84),('k5',K_,"There are no beans.",.82),
('d1',D_,"Read the top line.",.86),('e7',E_,"Gummy bear.",.80),('d2',D_,"And the next one?",.88),('e8',E_,"Two gummy bears.",.80),('d3',D_,"And the bottom line?",.88),('e9',E_,"That's a whole bag.",.80),
('d4',D_,"You need eye drops.",.84),('d5',D_,"Hold still.",.84),('e10',E_,"You hold still.",.80),('d6',D_,"They're working.",.82),
('e11',E_,"I can see my shoes.",.84),('e12',E_,"Gummy bear?",.80),('e13',E_,"Bit salty.",.80),('d7',D_,"That was your left one.",.86),
('e14',E_,"Gummy bear.",.68),('d8',D_,"We're done with the chart.",.88),('e15',E_,"That guy's got one.",.84),('d9',D_,"What guy?",.84),('e16',E_,"The one in my tracksuit.",.84),
('e17',E_,"Excuse me. Sir?",.86),('e18',E_,"He seems friendly.",.84),('e19',E_,"Now he's leaving.",.88),('e20',E_,"Get back here!",1.0),
('k6',K_,"That's a walk-out.",.84),('k7',K_,"There are no beans.",.80),('e21',E_,"I lost him in the dark.",.80)]
if __name__=='__main__':
    k=Kokoro(W+'assets/kokoro-v1.0.onnx',W+'assets/voices-v1.0.bin');P=W+'tts/lines.json';out=json.load(open(P)) if os.path.exists(P) else {};only=sys.argv[1:]
    out={a:b for a,b in out.items() if a in [l[0] for l in L]}
    for i,v,t,sp in L:
        if only and i not in only:continue
        la='en-gb' if v[0]=='b' else 'en-us';a,sr=k.create(t,voice=v,speed=sp,lang=la);ph=k.tokenizer.phonemize(t,la);a=np.asarray(a).squeeze()
        nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400];a=a/abs(a).max()*.8
        if v==E_:a=np.interp(np.arange(0,len(a),.93),np.arange(len(a)),a)      # a shade lower and slower, as in his other films
        sf.write(W+f'tts/{i}.wav',a,sr);out[i]=dict(dur=len(a)/sr,ph=ph,text=t,voice=v);print(i,round(len(a)/sr,2),t,ph)
    json.dump(out,open(P,'w'),indent=0)
