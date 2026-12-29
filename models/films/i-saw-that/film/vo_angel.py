"""cuts the raw recordings in vo/raw into the film's lines, and writes words.json for the lips. A line is a list of (start, end, words) in the raw file."""
import subprocess,json,os
H=os.path.dirname(os.path.abspath(__file__)); VO=os.path.expanduser('/home/claude/w/i-saw-that/vo/')
L=dict(
v1=('A',[(.27,2.07,'somecasescometoyou'),(2.81,3.34,'thisone'),(3.78,4.72,'wasalreadyhome')]),
s2=('A',[(5.95,6.43,'honey'),(6.80,7.38,'imhome')]),
v3=('A',[(8.57,9.49,'shedidntanswer'),(10.06,10.77,'shewasmad'),(11.43,13.0,'soigaveherspace')]),
v4=('A',[(13.92,15.06,'elevendays')]),
s5=('A',[(16.0,17.72,'youvebarelytouched yourfood')]),
s6=('A',[(18.64,18.95,'wait')]),
s7=('A',[(19.87,20.82,'yourespaghetti')]),
v8=('A',[(21.70,22.36,'somebody'),(22.66,24.58,'turnedmywifeintospaghetti')]),
v9=('A',[(25.46,26.15,'nobullet'),(26.41,27.1,'nopowder'),(27.47,28.94,'justtwoburnsinthewall'),(29.52,30.84,'ineverthoughtaboutthemagain')]),
s10=('A',[(31.78,33.04,'whatkindofmonster'),(33.31,35.1,'turnsapersonintospaghetti')]),
s11=('A',[(35.98,36.66,'nobody')]),
s12=('A',[(37.62,39.12,'thisisntaboutyouchief')]),
v13=('B',[(.10,1.78,'ihadonesuspect')]),
s14=('B',[(2.51,3.40,'youwerefound'),(3.91,5.2,'ontopofmywife')]),
s15=('B',[(6.19,6.92,'toughguy')]),
s16=('B',[(7.84,8.72,'dontleavetown')]),
v17=('B',[(9.61,10.81,'buttherewerewitnesses')]),
s18=('B',[(11.66,12.4,'shouting')]),
s19=('B',[(18.08,18.67,'whispering')]),
s20=('B',[(19.28,20.07,'toonormal')]),
v21=('B',[(20.74,21.84,'threewitnesses'),(24.33,25.82,'threepilesofspaghetti'),(22.26,23.72,'somebodywassilencingthem')]),
v22=('B',[(26.78,27.85,'andhewasclose'),(28.49,30.0,'icouldsmellthegunsmoke')]),
v23=('B',[(30.71,32.02,'thenifoundonemore')]),
s24=('B',[(32.73,33.17,'name')]),
s25=('B',[(33.87,34.6,'firstname')]),
s26=('B',[(35.31,36.0,'staring')]),
s27=('B',[(36.76,37.21,'goon')]),
s28=('B',[(37.99,38.64,'ashrimp'),(39.17,40.11,'inatrenchcoat')]),
s29=('B',[(40.79,41.88,'thatcouldbeanybody')]),
e1=('E',[(0.06,.92,'shrimp'),(1.39,2.58,'whodoweknow'),(2.80,4.99,'thatturnspeopleintospaghetti')]),
e2=('E',[(6.44,8.70,'youturnedmeintospaghetti')]),
c1=('C',[(0.03,.76,'detective'),(.96,2.0,'isawwhodidit'),(2.1,2.61,'itwas')]),
l1=('L',[(.12,1.63,'isawhimdetective'),(1.98,2.56,'itwas')]),
d1=('D',[(.04,.73,'goodevening'),(1.21,2.98,'isawhimveryclearly'),(3.41,3.93,'itwas')]),
w1=('W',[(.22,.92,'isaw'),(1.40,2.23,'everything')]),
w2=('W',[(3.43,4.19,'witness')]),
w3=('W',[(5.13,5.61,'eye')]),
w4=('W',[(6.65,7.29,'itwas'),(7.66,8.70,'ashrimp')]),
w5=('W',[(9.45,10.72,'inatrenchcoat')]))
GAP={'v21':[.50,.55],'v1':[.45,.40],'v3':[.42,.5],'e1':[.40,.12],'v9':[.24,.3,.75],'w1':[.35],'v8':[.25]}     # pauses between the pieces
W={}
for n,(f,p) in L.items():
    t=.05; q=[]; fl=[]; lab=''
    for i,(a,b,w) in enumerate(p):
        g=0 if i==0 else GAP.get(n,[p[j+1][0]-p[j][1] for j in range(len(p)-1)])[i-1]; t+=g; q.append((round(t,2),round(t+b-a,2),w)); d=int(round((t-.04)*1000)); fl.append(f'[{i}:a]afade=t=in:d=0.015,afade=t=out:st={b-a+.05-.04:.3f}:d=0.04,adelay={d}:all=1[a{i}]'); t+=b-a
    inp=sum((['-ss',f'{max(0,a-.02):.3f}','-t',f'{b-a+.05:.3f}','-i',f'{VO}raw/{f}.mp3'] for a,b,_ in p),[]); fc=';'.join(fl)+';'+''.join(f'[a{i}]' for i in range(len(p)))+f'amix=inputs={len(p)}:normalize=0:duration=longest,apad=pad_dur=0.06[o]'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[o]','-ac','1','-q:a','2',VO+n+'.mp3'],check=True); W[n]=q; print(n,round(t+.06,2),end=' | ')
json.dump(W,open(H+'/words.json','w'))
