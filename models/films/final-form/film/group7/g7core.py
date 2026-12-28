# shared by the group 7 films: camera, shot list, drawing, tests. exec'd after the world exists; needs OFF, NAME
import json,time
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc().objects.link(CAM);bpy.context.scene.camera=CAM
def cam(loc,tgt,lens,focus=None,fs=2.8,shake=0,t=0):
    loc=Vector(loc);tgt=Vector(tgt);loc+=Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.003+Vector((math.sin(t*47),0,math.cos(t*53)))*.012*shake
    CAM.location=loc;CAM.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler();d=CAM.data;d.lens=lens;d.sensor_width=36;d.clip_start=.02;d.dof.use_dof=True;d.dof.focus_distance=(Vector(focus or tgt)-loc).length;d.dof.aperture_fstop=fs
def begin(shots):
    global ED,TOTAL
    ED=[];f0=OFF
    for n,s,fn in shots:k=round(s*FPS);ED.append((n,f0,k,fn));f0+=k
    TOTAL=f0-OFF;json.dump([(n,a,k) for n,a,k,_ in ED],open(f'~/w/g7/edit_{NAME}.json','w'))
exec(open('~/w/render.py').read())
def draw(f,out):
    for n,a,k,fn in ED:
        if a<=f<a+k:break
    t0=time.time();fn((f-a)/FPS);t1=time.time();anchors(out[:-4]+'.json');s=bpy.context.scene;s.cycles.seed=f;s.render.filepath=out;s.render.use_file_extension=False;bpy.ops.render.render(write_still=True);print('OK',n,f-a,round(t1-t0,2),round(time.time()-t0,2),flush=True)
def tests():
    if len(sys.argv)>1 and sys.argv[1]=='test':
        w=int(sys.argv[2]);setup(w,w*9//16,int(sys.argv[3]),1)
        for q in sys.argv[4].split(','):
            n,_,u=q.partition('@');a,k=[(a,k) for m,a,k,_ in ED if m==n][0];draw(a+int(float(u or .5)*(k-1)),f'~/w/t/{n}_{u or .5}.exr')
    print('TOTAL',NAME,TOTAL,TOTAL/FPS)
