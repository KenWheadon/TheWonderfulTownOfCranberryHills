# add effects to every fully rendered shot that has none yet (one shot per process)
import json,os,subprocess,sys;N=int(sys.argv[1]);ps=[]
for n,a,k in json.load(open('~/w/edit.json')):
    ex=all(os.path.exists(f'~/w/ex/{f:05d}.exr') for f in range(a,a+k));dn=all(os.path.exists(f'~/w/fr/{f:05d}.jpg') for f in range(a,a+k))
    if ex and not dn:ps.append(n)
print('todo',ps,flush=True)
subprocess.run(f"printf '%s\\n' {' '.join(ps)} | xargs -r -P {N} -I{{}} ~/w/v/bin/python ~/w/fx.py {{}}",shell=True)
print(len(os.listdir('~/w/ex'))//2,'rendered',len(os.listdir('~/w/fr')),'finished')
