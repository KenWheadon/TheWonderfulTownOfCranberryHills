"""The tracksuit of Tracksuit Suits for people of the folk kind (Pig Man, Cheeto Clown). The cloth is the eel's own (toigo's CC0 sweater and harem pants for MakeHuman) from the avatar workspace; it is repacked once into the format people.py reads.
dress=DRESS gives a Folk the two pieces; finish(h,colour) adds stripes, zip, cuffs and a collar."""
import bpy, json, gzip, struct, os, math, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); AV=os.environ.get('AVATAR_WS',os.path.expanduser('~/ws/bs'))+'/assets/vrm/web/assets/items/'
TY=dict(f='<f4',I='<u4'); JS={'<f4':'Float32Array','<u4':'Uint32Array','|u1':'Uint8Array'}
ITEMS=dict(outfit_track_top='toigo_fisherman_sweater',outfit_track_pants='toigo_harem_pants')
def pack(out,item):
    p=HERE+'/human/proxies/'+out+'.pack'
    if os.path.exists(p): return
    i=json.load(open(AV+item+'.json')); raw=gzip.open(AV+item+'.bin.gz').read(); a={n:np.frombuffer(raw[o:o+c*4],TY[k]) for n,(o,c,k) in i['layout'].items()}; ix=a['indices'].astype(int); nt=len(ix)//3
    A=dict(refs=a['refs'],weights=a['weights'],offsets=a['offsets'],faceSizes=np.full(nt,3,np.uint8),faceVerts=a['source'][ix].astype('<u4'),faceUVs=ix.astype('<u4'),uvs=a['uv'],deleteVerts=a['delete']); L=[];B=b''
    for n,v in A.items():
        B+=b'\0'*(-len(B)%4); L.append(dict(name=n,type=JS[v.dtype.str],offset=len(B),length=len(v))); B+=v.tobytes()
    L.sort(key=lambda x:x['offset']); h=json.dumps(dict(meta=dict(id=item,kind='outfit',scale=[i['scale'][k] for k in 'xyz'],material=dict(name=item,diffuse='outfit_male_worksuit01.jpg',normal='outfit_male_worksuit01_normal.jpg'),vertexCount=i['vertexCount']),arrays=L)).encode(); h+=b' '*(-(len(h)+8)%4); open(p,'wb').write(gzip.compress(b'MHP1'+struct.pack('<I',len(h))+h+B,mtime=0))
def packs(): [pack(o,i) for o,i in ITEMS.items()]
def plain(s,name,meta): m=bpy.data.materials.get('TrackTmp') or bpy.data.materials.new('TrackTmp'); return m
DRESS=[('outfit_track_pants',plain,None),('outfit_track_top',plain,None)]
sm=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
def finish(h,m,ease=.006,collar=True):
    """m: a material made by trk.suit"""
    from character import SCALE
    b=h.rig.data.bones; H=lambda n:np.array(b[n].head_local); g=h.ground
    for nm in('outfit_track_top','outfit_track_pants'):
        o=h.parts.get(nm) or [x for k,x in h.parts.items() if k.startswith(nm)][0]; me=o.data; n=len(me.vertices); co=np.empty(n*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); no=np.empty(n*3); me.vertices.foreach_get('normal',no); no=no.reshape(-1,3); T=np.ones((n,3))*[1,1,0]
        if nm.endswith('top'):
            zl=co[:,2].min(); tr=np.abs(co[:,0])<.24; co=co+no*(ease+.012*tr*(1-sm(zl,zl+.25,co[:,2])))[:,None]
            for S,q in(('Left',1),('Right',-1)):
                A0,E0,W0=H(S+'Arm'),H(S+'ForeArm'),H(S+'Hand'); m_=co[:,0]*q>.02; x=co[:,0]*q; xs=[0,A0[0]*q,E0[0]*q,W0[0]*q]; ay=np.interp(x,xs,[A0[1],A0[1],E0[1],W0[1]]); az=np.interp(x,xs,[A0[2]+.02,A0[2],E0[2],W0[2]]); up=co[:,2]>az+.004; T[m_,0]=(co[:,1]-ay-.004)[m_]; T[m_&~up,2]=-1; T[m_&(x>W0[0]*q-.060),2]=1
            y0=H('Spine1')[1]; fr=(co[:,1]<y0)&(np.abs(co[:,0])<.12); T[fr,1]=np.abs(co[fr,0]); T[tr&(co[:,2]<zl+.045),2]=1; top=co
        else:
            co=co+no*.004
            for S,q in(('Left',1),('Right',-1)):
                A0,E0,W0=H(S+'UpLeg'),H(S+'Leg'),H(S+'Foot'); zs=[W0[2],E0[2],A0[2]]; ay=np.interp(co[:,2],zs,[W0[1],E0[1],A0[1]]); ax=np.interp(co[:,2],zs,[W0[0],E0[0],A0[0]]); m_=co[:,0]*q>0; T[m_,0]=(co[:,1]-ay)[m_]; T[m_&((co[:,0]-ax)*q<=.004),2]=-1
        me.vertices.foreach_set('co',co.astype(np.float32).ravel()); a=me.attributes.new('trim','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',T.astype(np.float32).ravel()); me.materials.clear(); me.materials.append(m); me.update()
        if nm.endswith('top') and collar:
            from collections import Counter
            E=Counter(); [E.update([tuple(sorted(e)) for e in p.edge_keys]) for p in me.polygons]; bd=[e for e,c in E.items() if c==1]; v=np.unique([i for e in bd for i in e]); nk=H('Neck'); v=v[(np.abs(co[v,0])<.16)&(co[v,2]>nk[2]-.20)]; P=co[v]; c=P.mean(0); an=np.arctan2(P[:,0]-c[0],-(P[:,1]-c[1])); k=np.argsort(an); an,P=an[k],P[k]
            N=72; t=np.linspace(-np.pi,np.pi,N,endpoint=False); Q=np.stack([np.interp(t,an,P[:,i],period=2*np.pi) for i in range(3)],1); V=[];C=[]; hs=[-.012,0,.012,.026,.040,.050,.053,.050,.036,.015]; r=np.hypot(Q[:,0]-c[0],Q[:,1]-c[1])
            for j,hh in enumerate(hs):
                inn=j>=7; f=np.clip(hh/.055,0,1); X=Q.copy(); X[:,:2]=c[:2]+(Q[:,:2]-c[:2])*(1-.06*f-.05*inn); X[:,2]=Q[:,2]*(1-.5*f)+(c[2])*.5*f+hh+.004; V+=X.tolist(); C+=[(1,1 if abs(u)>.09 else abs(u)*.08,1) for u in t]
            F=[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(len(hs)-1) for i in range(N)]; mc=bpy.data.meshes.new('trackcollar'); mc.from_pydata(V,[],F); mc.shade_smooth(); mc.materials.append(m); a=mc.attributes.new('trim','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.array(C,np.float32).ravel()); h.weld('trackcollar',mc,'Spine2')
    return h
