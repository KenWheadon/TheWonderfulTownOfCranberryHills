import sys;sys.argv=['g7s.py','x'];exec(open('~/w/g7s.py').read())
setup(640,360,3,4)

PG={}
def plug(k,M,d,r,b):
    # batter filling the end of the sleeve, so no empty cuff shows
    if k not in PG:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=1);o=bpy.context.object;[setattr(p,'use_smooth',True) for p in o.data.polygons]
        for v in o.data.vertices:v.co*=1+.06*math.sin(v.co.x*7+1)*math.sin(v.co.y*6)+.05*math.sin(v.co.z*9+v.co.x*4)
        m=EE._fry[0];o.data.materials.append(m);PG[k]=o
    o=PG[k];o.hide_render=False;o.matrix_world=Matrix.Translation(M@EE.pos('hand_'+k)+d*b)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((r,r*.9,.07,1))
def mk(hx,hy,hz,mix):
    def ES(t,**k):
        [o.__setattr__('hide_render',True) for o in PL]
        EE.show(True);EE.put(120.2,.16,14,sit=True,z=H0-.30-.27-EE.pz+.40,lean=10);bear.fried(EE,True)
        for s,x in(('l',1),('r',-1)):
            d=Vector((0,-.7,-.7))
            for _ in range(5):
                EE.hand(s,EE.arm.matrix_world@Vector((x*hx,hy,EE.pz+hz)),d=d,curl=16);M=EE.arm.matrix_world
                d=(M@EE.pos('hand_'+s)-M@EE.pos('lowerarm_'+s)).normalized().lerp(Vector((0,-.6,-.8)),mix)
            plug(s,EE.arm.matrix_world,(M@EE.pos('hand_'+s)-M@EE.pos('lowerarm_'+s)).normalized(),R_,B_)
        EJ.pose(t,**k)
    return ES
V=[(.20,-.40,.15,.25)]*4;RB=[(.034,-.01),(.042,-.01),(.042,-.03),(.05,-.03)]
a=[a for n,a,*_ in ED if n=='eelw'][0]
for i,v in enumerate(V):ES=mk(*v);R_,B_=RB[i];draw(a+60,f'~/w/t/V{i}.exr')
