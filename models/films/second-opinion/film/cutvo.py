"""cuts the lines out of vo/raw. Starts and ends come from the loudness of the recordings (t/runs.py), not from the transcript."""
import json,re,subprocess
L=dict(
v1=('A',[(.14,1.15,'id caught the shrimp'),(1.2,3.10,'who turned my wife into spaghetti')]),v2=('A',[(4.10,5.02,'but my wife'),(5.46,6.61,'was still spaghetti')]),s3=('A',[(7.75,8.7,'im going to fix you'),(8.8,9.57,'salandra')]),
v4=('A',[(10.60,13.13,'so i took her to the best doctor in the city')]),s5=('A',[(14.04,14.99,'she does this')]),s6=('A',[(15.76,16.83,'how long has she got')]),v7=('A',[(17.61,20.20,'then i got her the best surgeons in the country')]),
s8=('A',[(20.82,21.28,'and')]),v9=('A',[(22.08,24.45,'i tried the best psychiatrist in the world')]),s10=('A',[(25.12,25.87,'what did she say')]),s11=('A',[(26.58,26.84,'what')]),
v12=('B',[(.13,2.51,'that left the smartest person on earth')]),s13=('B',[(3.81,5.09,'and that turns her back')]),s14=('B',[(6.24,7.10,'al dente')]),v15=('B',[(8.28,9.48,'forty experts'),(9.81,10.95,'forty diplomas'),(11.61,12.68,'i got a hot dog')]),s16=('B',[(13.76,14.85,'one hot dog')]),
s17=('B',[(15.89,17.19,'i took her to a doctor'),(17.65,19.06,'he gave her four days')]),s18=('B',[(19.96,21.24,'i took her to surgeons'),(21.57,22.15,'they saved'),(22.45,23.26,'a meatball')]),s19=('B',[(24.20,25.13,'i put her in'),(25.26,25.81,'space')]),
s20=('B',[(26.73,29.18,'nobody can turn spaghetti back into a wife'),(29.60,30.20,'nobody'),(30.72,31.62,'it cant be done')]),s21=('B',[(32.67,33.08,'what'),(34.02,34.87,'salandra'),(35.87,37.48,'i cant believe youre here')]),
a1=('C',[(.09,.80,'breathe in')]),a4=('C',[(2.67,3.56,'breathe in')]),a2=('C',[(5.08,6.47,'its serious detective'),(7.30,7.94,'your wife'),(8.46,9.21,'is spaghetti')]),a3=('C',[(10.37,11.0,'in the fridge'),(11.83,12.79,'three to four days')]),
b1=('D',[(.21,.86,'scalpel')]),b2=('D',[(2.36,2.75,'fork')]),b3=('D',[(3.93,4.66,'parmesan')]),b4=('D',[(5.97,7.46,'we did everything we could')]),b5=('D',[(8.42,9.07,'the meatball'),(9.68,10.56,'is going to make it')]),
f1=('E',[(.11,1.12,'and how long'),(1.47,3.06,'have you felt like spaghetti')]),f2=('E',[(4.69,5.13,'good'),(5.57,5.92,'good'),(6.23,7.27,'let it out')]),f3=('E',[(8.67,10.01,'she says you never listen')]),
r1=('F',[(.08,2.12,'medicine cant help her detective'),(2.45,3.04,'this'),(3.23,4.76,'is rocket science')]),r2=('F',[(5.72,6.65,'oh no'),(7.03,7.99,'but shed be in'),(8.11,8.73,'space')]),r3=('F',[(9.48,9.99,'three'),(10.31,10.79,'two'),(11.05,11.62,'one')]),r4=('F',[(12.21,13.0,'how is she')]),
g1=('G',[(.11,.67,'oh'),(.81,2.59,'shrimp detective'),(2.86,4.66,'ive missed you so much')]),h1=('H',[(.26,.78,'what'),(1.31,2.68,'its not rocket science'),(3.38,4.49,'its just spaghetti')]))
T={}
for n,(k,w) in L.items():
    a=max(0,w[0][0]-.06); d=w[-1][1]+.12-a
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{a:.3f}','-t',f'{d:.3f}','-i',f'vo/raw/{k}.mp3','-af',f'afade=t=in:d=0.015,afade=t=out:st={d-.08:.3f}:d=0.08','-q:a','2',f'vo/{n}.mp3'],check=True)
    T[n]=[(round(x-a,2),round(y-a,2),t) for x,y,t in w]
    r=subprocess.run(['ffmpeg','-i',f'vo/{n}.mp3','-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr; print(n,round(d,2),re.search('mean_volume: (.*)',r)[1],end=' | ')
json.dump(T,open('film/words.json','w'))
