# adds fire, smoke and blur to each shot as soon as all of its frames are rendered
import json,os,subprocess,time
ED=json.load(open('~/w/edit.json'));done=set();T0=time.time()
while len(done)<len(ED) and time.time()-T0<7000:
    for n,a,k in ED:
        if n in done:continue
        if all(os.path.exists(f'~/w/fr/{f:05d}.jpg') for f in range(a,a+k)):done.add(n);continue
        if all(os.path.exists(f'~/w/ex/{f:05d}.exr') for f in range(a,a+k)):
            t=time.time();subprocess.run(['~/w/v/bin/python','~/w/fx.py',n]);print(n,'done',round(time.time()-t),flush=True);done.add(n)
    time.sleep(10)
