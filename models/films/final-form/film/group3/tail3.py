ED=[]
for base,S in((0,S3),(4000,S4),(6000,S7)):
    f0=base
    for n,s,fn in S:k=round(s*24);ED.append((n,f0,k,fn));f0+=k
    print('LEN',base,(f0-base)/24)
exec(open('~/w/render.py').read())
import time
def draw(f,out):
    for n,a,k,fn in ED:
        if a<=f<a+k:break
    t0=time.time();FL_[3].hide_render=True;fn((f-a)/24);t1=time.time();anchors(out[:-4]+'.json');s=bpy.context.scene;s.cycles.seed=f;s.render.filepath=out;s.render.use_file_extension=False;bpy.ops.render.render(write_still=True);print('OK',n,f-a,round(t1-t0,2),round(time.time()-t0,2),flush=True)
json.dump([(n,a,k) for n,a,k,_ in ED],open('~/w/edit.json','w'));json.dump(SC,open('~/w/scenes.json','w'))
if len(sys.argv)>1 and sys.argv[1]=='test':
    w=int(sys.argv[2]);setup(w,w*9//16,int(sys.argv[3]),1)
    for q in sys.argv[4].split(','):
        n,_,u=q.partition('@');a,k=[(a,k) for m,a,k,_ in ED if m==n][0];draw(a+int(float(u or .5)*(k-1)),f'~/w/t/{n}_{u or .5}.exr')
