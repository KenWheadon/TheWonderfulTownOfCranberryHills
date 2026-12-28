"""The seagull, made from the project's duck: longer legs, narrow hooked bill, grey wings with black tips, a pale eye that has seen things. Faces -Y."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix, Quaternion
import ducks as D
from people import link, mat
V=Vector; pi=math.pi; sst=D.sst; LEG=.055     # how much taller than the duck it stands
HP=np.array([0,-.115,.285+LEG]); HINGE=np.array([0,-.200,.342+LEG])
def rotx(Q,a,w=1.): a=a*np.asarray(w); return np.stack([Q[:,0],np.cos(a)*Q[:,1]-np.sin(a)*Q[:,2],np.sin(a)*Q[:,1]+np.cos(a)*Q[:,2]],1)
class Gull:
    def __init__(s,wings=True):
        d=D.data(); P,F,cl=d['P'].copy(),d['F'],d['cl']; C=d['C'].copy(); lum=(C.mean(1)/.85); x,y,z=P.T
        # colours
        fe=cl<=3; C[fe]=np.array([.86,.86,.85])*np.clip(lum[fe,None],.8,1.1); w=cl==1; C[w]=np.array([.36,.39,.43]); k=w&(y>.13); C[k]=np.array([.36,.39,.43])*(1-sst(.13,.17,y[k])[:,None])+np.array([.015,.015,.018])*sst(.13,.17,y[k])[:,None]
        back=(cl==0)&(z>.24)&(y>-.02)&(y<.16); C[back]=C[back]*(1-.8*sst(.24,.27,z[back])[:,None])+np.array([.36,.39,.43])*.8*sst(.24,.27,z[back])[:,None]
        for q in(2,3): m=cl==q; ax=np.abs(x[m]); t=sst(np.percentile(ax,62),np.percentile(ax,80),ax)[:,None]; C[m]=np.array([.40,.43,.47])*(1-t)+np.array([.015,.015,.018])*t
        C[cl==6]=(.72,.36,.27); b=(cl==4)|(cl==5); C[b]=(.88,.50,.035)
        # bill: narrow, deep, longer, hooked
        by0=-.195; u=np.clip((by0-y)/(by0-y[b].min()),0,1); X=P.copy(); X[b,0]*=(.62-.30*u[b]); X[b,1]=by0+(y[b]-by0)*1.12; zc=np.where(cl==5,.349,.340); X[b,2]=zc[b]+(z[b]-zc[b])*(1.35-.25*u[b]); X[b,2]-=np.where(cl[b]==5,.017*sst(.72,1,u[b]),.002*u[b]); red=(cl==4)&(u>.62)&(u<.86); C[red]=(.72,.05,.02)
        X[:,2]+=LEG*np.where(cl==6,sst(.02,.13,z),1.); f=cl==6; X[f,0]*=1.0
        keep=(cl>=0)&(cl!=7); s.e=link(bpy.data.objects.new('Gull',None)); s.e.rotation_mode='QUATERNION'; s.lq=None; s.w=[]; out={}
        for tag,q in(('body',keep&(cl!=2)&(cl!=3)),('R',cl==2),('L',cl==3)):
            mp=np.full(len(P),-1); mp[q]=np.arange(q.sum()); fc=mp[F]; fc=fc[(fc>=0).all(1)]; o=np.zeros(3) if tag=='body' else np.array([-.060 if tag=='R' else .060,0,.262+LEG]); Y=X[q]-o; me=bpy.data.meshes.new('gull'+tag); me.from_pydata(Y.tolist(),[],fc.tolist()); me.shade_smooth(); me.color_attributes.new('Color','FLOAT_COLOR','POINT').data.foreach_set('color',np.c_[np.clip(C[q],0,1),np.ones(q.sum())].astype(np.float32).ravel()); me.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',P[q].astype(np.float32).ravel()); me.attributes.new('gloss','FLOAT','POINT').data.foreach_set('value',np.where((cl[q]==4)|(cl[q]==5),.7,0).astype(np.float32)); me.materials.append(D.coat()); ob=link(bpy.data.objects.new('gull'+tag,me)); ob.parent=s.e; out[tag]=ob
            if tag!='body': ob.location=o.tolist(); s.w.append((ob,-1 if tag=='R' else 1)); ob.scale=(1.45,.95,1)
        s.o=out['body']; q=keep&(cl!=2)&(cl!=3); c=cl[q]; Y0=X[q]; s.o.shape_key_add(name='Basis')
        def add(n,Y): k=s.o.shape_key_add(name=n); k.slider_min=-2; k.slider_max=2; k.data.foreach_set('co',Y.astype(np.float32).ravel()); k.value=0
        Y=Y0.copy(); m=c==4; Y[m]=rotx(Y0[m]-HINGE,math.radians(26))+HINGE; m=c==5; Y[m]=rotx(Y0[m]-HINGE,-math.radians(9))+HINGE; add('quack',Y)
        w=np.where(c==0,sst(.262+LEG,.318+LEG,Y0[:,2])*sst(-.045,-.10,Y0[:,1]),0.); w[(c==4)|(c==5)]=1; Y=Y0.copy(); m=c==6; Y[m,2]=.16+LEG+(Y0[m,2]-.13)*.15; Y[m,1]=Y0[m,1]*.5; add('sit',Y)
        arm=bpy.data.armatures.new('GullRig'); s.rig=link(bpy.data.objects.new('GullRig',arm)); s.rig.hide_render=True; s.rig.parent=s.e; bpy.context.view_layer.objects.active=s.rig; bpy.ops.object.mode_set(mode='EDIT')
        for nme,hd in(('root',(0,0,0)),('head',HP.tolist())): eb=arm.edit_bones.new(nme); eb.head=hd; eb.tail=(hd[0],hd[1]+.05,hd[2])
        bpy.ops.object.mode_set(mode='OBJECT'); s.rq=arm.bones['head'].matrix_local.to_3x3()
        for nme,ww in(('root',1-w),('head',w)):
            vg=s.o.vertex_groups.new(name=nme); wr=np.round(ww,2)
            for u in np.unique(wr):
                if u>0: vg.add(np.nonzero(wr==u)[0].tolist(),float(u),'REPLACE')
        md=s.o.modifiers.new('Rig','ARMATURE'); md.object=s.rig; s.pb=s.rig.pose.bones['head']; s.pb.rotation_mode='QUATERNION'; s.lh=None
        Y=Y0.copy(); m=c==1; Y[m]=Y0[m]*[.35,.8,.75]+[0,0,.05+.25*LEG]; add('fly',Y)
        ce=np.array([0,.02,.185+LEG]); r=Y0-ce; e=r/[.105,.17,.11]; rr=np.linalg.norm(e,axis=1); g=sst(1.75,.55,rr)*((c==0)|(c==1)); un=e/(rr[:,None]+1e-6); Y=Y0+un*[.075,.045,.060]*(g*sst(0,.6,rr))[:,None]; add('fat',Y)
        for i,(yy,zz) in enumerate(((-.135,.300),(-.120,.262),(-.105,.222))):    # something going down the neck
            k=np.exp(-((Y0[:,1]-yy)**2+(Y0[:,2]-zz-LEG)**2)/.026**2)*(c==0); ax=np.array([0,yy+.02,0]); v=Y0-ax; v[:,2]=0; v/=np.linalg.norm(v,axis=1,keepdims=True)+1e-9; add(f'gulp{i}',Y0+v*(.030*k)[:,None])
        s.k=s.o.data.shape_keys.key_blocks
        # eyes on a pivot that goes with the head
        s.h=link(bpy.data.objects.new('gullhead',None)); s.h.parent=s.e; s.h.location=HP.tolist(); s.h.rotation_mode='XYZ'; e7=X[cl==7]; s.E=[]; yel=mat('GullIris',(.93,.80,.30),.12,Coat_Weight=1.); blk=mat('GullPupil',(.003,.003,.004),.05,Coat_Weight=1.); ring=mat('GullRing',(.75,.10,.02),.45); lm=mat('GullLid',(.78,.77,.75),.7); R=.0135
        for sx in(-1,1):
            q=e7[e7[:,0]*sx>0]; at=(q.max(0)+q.min(0))/2; n=V((sx*.86,-.50,.10)).normalized(); r3=n.to_track_quat('Z','Y').to_matrix().to_4x4(); L=[]
            for m,rad,hh,off in((ring,R*1.05,.42,0),(yel,R*.90,.60,.0),(blk,R*.42,.62,.0021)):
                bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=32,ring_count=20); o=bpy.context.object; o.data.shade_smooth(); o.data.materials.append(m); o.data.transform(Matrix.Diagonal((rad,rad,R*hh,1))); o.matrix_world=Matrix.Translation(V((at-HP).tolist())-n*.0025+n*off)@r3; o.parent=s.h; L.append(o)
            bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=32,ring_count=20); o=bpy.context.object; o.data.shade_smooth(); o.data.materials.append(lm); o.data.transform(Matrix.Diagonal((R*1.12,R*1.12,R*.78,1)))
            import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y<-1e-5],context='VERTS'); bm.to_mesh(o.data); bm.free(); e=link(bpy.data.objects.new('lidp',None)); e.parent=s.h; e.matrix_local=Matrix.Translation(V((at-HP).tolist())-n*.0025)@r3; o.parent=e; o.rotation_mode='XYZ'; o.location=(0,0,0); s.E.append((sx,o,L[2]))
    def pose(s,f,M,quack=0.,turn=0.,nod=0.,tilt=0.,fly=None,fat=0.,gulp=None,lid=.25,pitch=0.,sq=1.,sit=0.):
        """pitch leans the whole bird forward about its hips; gulp 0..1 runs down the neck"""
        c=Matrix.Translation((0,.03,.17)); W=M@c@Matrix.Rotation(pitch,4,'X')@c.inverted()@Matrix.Diagonal((1/math.sqrt(sq),1/math.sqrt(sq),sq,1)); l,r,k=W.decompose()
        if s.lq and s.lq.dot(r)<0: r.negate()
        s.lq=r.copy(); s.e.location,s.e.rotation_quaternion,s.e.scale=l,r,k; [s.e.keyframe_insert(p,frame=f) for p in('location','rotation_quaternion','scale')]
        val=dict(quack=quack,sit=sit,fat=fat,fly=1. if fly is not None else 0.)
        for i in range(3): val[f'gulp{i}']=max(0,1-abs((gulp if gulp is not None else -9)*4-1-i)) if gulp is not None else 0
        for n,v in val.items(): s.k[n].value=v; s.k[n].keyframe_insert('value',frame=f)
        R=Matrix.Rotation(turn*math.radians(45),3,'Z')@Matrix.Rotation(nod*math.radians(30),3,'X')@Matrix.Rotation(tilt*math.radians(30),3,'Y'); s.h.rotation_mode='QUATERNION'; q=R.to_quaternion(); s.h.rotation_quaternion=q; s.h.keyframe_insert('rotation_quaternion',frame=f); q=(s.rq.inverted()@R@s.rq).to_quaternion()
        if s.lh and s.lh.dot(q)<0: q.negate()
        s.lh=q.copy(); s.pb.rotation_quaternion=q; s.pb.keyframe_insert('rotation_quaternion',frame=f)
        for sx,o,p in s.E: o.rotation_euler=(math.radians(-62+110*lid),0,0); o.keyframe_insert('rotation_euler',frame=f)
        for w,sd in s.w:
            w.rotation_euler=(.14*math.cos(fly),-sd*(.15+.75*math.sin(fly)),0) if fly is not None else (0,0,0); w.hide_render=fly is None; w.keyframe_insert('rotation_euler',frame=f); w.keyframe_insert('hide_render',frame=f)
