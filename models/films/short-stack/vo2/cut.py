import json,subprocess,re
W=dict(leadA="""p1 .08 .56 Excuse .64 1.08 me 1.36 1.52 Are 1.6 2.04 you 2.24 2.64 EATING 2.76 2.92 me
p2 4.24 4.4 im 4.48 4.56 a 4.64 5.68 person 5.76 5.8 i 5.84 5.92 have 6.16 6.19 a 6.21 6.96 mortgage
p3 8.24 8.32 a 8.4 8.92 topping 8.96 9 i 9.04 9.12 need 9.2 9.28 a 9.36 9.98 topping 10.11 10.24 something 10.32 10.48 so 10.6 11.04 disgusting 11.15 11.36 nobody 11.48 11.6 will 11.68 11.92 ever 12 12.08 eat 12.16 12.8 me
p4 14.06 14.78 mustard 14.83 14.88 ha 14.96 15.12 ha 15.2 15.64 ha 15.68 15.84 who 15.88 16.08 wants 16.2 16.32 it 16.4 16.82 now
p5 18.38 19 fish 19.04 19.2 im 19.28 19.6 covered 19.72 19.84 in 19.92 20.44 fish
p6 21.92 22.76 plunger 22.8 22.96 its 23.04 23.12 from 23.24 23.36 the 23.4 23.68 mens 23.76 24.6 room
p7 25.76 26 wet 26.08 26.84 cement 26.88 27.12 eat 27.2 27.75 that""",
leadB="""p8 .16 .88 bees 1.04 1.36 theyre 1.44 2.28 bees
p9 3.12 3.36 that 3.44 3.6 was 3.72 3.84 my 4 4.88 spine
p10 6.32 6.76 please 7.12 7.36 im 7.48 7.6 just 7.68 7.84 a 8.12 8.56 face
p11 10.38 10.96 mm 11.2 11.44 oh 11.6 12.24 no
p12 13.36 14.08 im 14.4 15.56 delicious
p13 18 18.6 mmmf 18.8 18.96 oh 19.04 19.36 my 19.44 20.16 god 20.4 20.64 so 20.88 21.72 fluffy 21.92 22.72 mmmf
p14 24.61 25.12 aaah""",
biz="""b1 1.68 2.36 mm 2.64 2.96 needs 3.2 3.6 something
b2 4.94 5.4 ooh 5.6 6.32 mustard
b3 8.55 8.63 mm 8.64 9.36 crunchy
b4 10.92 10.96 needed 11.12 11.85 syrup""",
foodie="""f1 .16 .24 oh .32 .56 my .72 1.44 god 1.68 2 surf 2.08 2.16 and 2.24 2.84 turf
f2 4.08 4.84 ooh 4.96 5.72 honey
f3 6.64 7.28 ew 7.52 7.76 thats 7.84 8.95 disgusting""",
truck="t1 1.36 2.28 mmm 2.56 3.5 rustic", nana="""n1 .16 .56 scuse .72 .88 me .96 1.6 sweetie
n2 4.61 5.15 hup""")
T={}
for f,tx in W.items():
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f+'.mp3'],capture_output=True,text=True).stdout)
    er=subprocess.run(['ffmpeg','-i',f+'.mp3','-af','silencedetect=-38dB:d=0.2','-f','null','-'],capture_output=True,text=True).stderr
    ss=[float(x) for x in re.findall('silence_start: ([0-9.-]+)',er)]; se=[float(x) for x in re.findall('silence_end: ([0-9.]+)',er)]
    print(f,d,[(round(a,2),round(b,2)) for a,b in zip(ss,se+[d])]); L=[]
    for l in tx.split('\n'):
        w=l.split(); L.append((w[0],[(float(w[i]),float(w[i+1]),w[i+2].lower()) for i in range(1,len(w),3)]))
    for i,(n,w) in enumerate(L):
        lo=(L[i-1][1][-1][1]) if i else 0; hi=L[i+1][1][0][0] if i+1<len(L) else d
        # start: last silence end before (first word + .15); end: first silence start after last word's middle
        a=max([x for x in se if lo<x<=w[0][0]+.3] or [max(lo,w[0][0]-.08)]); a=max(0,min(a,w[0][0]+.05)-.05); b=min([x for x in ss if (w[-1][0]+w[-1][1])/2<x<hi] or [min(hi,w[-1][1]+.15)])+.12; b=min(b,d)
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i',f+'.mp3','-af',f'afade=t=in:d=0.02,afade=t=out:st={b-a-.08}:d=0.08','-q:a','2',n+'.mp3'],check=True)
        T[n]=[(round(max(.03,s-a),2),round(min(b-a-.05,e-a),2),t) for s,e,t in w]; print(' ',n,round(b-a,2),T[n][0],T[n][-1])
json.dump(T,open('words.json','w'))
