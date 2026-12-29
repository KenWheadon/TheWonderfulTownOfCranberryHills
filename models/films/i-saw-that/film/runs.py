import subprocess,numpy as np
for k in 'ABCDEFGH':
    v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo/raw/{k}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); n=len(v)//160; e=np.sqrt((v[:n*160].reshape(n,160)**2).mean(1))*1000
    on=e>4; S=[]; i=0
    while i<n:
        if on[i]:
            j=i
            while j<n and on[j:j+12].any(): j+=1
            if j-i>=2: S.append(f'{i/100:.2f}-{j/100:.2f}({int(e[i:j].max())})')
            i=j
        else: i+=1
    print(k,n/100,' '.join(S))
