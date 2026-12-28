"""cuts the lines out of vo/raw. Starts and ends come from the loudness of the recordings (t/runs.py), not from the transcript."""
import json,re,subprocess
L=dict(
v1=('A',[(.19,2.12,'this city never sleeps')]),v2=('A',[(3.07,4.27,'i found out why')]),v3=('A',[(5.08,7.32,'four hundred noise complaints'),(7.78,9.81,'nobody was doing anything about it')]),v4=('A',[(10.46,11.22,'so i did')]),
s5=('A',[(12.03,13.28,'theres been a noise complaint')]),v6=('A',[(14.21,15.31,'it was the bongos')]),s7=('A',[(16.04,16.78,'noise complaint')]),s8=('A',[(17.61,19.04,'im here about a noise complaint')]),v9=('A',[(19.73,20.87,'loudest shush'),(21.01,21.73,'i ever heard')]),
s10=('A',[(22.34,24.23,'ive had eleven complaints about you')]),s11=('A',[(24.82,26.76,'dont you raise your voice at me')]),v12=('A',[(27.51,28.44,'six shots'),(28.84,29.70,'then i reload'),(30.24,31.71,'theres always more in the pocket')]),
v13=('B',[(.23,1.16,'by midnight'),(1.40,2.76,'i was out of complaints')]),v14=('B',[(3.68,5.44,'so i went by looks')]),s15=('B',[(6.41,7.50,'you look loud')]),s16=('B',[(8.33,9.22,'loud shirt')]),s17=('B',[(10.08,11.26,'sounds crusty')]),v18=('B',[(12.12,13.89,'he had the elbows of a drummer')]),
v19=('B',[(14.75,15.46,'did they do it'),(16.15,17.22,'they looked like they could')]),v20=('B',[(17.98,19.15,'thats enough in my book')]),s20=('B',[(19.91,20.62,''),(20.70,21.27,'finally'),(21.81,22.51,'quiet')]),
s21=('B',[(23.16,23.65,'sir'),(23.94,25.25,'theres been a noise complaint')]),s22=('B',[(26.04,26.76,'everyone')]),s23=('B',[(27.58,28.15,'thats okay'),(28.60,29.27,'ill reload'),(29.70,30.69,'like i always do')]),s24=('B',[(31.67,32.79,'no more bullets')]),s25=('B',[(33.73,34.15,'what'),(34.51,35.34,'now')]),
b1=('C',[(.06,.72,'oh'),(.94,1.84,'sorry man'),(2.06,3.10,'is it the bongos')]),c1=('D',[(.10,1.34,'what noise')]),u1=('E',[(.09,.74,'i'),(.87,2.58,'i havent said anything')]),p1=('F',[(.08,.52,'its'),(.73,1.96,'its just bread')]),
k1=('G',[(.10,1.20,'oh my god'),(1.36,2.96,'this guy needs to be stopped')]),k2=('G',[(3.92,5.68,'hes way too noisy')]),k3=('G',[(6.65,7.90,'detective shrimp'),(7.93,8.78,'thank god')]),k4=('G',[(9.67,10.0,''),(10.28,11.44,'hes out of bullets')]),
j1=('H',[(.21,.90,'what')]),j2=('H',[(2.50,3.31,'what')]),n1=('I',[(.07,1.20,'wooo'),(1.36,2.44,'yeaaah'),(2.56,3.67,'louderrr')]),n2=('I',[(5.08,5.69,'from who')]),n3=('I',[(7.23,8.81,'waaaaaah')]))
T={}
for n,(k,w) in L.items():
    a=max(0,w[0][0]-.06); d=w[-1][1]+.12-a
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{a:.3f}','-t',f'{d:.3f}','-i',f'vo/raw/{k}.mp3','-af',f'afade=t=in:d=0.015,afade=t=out:st={d-.08:.3f}:d=0.08','-q:a','2',f'vo/{n}.mp3'],check=True)
    T[n]=[(round(x-a,2),round(y-a,2),t) for x,y,t in w]
    r=subprocess.run(['ffmpeg','-i',f'vo/{n}.mp3','-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr; print(n,round(d,2),re.search('mean_volume: (.*)',r)[1],end=' | ')
json.dump(T,open('film/words.json','w'))
