"""cutvo.py [EYE_WITNESS_MASTER.mp3] : cuts his nine lines out of the one ElevenLabs recording. With no file it writes beeps with the same timing, so the lids can be animated before the recording is here."""
import sys,json,os,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); VO=os.environ.get('FILM_VO',H+'/../vo/'); SR=44100; PRE=dict(w3=.18,w9=.88)      # w9 keeps his sniff
W=dict(w1=[('i',.081,.241),('saw',.401,.641),('that',.841,1.201)],w2=[('thats',2.561,2.801),('my',2.881,3.041),('ai',3.121,3.561)],w3=[('its',4.948,5.361),('beautiful',5.521,6.281)],w4=[('it',7.601,7.681),('was',7.761,7.921),('beautiful',8.241,8.581)],w5=[('cover',9.601,9.761),('the',9.841,9.881),('mouth',9.921,10.441)],w6=[('i',11.441,11.601),('saw',11.681,12.281),('nothing',12.481,12.921)],w7=[('no',14.001,14.241),('stains',14.321,15.041),('i',15.201,15.241),('see',15.281,15.441),('no',15.521,15.681),('stains',15.761,16.401)],w8=[('o',17.361,17.521),('no',17.601,18.201),('nutmeg',18.481,19.161)],w9=[('i',20.801,20.881),('see',21.041,21.401),('a',21.601,21.681),('clean',21.761,22.161),('shirt',22.241,22.861)])
J=json.load(open(H+'/words.json')); m=None
if len(sys.argv)>1: m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy(); print('master',len(m)/SR)
for n,L in W.items():
    a=max(0,L[0][1]-PRE.get(n,.12)); b=L[-1][2]+.14; J[n]=[[round(s-a,3),round(e-a,3),w] for w,s,e in L]
    if m is None:
        t=np.arange(int((b-a)*SR))/SR; x=np.zeros(len(t))
        for w,s,e in L: u=np.clip((t-(s-a))/(e-s),0,1); x+=np.sin(np.pi*u)**.5*.3
        x=x*np.sin(2*np.pi*300*t)
    else:
        x=m[int(a*SR):int(b*SR)].copy(); k=int(.02*SR); x[:k]*=np.linspace(0,1,k); x[-k:]*=np.linspace(1,0,k)
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','192k',f'{VO}/{n}.mp3'],input=x.astype(np.float32).tobytes(),check=True); print(n,round(b-a,2))
json.dump(J,open(H+'/words.json','w'))
