def setup(w,h,spp,threads):
    s=bpy.context.scene;r=s.render;r.engine='CYCLES';c=s.cycles;c.samples=spp;c.use_adaptive_sampling=False;c.use_light_tree=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter='FAST'
    c.max_bounces=3;c.diffuse_bounces=1;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=6;c.sample_clamp_indirect=3;c.sample_clamp_direct=12;c.caustics_reflective=c.caustics_refractive=False;c.blur_glossy=1
    r.resolution_x=w;r.resolution_y=h;r.use_persistent_data=True;v=s.view_layers[0];v.use_pass_z=True;v.use_pass_object_index=True
    i=r.image_settings;i.media_type='MULTI_LAYER_IMAGE';i.file_format='OPEN_EXR_MULTILAYER';i.color_depth='16';i.exr_codec='DWAA';r.threads_mode='FIXED';r.threads=threads
def anchors(p):
    M_=CAM.matrix_world=Matrix.Translation(CAM.location)@CAM.rotation_euler.to_matrix().to_4x4();I=M_.inverted();fpx=CAM.data.lens/36
    def pr(v):q=I@v;z=max(.05,-q.z);return [.5+q.x/z*fpx,.5*9/16-q.y/z*fpx,z]      # in units of image width, y down
    L=[]
    for k,q,s,d,o in FXL:
        a=pr(q)
        if a[2]<.25 or not(-.6<a[0]<1.6 and -.6<a[1]<1.4):continue      # behind the camera or far outside the picture
        e=dict(k=k,p=a,s=float(s),m=fpx/a[2],**{x:float(y) for x,y in o.items()})
        if d is not None:b=pr(q+d*.05);e['d']=[(b[0]-a[0])/.05/e['m'],(b[1]-a[1])/.05/e['m']]
        L.append(e)
    json.dump(dict(fx=L,fz=pr(FN.fh.H@Vector((0,0,.1))) if hasattr(FN.fh,'H') else [.5,.3,2.0]),open(p,'w'))
