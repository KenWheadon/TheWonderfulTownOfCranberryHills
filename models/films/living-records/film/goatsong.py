"""goatsong.py KOKORO_FOLDER : the last line, sung by the goat in the tie, in the voice he has in Say It Out Loud. Writes vo/g_song.mp3 and its syllables to words.json"""
import sys,os,json,numpy as np
S=os.environ.get('SONG') or os.path.dirname(os.path.abspath(__file__))+'/../../../music/living-records'; sys.path[:0]=[S,S+'/../../films/time-out/film']
from singer import *; from score import line,LIV,RL,at
H=os.path.dirname(os.path.abspath(__file__)); K=Singers(sys.argv[1],dict(g='bm_george')); t,n,_=line(.5,'Living Records!',LIV,(60,60,64,60),RL)
y,t0,T=phrase(K,'g',t,n,at,speed=.9,vib=.4,bleat=.25); mp3(H+'/../vo/g_song.mp3',y,.85); W=json.load(open(H+'/words.json')); W['g_song']=[[round(a-t0,3),round(b-t0,3),s] for a,b,s in T]; json.dump(W,open(H+'/words.json','w')); print(t0-at(.5),W['g_song'])
