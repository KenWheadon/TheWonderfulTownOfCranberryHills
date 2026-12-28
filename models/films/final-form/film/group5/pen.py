class MPen:
    """businessman's pen that can melt. Grip point is the origin, tip along +Z .055, end along -Z"""
    def __init__(s):
        s.n=22;s.k=12;s.m=mat('penm',color=(.02,.03,.10),rough=.16,coat=1);s.g=mat('peng',color=(.85,.60,.20),rough=.2,metal=1);s.o=newm('mpen',[(0,0,0)]*(s.n*s.k),gridf(s.n,s.k,True),s.m);s.o.data.materials.append(s.g);s.o.data.polygons.foreach_set('material_index',[1 if (i//s.k) in(0,1,2,11) else 0 for i in range((s.n-1)*s.k)]);bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=1);s.d=bpy.context.object;s.d.data.materials.append(s.m);bpy.ops.object.shade_smooth();s.ob=[s.o,s.d];s.off()
    def off(s):
        for o in s.ob:o.hide_render=True
    def at(s,p,ax,melt=0,t=0,drop=None):
        """melt 0..1 bends everything beyond the grip towards the floor; drop = seconds since a drip let go"""
        p=Vector(p);ax=Vector(ax).normalized();dn=Vector((0,0,-1));C=[];z=np.linspace(-.080,.060,s.n);C=[None]*s.n;g=int(np.argmin(abs(z)));C[g]=p.copy()
        for q in(range(g+1,s.n),range(g-1,-1,-1)):
            for i in q:
                sg=1 if i>g else -1;u=abs(z[i])/.08;k=min(1,melt*1.5*u**.8);d=(ax*sg).lerp(dn,k).normalized();C[i]=C[i-sg]+d*(z[1]-z[0])*(1+.9*melt*u)
        V=[];x=None
        for i in range(s.n):
            d=(C[min(i+1,s.n-1)]-C[max(i-1,0)]).normalized();x=d.orthogonal().normalized() if x is None else (x-d*x.dot(d)).normalized();y=d.cross(x);r=.0062
            if i>s.n-5:r*=(s.n-1-i)/4*.85+.12
            if i==0:r*=.7
            end=max(0,1-min(i,s.n-1-i)/3);r=r*(1-.25*melt)+.0042*melt*end;V+=[C[i]+(x*math.cos(2*math.pi*j/s.k)+y*math.sin(2*math.pi*j/s.k))*r for j in range(s.k)]
        s.o.matrix_world=Matrix.Identity(4);s.o.data.vertices.foreach_set('co',np.array([v[:] for v in V],np.float32).ravel());s.o.data.update();s.o.hide_render=False;s.d.hide_render=True;s.tip=C[-1]
        if drop is not None and drop>=0:s.d.hide_render=False;q=C[-1]+dn*(.006+4.9*drop*drop);s.d.location=q;s.d.scale=(.0045,.0045,.0045+.02*min(.4,drop))
