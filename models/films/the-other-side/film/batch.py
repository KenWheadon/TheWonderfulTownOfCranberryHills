# batch.py worker nworkers seconds : renders missing frames, then exits before the time budget runs out
import sys;T0=__import__('time').time();w,nw,bud=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]);sys.argv=['film.py','x']
exec(open('~/w/film.py').read().split("if __name__=='__main__'")[0])
def ok(p):
    try:Image.open(p).load();return True
    except Exception:return False
P=lambda f:f'~/w/fr/{f:05d}.jpg'
todo=[f for f in range(TOTAL) if not ok(P(f))];n=len(todo);todo=todo[n*w//nw:n*(w+1)//nw];setup(1280,720,4,1)
for f in todo:
    if time.time()-T0>bud-45:break
    t=f'~/w/st/w{w}.jpg';draw(f,t);os.replace(t,P(f))
