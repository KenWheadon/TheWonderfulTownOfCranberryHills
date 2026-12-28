import json,re,sys,os,subprocess,urllib.request
s=open(sys.argv[1]).read(); d=json.JSONDecoder().raw_decode(s[s.index('{'):])[0]
SES={'KZHyW8JiQdI38taeDzUb':'b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 b12 b13 b14 b15 b16 b17'.split(),'saP7nrbxL4QhOZwyqa32':'k1 k2 k3 k4 k5'.split(),'I8JKmu9iOYwCt8MGwLMF':'d6 d7'.split(),'qImLzumO7aZQSZxFkFSV':'o1 o2 o3 o4 o5'.split(),'sThdaAwXViZ5RrmFcXCD':'c1 c2 c3 c4'.split(),'1ZlfIcceOfqLQRK9uUZL':'l1 l2 l3 l4'.split(),'b4tzMxl2ZjazYrlBcvVj':'s1 s2'.split(),'yWSr7QwXBAiNpR8mt6Ju':'n1 n2 n3 n4 n5'.split()}
L={g['generation_id']:g['fallback_download_url'] for g in d['generation_links']}; M={m['generation_id']:m['words'] for m in d['media']}; G={g['id']:g for g in d['generations']}; T={}
os.makedirs('vo/raw',exist_ok=True)
for g,names in SES.items():
    p=f'vo/raw/{names[0]}.mp3'
    if not os.path.exists(p): open(p,'wb').write(urllib.request.urlopen(L[g],timeout=60).read())
    # split words into lines at the [long pause] tags
    cur=[];lines=[];tag=False;buf=''
    for x in M[g]:
        t=x['text']
        if '[' in t: tag=True; buf=''
        if tag:
            buf+=' '+t
            if ']' in t:
                tag=False
                if 'long' in buf and 'pause' in buf: lines.append(cur); cur=[]
            continue
        if t.strip(): cur.append((x['start'],x['end'],t))
    lines.append(cur); assert len(lines)==len(names),(names,len(lines),lines)
    dur=G[g]['duration_secs']
    er=subprocess.run(['ffmpeg','-i',p,'-af','silencedetect=-38dB:d=0.3','-f','null','-'],capture_output=True,text=True).stderr
    ss=[float(x) for x in re.findall('silence_start: ([0-9.-]+)',er)]; se=[float(x) for x in re.findall('silence_end: ([0-9.]+)',er)]; sil=list(zip(ss,se+[dur]*(len(ss)-len(se))))
    def big(x,y):
        c=[q for q in sil if q[1]>x-.25 and q[0]<y+.25]; return max(c,key=lambda q:min(q[1],y)-max(q[0],x)) if c else ((x+y)/2,(x+y)/2)
    cut=[big(lines[i][-1][1],lines[i+1][0][0]) for i in range(len(names)-1)]
    for i,(n,w) in enumerate(zip(names,lines)):
        a=max(0,cut[i-1][1]-.07) if i else max(0,w[0][0]-.10); b=min(dur,cut[i][0]+.12) if i+1<len(names) else dur
        print(n,round(b-a,2),' '.join(q[2] for q in w), 'gap',[round(cut[i][1]-cut[i][0],2) if i+1<len(names) else '-',round(w[0][0]-a,2)])
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i',p,'-af',f'afade=t=in:d=0.02,afade=t=out:st={b-a-.08}:d=0.08','-q:a','2',f'vo/{n}.mp3'],check=True)
        T[n]=[(round(max(.03,s-a),2),round(min(b-a-.05,e-a),2),re.sub('[^a-z]','',t.lower())) for s,e,t in w if re.sub('[^a-z]','',t.lower())]
O=json.load(open('t/words_cut.json')); O={k:v for k,v in O.items() if k[0] in 'dgm'}; O.update(T); json.dump(O,open('film/words.json','w'))
