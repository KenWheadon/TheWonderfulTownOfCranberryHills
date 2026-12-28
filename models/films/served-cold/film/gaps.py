import subprocess,numpy as np,re
src=open('cutvo.py').read(); a=src.index('L=dict('); b=src.index('for k,u in U'); ns={}; exec(src[a:b],ns); L=ns['L']
raw={}
for k in 'ABCD':
    v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo/raw/{k}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); n=len(v)//160; e=np.sqrt((v[:n*160].reshape(n,160)**2).mean(1))*1000
    on=e>4; S=[]; i=0
    while i<n:
        if on[i]:
            j=i
            while j<n and on[j:j+7].any(): j+=1
            if j-i>=2: S.append((round(i/100,2),round(j/100,2),int(e[i:j].max())))
            i=j
        else: i+=1
    print(k,'len',n/100); 
    for x in S: print('  ',x,end='')
    print(); 
    for n_,(kk,w) in L.items():
        if kk==k: print('  ',n_,'words',w[0][0],'-',w[-1][1],w[0][2])
