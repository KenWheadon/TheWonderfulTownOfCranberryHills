"""merge.py : the singers made one at a time (song.py FOLDER c) put together: out/song.npz and words.json"""
import json,os,numpy as np; from beats import ALL
H=os.path.dirname(os.path.abspath(__file__)); W=json.load(open(H+'/words.json')); W.pop('l_song',0); J={}
for w in ALL: W[w+'_song'],v=json.load(open(f'{H}/../out/part_{w}.json')); J[w]=np.array(v,np.float32)
W['q_song']=W['c_song']; np.savez_compressed(H+'/../out/song.npz',**J); json.dump(W,open(H+'/words.json','w')); print({k:round(float(abs(v).max()),2) for k,v in J.items()})
