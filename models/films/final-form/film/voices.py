# every line of the episode. usage: voices.py [id-prefix]. writes tts/<id>.wav and tts/lines.json
import json,sys,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('~/w/assets/kokoro-v1.0.onnx','~/w/assets/voices-v1.0.bin')
SEW='bm_george';PIZ='af_kore'
# name:(voice, speed factor, semitones)
C=dict(FIN=('am_onyx',1,0),EEL=('bm_lewis',1,-1.256),CRAB=('bm_lewis',1.063*2**(-2.5/12)/.92*.92,-2.5),WIFE=('bf_isabella',1,0),TEEN=('bm_daniel',1,2),KID=('bf_lily',1,4.5),BOSS=('bf_emma',1,0),DAVE=('am_liam',1,0),SEW=(SEW,1,0),PIZ=(PIZ,1,0),CLERK=('af_heart',1,0),HANDS=('am_michael',1,0),ANCH=('bm_george',1,0),FIRE=('am_fenrir',1,0),PA=('af_kore',1,0),AD=('am_eric',1,0),AD2=('af_bella',1,0),GNOME=('bm_fable',1,7))
L='''c0_01|FIRE|.92|We had a report of a fire.
c0_02|FIN|.86|That's me.
c0_03|FIRE|.92|You made the report?
c0_04|FIN|.84|I'm the fire.
c0_05|FIRE|.92|So are you a person on fire, or a fire shaped like a person?
c0_06|FIN|.86|Which one's less paperwork?
c0_07|FIRE|.92|Person on fire is medical. Fire shaped like a person is us.
c0_08|FIRE|.95|You are required to file Form Nine, the Final Form, by five o'clock today.
c0_09|FIN|.86|And if I don't?
c0_10|FIRE|.88|We put you out.
c0_11|FIN|.84|Out of what?
c0_12|FIRE|.82|Just out.
s1_01|BOSS|.92|Mister Finley. You're late.
s1_02|FIN|.86|I was being classified.
s1_03|BOSS|.96|Our insurance covers staff, and it covers fires. It does not cover both in one chair. I want that form by five.
s1_04|BOSS|.90|What are you, Mister Finley?
s1_05|FIN|.86|I'm a businessman.
s1_06|BOSS|.90|Is that one of the boxes?
s1_07|FIN|.82|Stop that, Dave.
s2_01|EEL|.84|I'm Dry Eye Eel. This week I was eaten, un-eaten, and fried.
s2_02|EEL|.84|My grandmother used to say, life is a journey. She was a commuter.
s2_03|WIFE|.92|You're the one my husband ate.
s2_04|EEL|.80|Yes.
s2_05|WIFE|.92|Then you've been inside this family. You can help.
s2_06|WIFE|.95|Take him to the Bureau of Forms. Get him put in a new one.
s2_07|CRAB|1|Still gummies. Mine.
s2_08|EEL|.80|Gummy bear?
s2_09|WIFE|.88|Husband.
s2_10|EEL|.80|Close enough.
s2_11|WIFE|.82|No.
s2_12|WIFE|.92|What's that?
s2_13|KID|.90|Lint.
s3_01|HANDS|.80|Yes.
s3_02|SEW|.88|I have been here since Thursday.
s3_03|FIN|.86|You're the whole line?
s3_04|SEW|.88|I have a coupon.
b1_01|AD|1.05|We crashed out! Everything is basically free!
b1_02|AD|.75|Please.
s4_01|SEW|.86|This is a shoe.
s4_02|CLERK|.88|It's a form of shoe.
s4_03|SEW|.86|This is a ladder.
s4_04|CLERK|.88|It's a form of ladder.
s4_05|FIN|.88|Could I go ahead? I have one question.
s4_06|SEW|.86|There is a line.
s4_07|FIN|.86|You're the line.
s4_08|SEW|.84|Then respect me.
s4_09|CLERK|.92|You want Window Two. In the basement.
s4_10|CLERK|.90|Just follow the beans.
s4_11|FIN|.86|What beans?
s4_12|CLERK|.80|There are no beans.
s5_01|EEL|.82|Why did you eat me?
s5_02|CRAB|1|Thought you was gummies.
s5_03|EEL|.80|I wasn't.
s5_04|CRAB|.95|Close enough.
s5_05|CRAB|1|Did you have some of me?
s5_06|EEL|.78|A bit.
s5_07|CRAB|1|Which bit?
s5_08|EEL|.78|I think, elbow.
s5_09|PA|.92|Stand clear of the closing doors.
s6_01|ANCH|.92|Good evening. Our top story. Nothing.
s6_02|TEEN|.95|What are you covering?
s6_03|ANCH|.90|I'm not at liberty to say what I'm covering.
s7_01|FIN|.88|I need a form.
s7_02|EEL|.82|I need a form.
s7_03|EEL|.78|Papery.
s7_04|FIN|.80|What are you?
s7_05|SEW|.90|That's enough!
b2_01|AD2|1.05|They're gummy! They're chewy! They're Gummy Boogers!
b2_02|AD2|1.45|Boogers, boogers, boogers, boogers, boogers, boogers, boogers.
s8_01|GNOME|.95|Too dry.
s8_02|SEW|.88|They ate it. They ate all of it. I was next.
s8_03|FIN|.84|You were always next.
s9_01|CRAB|.95|Aye. Gummies!
s9_02|CRAB|.95|I'm the gummies. And the gummies is mine. So I'm... mine.
s9_03|CRAB|.95|Delicious.
s9_04|CRAB|1|Ow.
s9_05|EEL|.84|Sometimes there aren't any gummy bears, so I just think about one.
s9_06|EEL|.82|I looked at him, and I didn't have to think.
s10_01|CLERK|.88|Nine years at that window. Nobody's ever looked over the counter.
s10_02|FIN|.86|What did you put? In Box One?
s10_03|CLERK|.86|I left it blank. They filed me under Pantry.
s10_04|FIN|.84|I'm a businessman.
s10_05|CLERK|.86|That's what you do.
s10_06|FIN|.82|I'm on fire.
s10_07|CLERK|.86|That's just what's happening.
s10_08|CLERK|.80|Oh. That's nice.
s10_09|FIN|.86|You said five.
s10_10|FIRE|.92|There was no traffic. A chicken waved us through.
s10_11|KID|.88|Dad?
b3_01|FIN|.86|Hi. I'm on fire. People ask if smoking did this.
b3_02|FIN|.80|Yes.
b3_03|FIN|.80|Don't smoke.
s11_01|CRAB|.92|Go on, then. I'd eat me.
s11_02|EEL|.76|Gummy bear?
s11_03|EEL|.72|No.
s11_04|EEL|.80|That's somebody's dad.
s11_05|KID|.88|It's lint.
s11_06|EEL|.72|Cherry.
s11_07|EEL|.78|My eye's broken.
s12_01|FIN|.88|Does anyone have a pen?
s12_02|HANDS|.70|Aaaaaaah!
s12_03|HANDS|.88|I'm gonna bite it.
s12_04|FIRE|.92|That's time. Hose!
s12_05|FIN|.88|Would you say the thing?
s12_06|SEW|.86|I don't do it on request.
s12_07|SEW|.92|That's enough!
s12_08|FIRE|.84|What are you? ... Still Mister Finley.
s12_09|FIRE|.86|That's a name. It's asking what.
s12_10|FIN|.82|Read it again.
s12_11|FIRE|.80|Yeah. All right.
s13_01|CRAB|.95|Gummies.
s13_02|CRAB|.85|Ours.
s13_03|ANCH|.86|We're clear.
s13_04|KID|.90|Does it hurt?
s13_05|FIN|.82|No.
s13_06|KID|.90|Can I have one?
s13_07|FIN|.80|No. That's how it starts.
s13_08|BOSS|.90|You are still on fire.
s13_09|FIN|.82|Yes. That too.
s13_10|EEL|.88|My grandmother used to say, you are what you eat. So this week I was nearly a crab, and a crab was nearly me.
s13_11|EEL|.82|I'm Dry Eye Eel.
s13_12|EEL|.78|I'm slightly damp.
t_01|PIZ|.95|One large pepperoni.
t_02|SEW|.72|That's enough.'''
pre=sys.argv[1] if len(sys.argv)>1 else ''
try:out=json.load(open('tts/lines.json')) if pre else {}
except Exception:out={}
tot={}
for row in L.splitlines():
    i,who,sp,t=row.split('|');v,sf_,st=C[who]
    if i.startswith(pre):
        r=2**(st/12);la='en-gb' if v[0]=='b' else 'en-us';s_=float(sp)*sf_
        if who=='KID' or who=='TEEN' or who=='GNOME':s_/=r
        a,sr=k.create(t,voice=v,speed=max(.5,min(2,s_)),lang=la);a=np.asarray(a).squeeze()
        nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400];a=a/abs(a).max()*.8
        if r!=1:a=np.interp(np.arange(0,len(a),r),np.arange(len(a)),a)
        sf.write(f'tts/{i}.wav',a,sr);out[i]=dict(dur=len(a)/sr,ph=k.tokenizer.phonemize(t,la),text=t,who=who)
    g=i.split('_')[0];tot[g]=tot.get(g,0)+out[i]['dur']
json.dump(out,open('tts/lines.json','w'),indent=0,ensure_ascii=False);print(len(out),{a:round(b,1) for a,b in tot.items()},round(sum(tot.values())))
