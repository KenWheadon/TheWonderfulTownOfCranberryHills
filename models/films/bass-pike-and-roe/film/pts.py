import sys; sys.argv=['bps.py','x']
exec(open('~/w/bps.py').read())
import numpy as np
s_evid(BANG+.03); dg=bpy.context.evaluated_depsgraph_get(); dg.update(); P=[]
for o in bpy.context.scene.objects:
    if o.pass_index!=1 or o.hide_render or o.type!='MESH': continue
    e=o.evaluated_get(dg); me=e.to_mesh(); me.calc_loop_triangles(); v=np.array([x.co[:] for x in me.vertices]); M=np.array(e.matrix_world); v=v@M[:3,:3].T+M[:3,3]; f=np.array([t.vertices[:] for t in me.loop_triangles]); print(o.name,len(v),v.min(0).round(2),v.max(0).round(2)); P.append(v[f]); e.to_mesh_clear()
T=np.concatenate(P); a=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1); rg=np.random.default_rng(1); k=rg.choice(len(T),60000,p=a/a.sum()); u,v=rg.random((2,60000)); s=u+v>1; u[s],v[s]=1-u[s],1-v[s]; p=T[k,0]+(T[k,1]-T[k,0])*u[:,None]+(T[k,2]-T[k,0])*v[:,None]; p=p[p[:,2]>.79]; np.save('~/w/baked/mv/pts.npy',p); print('PTS',len(p))
