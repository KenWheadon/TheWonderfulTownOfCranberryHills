"""hear_bps.py MIX.wav : two speech recognisers listen to every line in the mix, also as a phone in a noisy room plays it"""
import sys,json; sys.path.insert(0,'~/sole/film'); import hear
E=hear.engines(); D=json.load(open('~/w/tts/lines.json')); P=json.load(open('~/w/lines_at.json')); mix=hear.load(sys.argv[1])
for n,t in P:
    L=2.5 if n=='s1' else D[n]['dur']; m=mix[int(max(0,t-.15)*16000):int((t+L+.25)*16000)]; print(n,'['+D[n]['text']+']')
    for q,x in(('mix',m),('phone',hear.phone(m)),('noisy',hear.phone(m,5))): print('   ',q,*(f'| {hear.hear(e,x)}' for e in E.values()))
