"""vo.py : fetches the recordings and cuts them into lines, writes words.json for the lips. Links expire; the cut files are kept in vo/ and sfx/."""
import os,re,json,subprocess,urllib.request
D='content_generation/'
# the recordings themselves are in vo/ and sfx/ (the download links expired and are left out)
R=[]
W=dict(p1=('pA','.08 come .48 on 1.44 come 1.84 on 2.52'),p2=('pA','3.68 nine 4.0 days 4.72 no 4.96 water 5.68 i 5.84 am 6.0 turning 6.48 into 6.72 jerky 7.32'),p3=('pA','8.48 follow 9.17 that 9.76 pipe 10.2'),p4=('pA','11.28 faster 12.08 its 12.32 getting 12.56 away 13.08'),p5=('pA','14.16 who 14.56 is 14.8 clogging 15.36 you 15.84 talk 16.56 talk 17.08'),p6=('pA','18.43 somethings 18.88 down 19.12 there 19.92 im 20.16 going 20.56 in 21.04'),
p7=('pB','.15 im .32 in 1.04 im 1.44 in 1.92'),p8=('pB','3.42 its 3.76 pitch 4.0 black 4.44 down 4.64 here 5.28 something 5.84 huge 6.16 is 6.52 blocking 6.8 all 7.04 the 7.32 light 7.56'),p9=('pB','8.93 what 9.04 does 9.2 it 9.48 look 9.68 like 10.04'),p10=('pB','11.36 that 11.68 is 12.16 sick 12.96 hit 13.2 it 13.96'),p11=('pB','14.72 aagh 15.36 it 15.64 hit 15.84 me 16.37 its 16.68 fighting 17.04 back 17.68 hit 17.84 it 18.0 harder 19.0'),p12=('pB','19.9 shoes 20.42'),p13=('pB','21.6 it 21.92 ate 22.72 two 23.2 guys 24.0'),
p14=('pC','.08 is .44 that 1.04 my 1.36 bike 1.8'),p15=('pC','3.2 did 3.44 you 3.6 see 3.76 it 4.32 what 4.56 was 4.8 it 5.0'),p16=('pC','6.24 mom 6.74'),p17=('pC','7.84 mom 8.87'),
c1=('c','.24 mmm 1.2 is 1.44 that 2.16 hickory 2.8'),c2=('c','4.07 its 4.24 a 4.4 pipe 4.84'),c3=('c','6.13 hes 6.56 not 6.76 gonna 7.04 crack 7.68'),c4=('c','8.96 oh 10.08 i 10.24 see 10.48 it 11.04 its 11.2 enormous 12.12'),c5=('c','13.2 pink 14.24 round 15.2 got 15.36 a 15.44 little 15.76 tail 16.2'),c6=('c','17.12 its 17.41 wearing 17.76 shoes 18.28'),c7=('c','19.04 four 19.36 of 19.52 em 19.8'),c8=('c','20.72 uh 20.96 oh 21.24'),c9=('c','22.4 oh 23.04 thats 23.44 where 23.68 i 23.84 put 24.0 those 24.44'),c10=('c','25.28 big 26.16 pink 27.12 kinda 27.44 looked 27.6 like 27.76 your 27.92 mother 28.4'))
if __name__=='__main__':
    os.makedirs('vo/raw',exist_ok=True)
    for r in R:
        p=('vo/raw/' if len(r[0])<3 else 'sfx/')+r[0]+'.mp3'
        if not os.path.exists(p): open(p,'wb').write(urllib.request.urlopen(url(*r),timeout=60).read())
    T={}; names=list(W)
    for n in names:
        rec,s=W[n]; q=s.split(); w=[(float(q[i]),float(q[i+2]),q[i+1]) for i in range(0,len(q)-2,2)]; same=[m for m in names if W[m][0]==rec]; i=same.index(n)
        dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'vo/raw/{rec}.mp3'],capture_output=True,text=True).stdout)
        pre=float(W[same[i-1]][1].split()[-1]) if i else 0; nxt=float(W[same[i+1]][1].split()[0]) if i+1<len(same) else 99
        a=max(pre+.02,w[0][0]-.10); b=min(dur,nxt-.03,w[-1][1]+.40)
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i',f'vo/raw/{rec}.mp3','-af',f'afade=t=in:d=0.02,afade=t=out:st={b-a-.1}:d=0.1','-q:a','2',f'vo/{n}.mp3'],check=True)
        T[n]=[(round(max(.03,x-a),2),round(min(b-a-.03,min(y,x+.75)-a),2),t) for x,y,t in w]
        v=subprocess.run(['ffmpeg','-i',f'vo/{n}.mp3','-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr; print(n,round(b-a,2),re.findall('mean_volume: (.*)',v),' '.join(x[2] for x in w))
    json.dump(T,open('film/words.json','w'))
