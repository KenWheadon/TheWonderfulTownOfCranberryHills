import json,os,subprocess,time
E=json.load(open('~/w/edit.json'))
for s,a,k in E:
    r=range(a,a+k)
    if os.path.exists(f'~/w/fr/{a+k-1:05d}.jpg'):continue
    if all(os.path.exists(f'~/w/ex/{f:05d}.exr') for f in r):print(subprocess.run(['v/bin/python','fx.py',s],capture_output=True,text=True).stdout.strip(),flush=True)
print(len(os.listdir('~/w/fr')),time.strftime('%H:%M'))
