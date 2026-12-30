"""cutvo.py REPO/models/films : the two stars' lines, cut from their first films (short-stack and business-is-good), with their word timings.
Nelson's five lines are recorded with models/tools/record_line.py, voice af_nova+af_river, speed .94, pitch -1."""
import json,os,sys,subprocess
F=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(__file__)); VO=HERE+'/../vo'; os.makedirs(VO,exist_ok=True)
PW=json.load(open(F+'/short-stack/vo2/words.json')); GW=json.load(open(F+'/business-is-good/film/words.json')); W=json.load(open(HERE+'/words.json')) if os.path.exists(HERE+'/words.json') else {}
CUT=dict(p1=('p1',0,9),p2=('p2',0,9),p3=('p14',0,9),p4=('p5',0,9),p5=('p11',.98,9),p6=('p9',0,9),p7=('p4',1.80,9),p8=('p13',2.04,3.62),p9=('p2',0,2.05),pa=('p11',0,9),
 g1=('p1',0,9),g2=('p4',0,9),g3=('p9',0,9),g4=('p7',0,9),g5=('pd',0,9),g6=('p6',0,9))
for n,(src,a,b) in CUT.items():
    d,w=((F+'/short-stack/vo2',PW) if n[0]=='p' else (F+'/business-is-good/vo',GW)); p=f'{d}/{src}.mp3'; L=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p])); b=min(b,L)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',f'{b-a:.3f}','-i',p,'-af',f'afade=t=in:d=0.012,afade=t=out:st={b-a-.03:.3f}:d=0.03','-q:a','2',f'{VO}/{n}.mp3'],check=True)
    W[n]=[[round(max(0,x-a),2),round(min(b,y)-a,2),t] for x,y,t in w[src] if x>=a-.05 and y<=b+.05]
W['p3']=[[.05,1.28,'aaaaaaaaaa']]   # the scream
json.dump(W,open(HERE+'/words.json','w'))
