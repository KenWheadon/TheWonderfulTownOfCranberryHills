# shared tail of every group 2 scene: shot table, renderer, test mode. The scene sets SCN before running through run.sh
import time
SCN=os.environ['SCN'];W_=f'~/w/{SCN}/';ED=[];f0=0
for d_ in('ex','t','fr','cl'):os.makedirs(W_+d_,exist_ok=True)
for n,s,fn in SHOTS:k=round(s*FPS);ED.append((n,f0,k,fn));f0+=k
TOTAL=f0
exec(open('~/w/render.py').read())
if __name__=='__main__' and not os.environ.get('NOTEX') or not os.path.exists(W_+'edit.json') or 'test' in sys.argv:
    json.dump([(n,a,k) for n,a,k,_ in ED],open(W_+'edit.json','w'));json.dump({'lines':sorted([[l,round([a for m,a,_,_ in ED if m==n][0]/FPS+o,3)] for n,L in AT_.items() for l,o in L],key=lambda q:q[1])},open(W_+'lines.json','w'))
def draw(f,out):
    for n,a,k,fn in ED:
        if a<=f<a+k:break
    t0=time.time();FL_[3].hide_render=True;fn((f-a)/FPS);t1=time.time();anchors(out[:-4]+'.json');s=bpy.context.scene;s.cycles.seed=f;s.render.filepath=out;s.render.use_file_extension=False;bpy.ops.render.render(write_still=True);print('OK',n,f-a,round(t1-t0,2),round(time.time()-t0,2),flush=True)
print('TOTAL',TOTAL,TOTAL/FPS,flush=True)
if 'test' in sys.argv:
    w=int(sys.argv[2]);setup(w,w*9//16,int(sys.argv[3]),int(os.environ.get('TH','1')))
    for q in sys.argv[4].split(','):
        n,_,u=q.partition('@');a,k=[(a,k) for m,a,k,_ in ED if m==n][0]
        try:draw(a+int(float(u or .5)*(k-1)),W_+f't/{n}_{u or .5}.exr')
        except Exception:import traceback;traceback.print_exc()
if 'batch' in sys.argv:
    QW,QLIM=sys.argv[2],float(sys.argv[3]);QT0=time.time();setup(1280,720,3,1);last=30;FULL=os.environ.get('FULL','').split(',')
    for n in os.environ.get('SH',','.join(m for m,*_ in ED)).split(','):
        a,k=[(a,k) for m,a,k,_ in ED if m==n][0]
        for c in range(a,a+k,8):
            todo=[f for f in range(c,min(c+8,a+k)) if not os.path.exists(W_+f'ex/{f:05d}.exr')]
            if not todo:continue
            try:os.mkdir(W_+f'cl/{c}')
            except FileExistsError:continue
            for f in todo:
                if n not in FULL and (f-a)%2 and f!=a+k-1:      # calm shot: gfx.between() makes this frame
                    if not os.path.exists(W_+f'ex/{f:05d}.json'):
                        fn_=[q for m,_,_,q in ED if m==n][0];FL_[3].hide_render=True;fn_((f-a)/FPS);anchors(W_+f'ex/{f:05d}.json')
                    continue
                if time.time()-QT0+last*1.5>QLIM:os._exit(0)
                t=time.time();o=W_+f'st{QW}.exr';draw(f,o);os.replace(o[:-4]+'.json',W_+f'ex/{f:05d}.json');os.replace(o,W_+f'ex/{f:05d}.exr');last=time.time()-t
