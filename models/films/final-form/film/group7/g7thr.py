import sys,time;sys.argv=['g7s.py','x'];exec(open('~/w/g7s.py').read())
import subprocess
def T(tag,shot,off,n=3):
    a=[a for m,a,*_ in ED if m==shot][0];ts=[]
    for i in range(n):t=time.time();draw(a+off+i*2,f'~/w/t/thr_{tag}.exr');ts.append(round(time.time()-t,2))
    print('TT',tag,shot,ts,flush=True)
for sp in (3,2):
    for pd in (False,True):
        setup(1280,720,sp,4);bpy.context.scene.render.use_persistent_data=pd
        for s in ('ask','kid'):T(f'{sp}{pd}{s}',s,40)
