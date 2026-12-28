"""cut the recordings (vo/raw) into lines; every line is a list of (start, end, words) stretches of sound in its recording"""
import json,subprocess
L=dict(z=[[(.21,1.83,'somebodys in my house')],[(3.17,4.42,'whos in my house')],[(5.89,6.37,'oh'),(6.63,8.28,'thank goodness'),(8.49,9.85,'nobodys in my house')],[(11.07,12.23,'thats my house')],[(13.36,14.87,'theres people in my house')],[(16.11,17.37,'i know youre in here')],[(18.54,19.35,'who is that')],[(20.45,20.80,'oh'),(21.13,21.68,'thats me'),(22.13,23.19,'lookin good me')],
 [(24.38,26.05,'oh thank goodness'),(26.24,27.55,'nobodys in my house'),(28.11,29.18,'thats my house')],[(30.30,30.94,'mmm'),(31.29,32.88,'nobody in my house')],[(33.94,35.23,'somebodys in my house')],[(36.29,37.51,'whos in my house')],[(38.63,39.41,'its me'),(39.94,41.11,'im in my house')],[(42.22,43.64,'oh thank goodness')],[(44.76,46.32,'you see anybody in my house')],[(47.43,48.93,'oh thank goodness')],[(49.99,51.11,'thats my house')],[(52.17,52.66,'thank you')],[(53.77,54.71,'wheres my lamp')],[(55.70,57.29,'somebody was in my house')],[(58.34,59.65,'you see anybody with a lamp')],[(60.33,60.92,'thank you')],[(61.60,63.25,'somebodys in my house')]],
 s2=[[(.22,1.03,'nobody')],[(2.28,3.07,'this your house')],[(4.10,4.92,'nice lamp')],[(5.95,6.86,'they went that way')],[(7.48,9.6,'go go go go go')]])
T={}
for k,R in L.items():
    for i,S in enumerate(R):
        n=f'{k[0]}{i+1+(30 if k=="s2" else 0)}'; a=S[0][0]-.05; b=S[-1][1]+.12; d=b-a
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(d),'-i',f'vo/raw/{k}.mp3','-af',f'afade=t=in:d=0.02,afade=t=out:st={d-.08}:d=0.08','-q:a','2',f'vo/{n}.mp3'],check=True); o=[]
        for s,e,t in S:
            W=t.split(); c=[len(w)+1.2 for w in W]; u=s-a
            for w,z in zip(W,c): q=(e-s)*z/sum(c); o.append((round(u,2),round(u+q*.92,2),w)); u+=q
        T[n]=o; print(n,round(d,2),' '.join(x[2] for x in S))
json.dump(T,open('film/words.json','w'))
