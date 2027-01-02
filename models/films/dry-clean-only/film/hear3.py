"""hear3.py [AD MIX.wav] : two speech recognisers listen to every line alone, or in a mix (also as a phone in a noisy room plays it)"""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import numpy as np, hear, json
E=hear.engines(); W=json.load(open(H+'/words.json')); say=lambda n:' '.join(q for *_,q in W[n])
if len(sys.argv)<2:
    for n in W: a=hear.load(f'{H}/../vo/{n}.mp3'); print(n,'['+say(n)+']',*(f'| {hear.hear(e,a)}' for e in E.values()))
else:
    P=json.load(open(sys.argv[1])); mix=hear.load(sys.argv[2])
    for n,t in P:
        L=W[n][-1][1]; m=mix[int(max(0,t-.15)*16000):int((t+L+.25)*16000)]; print(n,'['+say(n)+']'); [print('   ',q,*(f'| {hear.hear(e,x)}' for e in E.values())) for q,x in(('mix',m),('phone',hear.phone(m)),('noisy',hear.phone(m,5)))]
