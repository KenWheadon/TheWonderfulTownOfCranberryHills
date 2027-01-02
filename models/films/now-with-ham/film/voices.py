"""voices.py : cuts the spoken lines. Gold Suit Man (k) is a reading of Business Is Good (p6), Shrimp Detective (s) one take of his new recording (src/shrimp-detective_now-with-ham.mp3). Writes vo/*.mp3 and their word times."""
import subprocess,os,sys,json,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); from singer import words
BIG=os.environ.get('GOOD','p6.mp3'); SHR=H+'/../src/shrimp-detective_now-with-ham.mp3'
LINES=dict(k_business=(BIG,.06,2.12,[(.12,.60,'business'),(.68,.92,'is'),(1.08,2.0,'good')]),
 s_nospag=(SHR,.14,1.34,[(.33,.47,'no'),(.50,1.25,'spaghetti')]), s_crime=(SHR,1.97,2.97,[(2.04,2.30,'thats'),(2.31,2.38,'a'),(2.40,2.88,'crime')]), s_nowspag=(SHR,4.33,5.52,[(4.42,4.62,'now'),(4.63,4.78,'with'),(4.79,5.42,'spaghetti')]))
if __name__=='__main__':
    for n,(f,a,b,w) in LINES.items():
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(round(b-a,3)),'-i',f,'-ac','1','-ar','44100','-af',f'afade=t=in:d=0.01,afade=t=out:st={b-a-.04:.3f}:d=0.04','-q:a','2',f'{H}/../vo/{n}.mp3'],check=True); words(H,**{n:[[round(x-a,3),round(y-a,3),z] for x,y,z in w]}); print(n,round(b-a,2))
