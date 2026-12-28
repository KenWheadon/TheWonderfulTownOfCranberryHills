# exec'd at the end of a scene file. test W spp shot@sec,... | batch who limit [shots]
import time
OUT=f'~/w/g4/{SCENE}';os.makedirs(OUT+'/ex',exist_ok=True);os.makedirs(OUT+'/t',exist_ok=True)
ED=[];f0=0
for n,s,fn in SHOTS:k=round(s*FPS);ED.append((n,f0,k,fn));f0+=k
json.dump([(n,a,k) for n,a,k,_ in ED],open(OUT+'/edit.json','w'))
def setup(w,spp,th):
    r=SC.render;r.engine='CYCLES';c=SC.cycles;c.samples=spp;c.use_adaptive_sampling=False;c.use_light_tree=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter='FAST'
    c.max_bounces=3;c.diffuse_bounces=1;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=6;c.sample_clamp_indirect=3;c.sample_clamp_direct=12;c.caustics_reflective=c.caustics_refractive=False;c.blur_glossy=1
    r.resolution_x=w;r.resolution_y=w*9//16;r.use_persistent_data=True;i=r.image_settings;i.file_format='OPEN_EXR';i.color_mode='RGB';i.color_depth='16';i.exr_codec='DWAA';r.threads_mode='FIXED';r.threads=th
def draw(f,out):
    n,a,k,fn=next(e for e in ED if e[1]<=f<e[1]+e[2]);t0=time.time();fn((f-a)/FPS);t1=time.time();SC.cycles.seed=f;SC.render.filepath=out;SC.render.use_file_extension=False;bpy.ops.render.render(write_still=True);print('OK',n,f-a,round(t1-t0,2),round(time.time()-t0,2),flush=True)
print('TOTAL',SCENE,f0,f0/FPS)
if sys.argv[1]=='test':
    setup(int(sys.argv[2]),int(sys.argv[3]),int(os.environ.get('TH','1')))
    for q in sys.argv[4].split(','):
        n,_,u=q.partition('@');a,k=next((e[1],e[2]) for e in ED if e[0]==n)
        try:draw(a+min(k-1,int(float(u or 1)*FPS)),f'{OUT}/t/{n}_{u or 1}.exr')
        except Exception:import traceback;traceback.print_exc()
else:
    T0=time.time();who,lim=sys.argv[2],float(sys.argv[3]);want=sys.argv[4].split(',') if len(sys.argv)>4 else [e[0] for e in ED];setup(1280,3,1);last=25;CL=f'{OUT}/cl';os.makedirs(CL,exist_ok=True)
    for n in want:
        a,k=next((e[1],e[2]) for e in ED if e[0]==n)
        for c in range(a,a+k,8):
            todo=[f for f in range(c,min(c+8,a+k)) if not os.path.exists(f'{OUT}/ex/{f:05d}.exr')]
            if n in globals().get('EVEN',()) and c>a:todo=[f for f in todo if (f-a)%2==0 or f==a+k-1]        # calm shot: odd frames are made from their neighbours when grading
            if not todo:continue
            try:os.mkdir(f'{CL}/{c}')
            except FileExistsError:continue
            for f in todo:
                if time.time()-T0+last*1.4>lim:os._exit(0)
                t=time.time();o=f'{OUT}/st{who}.exr';draw(f,o);os.replace(o,f'{OUT}/ex/{f:05d}.exr');last=time.time()-t
    os._exit(0)
