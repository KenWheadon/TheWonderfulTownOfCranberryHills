"""cutvo.py : cuts the recordings in vo/master to size, into vo/, and writes words.json: [start, end, words] for the lips"""
import json,os,subprocess
H=os.path.dirname(os.path.abspath(__file__))+'/..'
C=dict(h_wallet=(.10,1.98,[(.17,1.87,'give me back my wallet')]),h_fine=(.22,2.35,[(.28,.83,'uh'),(1.50,2.21,'fine')]),h_piano=(0,2.05,[(.04,.55,'nobody'),(1.05,1.92,'i play the piano')]),h_yes=(.02,1.0,[(.07,.84,'yes')]),h_no=(.10,.75,[(.16,.58,'no')]),h_please=(.05,.85,[(.11,.68,'please')]),
 b_fists=(.18,4.0,[(.24,.90,'certainly'),(1.36,2.35,'we fight for it'),(2.9,3.85,'with our fists')]),b_dry=(.10,2.12,[(.17,2.01,'this is dry clean only')]),b_time=(.08,1.2,[(.14,1.02,'take your time')]),b_chopin=(0,2.0,[(.04,.86,'is this'),(1.28,1.86,'shopan')]),b_know=(.14,1.62,[(.19,1.49,'do you know him')]),b_shall=(0,1.68,[(.20,1.5,'shall we continue')]),b_seven=(.15,1.3,[(.21,1.12,'it was seven')]),
 g_wait=(.06,2.66,[(.11,.40,'wait'),(.84,1.10,'wait'),(1.58,2.55,'is that a fight')]),g_fight=(0,2.16,[(.05,1.20,'oh yeaaah'),(1.50,2.06,'fight')]),g_felt=(.04,2.65,[(.10,1.13,'ooooh'),(1.35,2.54,'he felt that')]),g_mess=(0,3.0,[(.04,1.30,'mess him up man'),(1.42,1.98,'yeaah'),(2.02,2.89,'mess him up')]),g_taught=(.10,1.92,[(.17,1.81,'who taught him that')]),g_right=(0,2.45,[(.07,2.36,'you got him right where you want him')]),
 g_pain=(.02,3.82,[(.08,1.30,'show pain'),(1.46,2.13,'yeaah'),(2.23,3.69,'show him the pain')]),g_roar=(.05,3.55,[(.11,1.12,'maaass'),(1.51,2.22,'hiiim'),(2.60,3.38,'aaaap')]),g_whisper=(.20,1.98,[(.26,1.85,'he messed him up')]),g_yeah=(0,2.16,[(.10,1.95,'yaaaaaaaaaaaaah')]),g_one=(.10,4.55,[(1.24,2.22,'one punch'),(2.57,4.42,'he did it in one punch')]))
W={}
for n,(a,b,w) in C.items():
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i',f'{H}/vo/master/{n}.mp3','-b:a','160k',f'{H}/vo/{n}.mp3'],check=True); W[n]=[[round(s-a,2),round(e-a,2),x] for s,e,x in w]
json.dump(W,open(H+'/film/words.json','w')); print({n:round(b-a,2) for n,(a,b,w) in C.items()})
