"""Builds a rigged, clothed human in Blender from CC0 MakeHuman data. Reads data files only."""
import bpy, gzip, json, struct, os
import numpy as np
from mathutils import Matrix, Vector

TY = {'Uint32Array': np.uint32, 'Uint8Array': np.uint8, 'Float32Array': np.float32,
      'Uint16Array': np.uint16, 'Int32Array': np.int32}
SCALE = 0.1  # MakeHuman works in decimetres


def read_pack(path):
    raw = gzip.decompress(open(path, 'rb').read())
    n = struct.unpack('<I', raw[4:8])[0]
    head = json.loads(raw[8:8 + n])
    # the data block starts at whichever alignment makes the lengths add up
    last = max(head['arrays'], key=lambda a: a['offset'])
    size = last['offset'] + last['length'] * np.dtype(TY[last['type']]).itemsize
    start = 8 + n
    if len(raw) - start != size:
        start = (start + 3) // 4 * 4
    out = {a['name']: np.frombuffer(raw, TY[a['type']], a['length'], start + a['offset']).copy() for a in head['arrays']}
    return head['meta'], out


def read_target(path, n):
    d = np.zeros((n, 3), np.float32)
    for line in gzip.open(path, 'rt'):
        p = line.split()
        if len(p) == 4 and p[0].isdigit():
            d[int(p[0])] = [float(x) for x in p[1:]]
    return d


def to_blender(p):  # Y-up decimetres to Z-up metres, facing -Y
    p = np.asarray(p, np.float32)
    return np.stack([p[:, 0], -p[:, 2], p[:, 1]], 1) * SCALE


def img(path, data=False):
    i = bpy.data.images.load(path, check_existing=True)
    if data:
        i.colorspace_settings.name = 'Non-Color'
    return i


