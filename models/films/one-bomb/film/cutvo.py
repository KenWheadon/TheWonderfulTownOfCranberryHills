"""cut the recordings (vo/raw) into lines: rough windows from the word timings, trimmed to the sound itself. Writes words.json for the lips"""
import json,re,subprocess,numpy as np
SR=44100
W=dict(
c=[(0,1.9,'congratulations'),(2.3,6.0,'oh my god fire'),(6.6,9.6,'stand back were professionals'),(10.1,12.2,'and who put it out'),(12.6,15.8,'dispatch weve got a fire on main street'),(15.95,17.3,'check again'),(17.8,20.7,'sir you are on fire'),(21.3,23.6,'thirty years experience'),(24.1,26.4,'nobody move'),(26.9,28.3,'hit it'),(28.9,30.4,'make a wish'),(31.1,33.0,'then were out of a job'),(33.8,36.08,'thank you kevin so are you')],
b=[(0,1.3,'fire'),(1.9,4.5,'well at least were doing a job'),(5.3,7.52,'well at least were doing a job')],
r=[(0,1.6,'fire'),(2.4,8.1,'fire water fire water fire water'),(8.7,11.9,'chief thats not one of ours'),(12.5,15.6,'chief theres nothing left to burn'),(16.3,18.64,'chief youre on fire')],
k=[(0,2.0,'grand opening'),(2.9,5.76,'you burned down my bakery')],
o=[(0,2.3,'excuse me you got a light'),(3.2,5.7,'you set me on fire'),(6.7,9.9,'stop helping me'),(10.9,13.6,'aaaaah')],
i=[(0,3.6,'its ice how is the ice on fire')],n=[(0,2.2,'its my birthday'),(3.0,5.05,'i was gonna blow that out'),(5.3,7.12,'oooooh')],d=[(0,2.64,'theres no fire on main street')])
T={}
for c,L in W.items():
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo/raw/{c}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
    h=441; e=np.sqrt(np.convolve(x*x,np.ones(882)/882,'same')[::h]); 
    for i,(a,b,t) in enumerate(L):
        q=e[int(a*100):int(b*100)]; th=max(.012,q.max()*.05); on=q>th; k=np.nonzero(on)[0]; s0=a+k[0]/100; s1=a+k[-1]/100; A=max(0,s0-.05); D=min(s1+.14,len(x)/SR)-A
        # stretches of sound
        seg=[];g=0
        for j in k:
            if seg and j-seg[-1][1]<=12: seg[-1][1]=j
            else: seg.append([j,j])
        n=f'{c}{i+1}'; subprocess.run(['ffmpeg','-v','error','-y','-ss',str(A),'-t',str(D),'-i',f'vo/raw/{c}.mp3','-af',f'afade=t=in:d=0.015,afade=t=out:st={D-.08}:d=0.08','-q:a','2',f'vo/{n}.mp3'],check=True)
        ws=t.split(); tot=sum(z[1]-z[0]+1 for z in seg); cum=0; wt=[len(w)+1.2 for w in ws]; S=sum(wt); o=[]
        def at(u):   # u 0..1 of voiced time -> time
            u*=tot
            for z in seg:
                l=z[1]-z[0]+1
                if u<=l: return a+(z[0]+u)/100-A
                u-=l
            return a+seg[-1][1]/100-A
        for w,z in zip(ws,wt): o.append((round(at(cum/S+.001),2),round(at((cum+z*.95)/S),2),w)); cum+=z
        T[n]=o; print(n,round(D,2),'peak %.2f'%abs(x[int(A*SR):int((A+D)*SR)]).max(),[(round(a+p/100-A,2),round(a+r/100-A,2)) for p,r in seg],t)
json.dump(T,open('film/words.json','w'))
