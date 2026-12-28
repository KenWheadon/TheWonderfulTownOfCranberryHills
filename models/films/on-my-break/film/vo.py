"""cut the recordings (vo/raw) into lines; L = start and end of each line in its recording, and its words"""
import json,re,os,subprocess
L=dict(
s=[(.16,1.80,'go go go go go'),(3.2,3.64,'morning'),(4.8,5.64,'im the vase'),(6.64,7.64,'not the cheap ones'),(8.72,9.4,'smoke break'),(10.48,12.28,'thats why im going outside'),(13.49,14.36,'better make it forty'),(15.52,16.28,'im your lamp'),(17.44,19.48,'morning stroll doctors orders'),(20.48,22.34,'im a lamp i work nights'),(23.28,24.2,'thats when i start'),(25.2,26.28,'problem officer'),(27.28,28.12,'im the toilet'),(29.11,29.8,'bathroom break'),(30.88,32.28,'i dont go where i work'),(33.36,35.16,'ever try to find one when you need one'),(36.24,38.04,'theres a three dollar fee'),(38.72,40.8,'lets not use that word'),(41.44,43.62,'im a snail'),(44.17,45.9,'no really im a snail')],
u=[(.336,.76,'freeze'),(2.56,3.72,'wheres the vase'),(5.04,6.44,'vases dont have eyes'),(7.68,8.74,'so where are you going'),(10.08,11.77,'you cant smoke in a museum'),(12.88,14.6,'okay ten minutes'),(15.87,17.32,'the vase was on a smoke break'),(18.48,19.32,'breaks over'),(20.4,21.2,'fair enough')],
n=[(.16,1.16,'who are you'),(2.32,3.88,'my lamp doesnt walk'),(4.72,6.29,'its four in the morning'),(6.96,9.16,'hmph be back before dark'),(10.32,12.49,'my lamp went for a stroll'),(12.8,13.9,'nice try')],
l=[(.067,1.04,'pull over'),(3.16,4.52,'thats our toilet'),(6.213,7.0,'where ya headed'),(8.48,10.2,'but youre a toilet'),(11.8,12.4,'respect'),(13.98,15.4,'my toilet had to go')],
c=[(.16,.8,'hold it'),(1.99,3.4,'a t ms dont walk'),(4.75,5.56,'thats true'),(7.36,9.29,'okay then give me forty dollars'),(10.11,12.2,'three dollars thats robbery'),(13.64,14.44,'wait a minute'),(15.6,17.0,'and what are you supposed to be'),(17.92,20.3,'baby snails are this big')])
T={}
for k,R in L.items():
    p=f'vo/raw/{k}.mp3'; dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
    er=subprocess.run(['ffmpeg','-i',p,'-af','silencedetect=-36dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr
    ss=[float(x) for x in re.findall('silence_start: ([0-9.-]+)',er)]; se=[float(x) for x in re.findall('silence_end: ([0-9.]+)',er)]; se+=[dur]*(len(ss)-len(se)); sil=list(zip(ss,se))
    def gap(x,y):
        c=[q for q in sil if q[1]>x-.2 and q[0]<y+.2]; return max(c,key=lambda q:min(q[1],y+.2)-max(q[0],x-.2)) if c else ((x+y)/2,)*2
    G=[gap(R[i][1],R[i+1][0]) for i in range(len(R)-1)]
    for i,(s,e,t) in enumerate(R):
        a=max(0,G[i-1][1]-.05) if i else 0; b=min(dur,G[i][0]+.12) if i+1<len(R) else dur; n=f'{k}{i+1}'
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i',p,'-af',f'afade=t=in:d=0.02,afade=t=out:st={b-a-.08}:d=0.08','-q:a','2',f'vo/{n}.mp3'],check=True)
        q0=.04 if i else min(s,.35); q1=b-a-.12; W=t.split(); c=[len(w)+1.2 for w in W]; u=q0; o=[]
        for w,z in zip(W,c): d=(q1-q0)*z/sum(c); o.append((round(u,2),round(u+d*.92,2),w)); u+=d
        T[n]=o; print(n,round(b-a,2),t,'gap',round(G[i][1]-G[i][0],2) if i+1<len(R) else '-')
json.dump(T,open('film/words.json','w'))
