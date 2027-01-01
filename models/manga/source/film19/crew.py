"""crew.py : the seven robbers of chapter 18, hired. Their own stripes, masks and hats, the store's grey apron and a badge that says TRAINEE"""
import look18 as LK,house as HO
from park import cube,words
def staff(i=0):
    h=LK.burglar(i); HO.apron(h,'PkG'); z=h.rig.data.bones['Spine2'].head_local.z+.06; y=-.14
    G=[g[0] for g in h.garments.values()] if hasattr(h,'garments') else []
    for q in G:
        q=q[(abs(q[:,2]-z)<.03)&(abs(q[:,0])<.10)]
        if len(q): y=min(y,float(q[:,1].min()))
    b=cube((0,y-.040,z),(.19,.006,.062),'PkPaper','badge19',bevel=.002); t=words('TRAINEE',(0,y-.044,z),.038,'PkInk'); h.rigid('Spine2',[b],'badge19'); h.rigid('Spine2',[t],'badge19t') if t.type=='MESH' else setattr(t,'hide_render',True); return h