class Human:
    def __init__(self, cfg, data, mp):
        self.cfg, self.data, self.mp = cfg, data, mp
        self.tex = os.path.join(data, 'textures')
        _, b = read_pack(os.path.join(data, 'base.pack'))
        self.base = b
        P = b['positions'].reshape(-1, 3).astype(np.float32)
        self.n = len(P)
        T = os.path.join(mp, 'targets')
        for name, w in cfg['shape'].items():
            P = P + w * read_target(os.path.join(T, name + '.target.gz'), self.n)
        self.P = P
        self.expr = {}
        for ex, parts in cfg['expressions'].items():
            d = sum(w * read_target(os.path.join(T, 'expression/units', cfg.get('expression_set', 'caucasian'), k + '.target.gz'), self.n)
                    for k, w in parts.items())
            self.expr[ex] = d
        self.ground = P[:13380, 1].min() * SCALE
        self._rig()
        self._weights()
        self.parts = {}
        hidden = set()
        for key in ('outfit', 'shoes'):
            if cfg.get(key):
                hidden |= set(self._proxy(key, cfg[key])['deleteVerts'].tolist())
        self._body(hidden)
        for key in ('eyes', 'eyebrows', 'eyelashes', 'hair', 'teeth'):
            if cfg.get(key):
                self._proxy(key, cfg[key])

    # ---- skeleton
    def _rig(self):
        spec = json.load(open(os.path.join(self.mp, 'rigs/standard/rig.mixamo.json')))['bones']
        B = to_blender(self.P)
        groups = json.load(open(os.path.join(self.mp, 'mesh_metadata/basemesh_vertex_groups.json')))
        def at(d):
            if d['strategy'] == 'CUBE':
                idx = [i for a, b in groups[d['cube_name']] for i in range(a, b + 1)]
            elif d['strategy'] == 'VERTEX':
                idx = [d['vertex_index']]
            elif d['strategy'] == 'MEAN':
                idx = d['vertex_indices']
            else:
                raise ValueError(d['strategy'])
            return Vector(B[idx].mean(0).tolist())
        arm = bpy.data.armatures.new('Rig')
        self.rig = bpy.data.objects.new('Actor', arm)
        bpy.context.scene.collection.objects.link(self.rig)
        bpy.context.view_layer.objects.active = self.rig
        bpy.ops.object.mode_set(mode='EDIT')
        for name, d in spec.items():
            e = arm.edit_bones.new(name.split(':')[1])
            e.head, e.tail, e.roll = at(d['head']), at(d['tail']), d.get('roll', 0)
        for name, d in spec.items():
            if d.get('parent'):
                arm.edit_bones[name.split(':')[1]].parent = arm.edit_bones[d['parent'].split(':')[1]]
        bpy.ops.object.mode_set(mode='OBJECT')
        self.rig.hide_render = True
        self.bones = [n.split(':')[1] for n in spec]

    def _weights(self):
        w = json.load(open(os.path.join(self.mp, 'rigs/standard/weights.mixamo.json')))['weights']
        self.W = np.zeros((self.n, len(self.bones)), np.float32)
        for k, lst in w.items():
            j = self.bones.index(k.split(':')[1])
            for i, v in lst:
                self.W[int(i), j] = v
        s = self.W.sum(1, keepdims=True)
        self.W = np.divide(self.W, s, out=np.zeros_like(self.W), where=s > 0)

    # ---- meshes
    def _mesh(self, name, V, faces, uvidx, uvs, W, shapes, subsurf):
        me = bpy.data.meshes.new(name)
        me.from_pydata(to_blender(V).tolist(), [], faces)
        uv = me.uv_layers.new(name='UV')
        flat = np.concatenate([np.asarray(u) for u in uvidx])
        uv.data.foreach_set('uv', uvs[flat].astype(np.float32).ravel())
        me.shade_smooth()
        ob = bpy.data.objects.new(name, me)
        bpy.context.scene.collection.objects.link(ob)
        ob.parent = self.rig
        for j, b in enumerate(self.bones):
            idx = np.nonzero(W[:, j] > 1e-3)[0]
            if len(idx):
                g = ob.vertex_groups.new(name=b)
                for i in idx:
                    g.add([int(i)], float(W[i, j]), 'REPLACE')
        if shapes:
            ob.shape_key_add(name='Basis')
            for k, V2 in shapes.items():
                sk = ob.shape_key_add(name=k); sk.value = 0
                sk.data.foreach_set('co', to_blender(V2).ravel())
        m = ob.modifiers.new('Rig', 'ARMATURE'); m.object = self.rig
        m.use_deform_preserve_volume = False
        if subsurf:
            s = ob.modifiers.new('Smooth', 'SUBSURF'); s.levels = 0; s.render_levels = subsurf
        self.parts[name] = ob
        return ob

    def _body(self, hidden):
        F = self.base['faceVerts'].reshape(-1, 4); U = self.base['faceUVs'].reshape(-1, 4)
        hid = np.zeros(self.n, bool); hid[list(hidden)] = True
        keep = (F < 13380).all(1) & ~hid[F].all(1)
        F, U = F[keep], U[keep]
        used = np.unique(F); remap = np.full(self.n, -1); remap[used] = np.arange(len(used))
        faces = [list(dict.fromkeys(f)) for f in remap[F].tolist()]
        uvi = [[u for i, u in enumerate(us) if f[i] not in f[:i]] for f, us in zip(F.tolist(), U.tolist())]
        shapes = {k: (self.P + d)[used] for k, d in self.expr.items()}
        ob = self._mesh('body', self.P[used], faces, uvi, self.base['uvs'].reshape(-1, 2), self.W[used], shapes, 2)
        ob.data.materials.append(self.skin())

    def _fit(self, meta, a, P):
        r = a['refs'].reshape(-1, 3); w = a['weights'].reshape(-1, 3); o = a['offsets'].reshape(-1, 3)
        s = np.array([1. if q is None else abs(self.P[q[0]][i] - self.P[q[1]][i]) / q[2] for i, q in enumerate(meta['scale'])], np.float32)
        return (P[r] * w[:, :, None]).sum(1) + o * s

    def _proxy(self, kind, name):
        meta, a = read_pack(os.path.join(self.data, 'proxies', name + '.pack'))
        V = self._fit(meta, a, self.P)
        r = a['refs'].reshape(-1, 3); w = np.clip(a['weights'].reshape(-1, 3), 0, None)
        W = (self.W[r] * w[:, :, None]).sum(1); W /= np.maximum(W.sum(1, keepdims=True), 1e-6)
        if kind in ('eyes', 'eyebrows', 'eyelashes', 'hair', 'teeth'):
            W[:] = 0; W[:, self.bones.index('Head')] = 1
        sizes = a['faceSizes']; faces, uvi, c = [], [], 0
        for k in sizes.tolist():
            faces.append(a['faceVerts'][c:c + k].tolist()); uvi.append(a['faceUVs'][c:c + k].tolist()); c += int(k)
        shapes = {k: self._fit(meta, a, self.P + d) for k, d in self.expr.items()} if kind in ('eyebrows', 'eyelashes') else {}
        ob = self._mesh(kind, V, faces, uvi, a['uvs'].reshape(-1, 2), W, shapes, 1)
        ob.data.materials.append(self.eye() if kind == 'eyes' else self.surface(kind, name, meta))
        return a

    # ---- materials
    def _principled(self, name):
        m = bpy.data.materials.new(name); m.use_nodes = True
        return m, m.node_tree, m.node_tree.nodes['Principled BSDF']

    def skin(self):
        m, t, p = self._principled('Skin')
        N, L = t.nodes, t.links
        c = N.new('ShaderNodeTexImage'); c.image = img(os.path.join(self.tex, self.cfg['skin']))
        L.new(c.outputs[0], p.inputs['Base Color'])
        p.inputs['Subsurface Weight'].default_value = 0.18
        p.inputs['Subsurface Radius'].default_value = (1.0, 0.35, 0.2)
        p.inputs['Subsurface Scale'].default_value = 0.006
        p.inputs['Specular IOR Level'].default_value = 0.45
        co = N.new('ShaderNodeTexCoord')
        pores = N.new('ShaderNodeTexVoronoi'); pores.inputs['Scale'].default_value = 900
        L.new(co.outputs['UV'], pores.inputs['Vector'])
        blot = N.new('ShaderNodeTexNoise'); blot.inputs['Scale'].default_value = 60; blot.inputs['Detail'].default_value = 6
        L.new(co.outputs['UV'], blot.inputs['Vector'])
        r = N.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = 0.36; r.inputs['To Max'].default_value = 0.62
        L.new(blot.outputs[0], r.inputs['Value']); L.new(r.outputs[0], p.inputs['Roughness'])
        g = N.new('ShaderNodeRGBToBW'); L.new(c.outputs[0], g.inputs[0])
        b1 = N.new('ShaderNodeBump'); b1.inputs['Strength'].default_value = 0.35; b1.inputs['Distance'].default_value = 0.004
        L.new(g.outputs[0], b1.inputs['Height'])
        b2 = N.new('ShaderNodeBump'); b2.inputs['Strength'].default_value = 0.12; b2.inputs['Distance'].default_value = 0.0006
        L.new(pores.outputs['Distance'], b2.inputs['Height']); L.new(b1.outputs[0], b2.inputs['Normal'])
        L.new(b2.outputs[0], p.inputs['Normal'])
        return m

    def eye(self):
        m, t, p = self._principled('Eye'); N, L = t.nodes, t.links
        c = N.new('ShaderNodeTexImage'); c.image = img(os.path.join(self.tex, self.cfg['eye_colour']))
        L.new(c.outputs[0], p.inputs['Base Color'])
        p.inputs['Roughness'].default_value = 0.12; p.inputs['Coat Weight'].default_value = 1; p.inputs['Coat Roughness'].default_value = 0.02
        clear = N.new('ShaderNodeBsdfTransparent'); gl = N.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = 0.02
        fr = N.new('ShaderNodeFresnel'); fr.inputs[0].default_value = 1.38
        cornea = N.new('ShaderNodeMixShader'); L.new(fr.outputs[0], cornea.inputs[0]); L.new(clear.outputs[0], cornea.inputs[1]); L.new(gl.outputs[0], cornea.inputs[2])
        mix = N.new('ShaderNodeMixShader'); L.new(c.outputs[1], mix.inputs[0]); L.new(cornea.outputs[0], mix.inputs[1]); L.new(p.outputs[0], mix.inputs[2])
        L.new(mix.outputs[0], N['Material Output'].inputs[0])
        return m

    def surface(self, kind, name, meta):
        mt = meta.get('material') or {}
        m, t, p = self._principled(kind); N, L = t.nodes, t.links
        diffuse = self.cfg.get(kind + '_texture') or mt.get('diffuse')
        c = N.new('ShaderNodeTexImage'); c.image = img(os.path.join(self.tex, diffuse))
        L.new(c.outputs[0], p.inputs['Base Color'])
        p.inputs['Roughness'].default_value = mt.get('roughness', 0.8)
        if kind == 'outfit':
            p.inputs['Sheen Weight'].default_value = 0.25; p.inputs['Specular IOR Level'].default_value = 0.25
        if mt.get('alpha') in ('mask', 'blend') or kind in ('eyebrows', 'eyelashes', 'hair'):
            L.new(c.outputs[1], p.inputs['Alpha'])
        if mt.get('normal'):
            n = N.new('ShaderNodeTexImage'); n.image = img(os.path.join(self.tex, mt['normal']), True)
            nm = N.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = 1.0
            L.new(n.outputs[0], nm.inputs['Color']); L.new(nm.outputs[0], p.inputs['Normal'])
        return m
