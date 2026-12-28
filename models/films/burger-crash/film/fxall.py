import json,os,subprocess,sys,time
E=json.load(open('edit.json'));t0=time.time();lim=float(sys.argv[1])
for s,a,k in E:
    if time.time()-t0>lim: break
    r=range(a,a+k)
    if os.path.exists(f'fr/{a+k-1:05d}.jpg'): continue
    if all(os.path.exists(f'ex/{f:05d}.json') and time.time()-os.path.getmtime(f'ex/{f:05d}.exr')>5 for f in r if os.path.exists(f'ex/{f:05d}.exr')) and all(os.path.exists(f'ex/{f:05d}.exr') for f in r):
        print(subprocess.run(['v/bin/python','fx.py',s],capture_output=True,text=True).stdout.strip(),end=' ',flush=True)
print(len([x for x in os.listdir('ex') if x.endswith('.exr')]),len(os.listdir('fr')),time.strftime('%H:%M'))
