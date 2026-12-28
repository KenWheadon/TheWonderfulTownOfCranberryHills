# w.sh scene seconds : waits until a scene's needed frames exist, or time is up; prints one line
cd ~/w; for ((i=0;i<$2;i+=5)); do r=$(~/w/v/bin/python - $1 <<'P'
import json,os,sys
E={n:(a,k) for n,a,k in json.load(open('edit.json'))};F=open('full.txt').read().split(',');m=0
for n in json.load(open('scenes.json'))[sys.argv[1]]:
    a,k=E[n]
    for f in range(a,a+k):
        o=(f-a)%2 and f!=a+k-1 and n not in F;m+=not os.path.exists(f'ex/{f:05d}.'+('json' if o else 'exr'))
print(m)
P
); [ "$r" = 0 ] && break; pgrep -f batch2.py >/dev/null || { echo WORKER GONE; tail -5 lc0.txt; break; }; sleep 5; done; echo $1 left $r $(date +%T) load $(cut -d' ' -f1 /proc/loadavg)
