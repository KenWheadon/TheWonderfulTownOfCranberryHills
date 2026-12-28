import json,re,subprocess,urllib.request,os
U=dict(A='RECORDING_URL',B='RECORDING_URL',C='RECORDING_URL',D='RECORDING_URL')
L=dict(
v1=('A',[(.162,1.08,'a shrimp'),(1.362,2.522,'in a trench coat'),(2.802,3.7,'id been hunting him'),(3.8,5.362,'for nineteen days')]),
v2=('A',[(5.762,6.962,'he could be anywhere')]),s3=('A',[(8.162,8.962,'found him')]),s4=('A',[(9.618,10.442,'wrong shrimp')]),s5=('A',[(10.802,11.482,'quiet'),(11.602,12.522,'im hunting')]),s6=('A',[(12.882,13.802,'get in line')]),s7=('A',[(14.642,15.882,'same recipe'),(16.082,17.282,'as my wife')]),s8=('A',[(17.683,18.643,'a lead')]),v9=('A',[(19.256,21.243,'nineteen days of police work'),(21.443,22.403,'and finally'),(22.643,23.923,'i had his address')]),s10=('A',[(24.323,25.1,'handsome')]),
s11=('B',[(1.841,2.601,'melikoi')]),s12=('B',[(3.761,4.681,'its on the card')]),s13=('B',[(5.921,8.241,'you turned my wife into spaghetti'),(8.641,9.481,'why')]),s14=('B',[(10.161,11.121,'go on')]),s15=('B',[(11.681,13.041,'tags still on')]),s16=('B',[(13.668,15.001,'i can hear you')]),s17=('B',[(15.602,16.562,'thats'),(16.642,17.882,'my line')]),s18=('B',[(18.553,19.882,'its bright in here')]),s19=('B',[(21.72,22.3,'i know')]),
m1=('C',[(.05,1.36,'ahem')]),m2=('C',[(2.8,3.96,'it was me')]),m3=('C',[(5.28,6.4,'it was me'),(6.64,7.4,'i did it'),(7.6,9.08,'i turned her into spaghetti'),(9.28,10.5,'with my eyes')]),m4=('C',[(11.52,12.36,'oh for'),(12.64,13.2,'here'),(13.44,14.36,'my address'),(14.56,15.4,'come hunt me')]),m5=('C',[(16.24,17.8,'detective shrimp'),(18.,19.08,'at last'),(19.28,20.12,'we meet')]),m6=('C',[(21.52,22.76,'you know my name')]),m7=('C',[(23.88,24.933,'because of you'),(24.987,25.6,'the hat'),(25.76,26.48,'the coat'),(26.64,27.48,'the voice'),(27.68,28.72,'you are so'),(28.96,29.52,'damn'),(29.6,30.2,'cool')]),m8=('C',[(31.2,32.7,'i bought the same hat')]),
m9=('D',[(.087,1.727,'the night was wet'),(2.007,2.647,'like'),(2.967,3.447,'water')]),m10=('D',[(4.625,5.727,'thats narration'),(5.927,7.327,'youre not supposed to hear it')]),m11=('D',[(8.327,11.047,'nobody should be allowed to be that cool'),(11.367,12.047,'its'),(12.087,12.927,'a crime')]),m12=('D',[(14.0,15.807,'nyaaaaaaah')]),m13=('D',[(16.727,17.727,'sunglasses'),(17.927,18.687,'at night')]),m14=('D',[(19.527,20.247,'oh'),(20.567,21.807,'that is so'),(22.087,22.727,'damn'),(22.887,23.5,'cool')]))
# where the voice is really first heard; the word times above come from a transcript and run late
ON=dict(s10=24.25,s16=13.61,m3=4.99,m4=11.40,m6=21.41,m7=23.53,m8=30.89,m10=4.33,m11=8.14,m12=13.59,m13=16.45,m14=19.35,s3=8.06,s4=9.36,s7=14.53,s17=15.48,s18=18.44,v9=19.14)
for n,x in ON.items(): w=L[n][1]; w[0]=(x,)+w[0][1:]
for k,u in U.items():
    f=f'vo/raw/{k}.mp3'
    if not os.path.exists(f): open(f,'wb').write(urllib.request.urlopen(u,timeout=60).read())
T={}
for n,(k,w) in L.items():
    a=max(0,w[0][0]-(.05 if n in ON else .07)); d=w[-1][1]+.14-a
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',f'{d:.3f}','-i',f'vo/raw/{k}.mp3','-af',f'afade=t=in:d=0.02,afade=t=out:st={d-.09:.3f}:d=0.09','-q:a','2',f'vo/{n}.mp3'],check=True)
    T[n]=[(round(x-a,2),round(y-a,2),t) for x,y,t in w]; 
    r=subprocess.run(['ffmpeg','-i',f'vo/{n}.mp3','-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr; print(n,round(d,2),re.search('mean_volume: (.*)',r)[1],end=' | ')
json.dump(T,open('film/words.json','w'))
