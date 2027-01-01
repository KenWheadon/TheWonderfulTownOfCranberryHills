"""vo.py RUN.json : fetches the recordings and cuts each one into its lines (at the long pauses); writes words.json for the lips"""
import json,re,sys,os,subprocess,urllib.request
s=open(sys.argv[1]).read(); d=json.JSONDecoder().raw_decode(s[s.index('{'):])[0]
R=lambda c,n:[f'{c}{i+1}' for i in range(n)]
SES={'aH7ukSQcH8jMT09xUf8D':R('j',11),'z5SSvMO8DfoXmEy0p3nO':R('m',8),'2Z9GAo1QRyhfX7VEurW9':R('g',9),'3WND0oVia7T8uO9joDZE':R('d',7),'M3GAdVQXqOu7squw2J4s':['a1'],'DzD0kELHCYZsBasU5ttI':R('b',6),'DlvW6PaTWzGeqCH0iXO6':R('f',4),'IDPxONrbJFgXEc69OCXT':R('t',2),'NSKS5F6WUgB4ur36DJVh':R('n',2)}
FX={'rGl1teVl77Up3VSs5GnK':'splurt','QhfugWdxvQueN5YbVmcD':'scoot','P3LFBDGSfzNFyBVZ6Dpe':'raisins','UsaZy0VOPEUiWjjkFmBn':'diner','FXRILhLhfmzdSCPwiqJo':'twang'}
L={g['generation_id']:g['fallback_download_url'] for g in d['generation_links']}; M={m['generation_id']:m.get('words') for m in d['media']}; G={g['id']:g for g in d['generations']}; T={}
os.makedirs('vo/raw',exist_ok=True); get=lambda g,p:os.path.exists(p) or open(p,'wb').write(urllib.request.urlopen(L[g],timeout=60).read())
for g,n in FX.items(): get(g,f'sfx/{n}.mp3')
for g,names in SES.items():
    p=f'vo/raw/{names[0]}.mp3'; get(g,p); cur=[];lines=[];tag=False;buf=''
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
json.dump(T,open('film/words.json','w'))
