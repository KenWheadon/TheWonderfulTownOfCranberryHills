"""furniture.py OUT_DIR : close copies of the Poly Haven things that show in chapter 14 (pages 14, 17 and 18 of it), built after the approved roughs, for when api.polyhaven.com is out of reach.
Each is saved as OUT_DIR/NAME/NAME.gltf, the way the films load them:  python furniture.py OUT && cp -r OUT/* WORKSPACE/dl/"""
import sys, os, math, numpy as np, bpy
from mathutils import Vector as V, Matrix
O = sys.argv[1]; ONLY = sys.argv[2:]; pi = math.pi
def mat(n, c, e=0.):
    m = bpy.data.materials.new(n); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*((c,) * 3 if np.isscalar(c) else c), 1); p.inputs['Roughness'].default_value = .7
    if e: p.inputs['Emission Color'].default_value = (1, 1, 1, 1); p.inputs['Emission Strength'].default_value = e
    return m
def mesh(vs, fs, m, smooth=False, name='part'):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs], [], fs); me.materials.append(m); me.validate(); me.update(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    import bmesh; b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); me.polygons.foreach_set('use_smooth', [smooth] * len(me.polygons)); return o
def box(a, b, m, rot=None, at=(0, 0, 0)):
    x0, y0, z0 = a; x1, y1, z1 = b; P = [V((x, y, z)) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    if rot is not None: P = [V(at) + rot @ p for p in P]
    return mesh(P, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], m)
def lathe(prof, m, at=(0, 0, 0), n=28, rot=None):
    P = [V((r * math.cos(2 * pi * j / n), r * math.sin(2 * pi * j / n), z)) for r, z in prof for j in range(n)]; P = [V(at) + (rot @ p if rot is not None else p) for p in P]
    return mesh(P, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(prof) - 1) for j in range(n)] + [tuple(range(n)), tuple((len(prof) - 1) * n + j for j in range(n))], m, True)
def tube(pts, r, m, n=10):
    P = np.array(pts, float); R = np.full(len(P), r) if np.isscalar(r) else np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(r)), r); t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-9; ref = np.array([0, 0, 1.]) if abs(t[0, 2]) < .9 else np.array([1., 0, 0]); v = []
    for p, d, q in zip(P, t, R): a = np.cross(d, ref); a /= np.linalg.norm(a) + 1e-9; b = np.cross(d, a); ref = np.cross(a, d); v += [p + q * (a * math.cos(k * 2 * pi / n) + b * math.sin(k * 2 * pi / n)) for k in range(n)]
    return mesh(v, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(P) - 1) for j in range(n)] + [tuple(range(n)), tuple((len(P) - 1) * n + j for j in range(n))], m, True)
def smooth(pts, n=40):
    """a soft curve through points"""
    P = [V(p) for p in pts]; P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; Q = []; k = len(P) - 3
    for i in range(k):
        a, b, c, d = P[i:i + 4]
        for j in range(n // k + 1): t = j / (n // k + 1); Q.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return Q + [P[-2]]
def slab(outline, y0, y1, m, put=lambda x, y, z: (x, y, z)):
    """a flat board with this outline (x, z), from y0 to y1"""
    n = len(outline); return mesh([put(x, y0, z) for x, z in outline] + [put(x, y1, z) for x, z in outline], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m)

def GreenChair_01():      # a French armchair: a back with a wavy top, open arms, a deep apron, bent legs. It looks towards -Y
    w = mat('GreenChair_01', .035); f = mat('GreenChair_01_cloth', .065); lean = Matrix.Rotation(math.radians(-11), 3, 'X'); B = V((0, .22, .46))
    half = [(0, .600), (.06, .595), (.11, .575), (.15, .560), (.20, .558), (.245, .535), (.262, .49), (.258, .40), (.246, .25), (.232, .10), (.222, .035), (.19, .012), (.10, .005), (0, .004)]
    ring = [V((x, 0, z)) for x, z in half] + [V((-x, 0, z)) for x, z in half[-2:0:-1]]; ring = smooth(ring + [ring[0]], 110)[:-1]; c = V((0, 0, .30))
    F = lambda p, y: B + lean @ V((p.x, y, p.z)); n = len(ring); inn = [c + (p - c) * .84 for p in ring]
    tube([F(p, 0) for p in ring + ring[:2]], .021, w, 8)
    mesh([F(p, -.022) for p in inn] + [F(c, -.045)], [(i, (i + 1) % n, n) for i in range(n)], f, True); mesh([F(p, .020) for p in inn] + [F(c, .024)], [(i, (i + 1) % n, n) for i in range(n)], f, True); k = [c + (p - c) * .93 for p in ring]
    for y in (-.018, .018): mesh([F(p, y) for p in ring] + [F(p, y) for p in inn], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], w, True)
    seat = [(-.27, -.27), (-.14, -.305), (0, -.315), (.14, -.305), (.27, -.27), (.285, -.10), (.245, .22), (0, .24), (-.245, .22), (-.285, -.10)]; s = smooth([V((x, y, 0)) for x, y in seat] + [V((*seat[0], 0))], 60)[:-1]; n = len(s)
    lo = lambda p: .335 + .03 * math.cos(p.x * 2 * pi / .28)      # the apron hangs in waves
    mesh([(p.x, p.y, .435) for p in s] + [(p.x, p.y, lo(p)) for p in s], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], w, True)
    R = [(1., .435), (.97, .475), (.80, .505), (.45, .52), (.01, .525)]; mesh([(p.x * q, p.y * q, z) for q, z in R for p in s], [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(R) - 1) for j in range(n)], f, True)
    for sx in (-1, 1):
        tube(smooth([(sx * .25, .25, .71), (sx * .285, .12, .705), (sx * .305, -.02, .690), (sx * .315, -.13, .675), (sx * .325, -.17, .655), (sx * .315, -.185, .635)]), (.017, .019, .021, .022, .020, .012), w); tube(smooth([(sx * .315, -.13, .665), (sx * .300, -.10, .60), (sx * .270, -.10, .52), (sx * .275, -.12, .44)]), .018, w); box((sx * .305 - .028, -.10, .69), (sx * .305 + .028, .07, .725), f)
        tube(smooth([(sx * .255, -.255, .40), (sx * .285, -.285, .33), (sx * .275, -.28, .22), (sx * .245, -.255, .10), (sx * .245, -.265, .035), (sx * .265, -.29, .012)]), (.034, .036, .025, .017, .016, .024), w); tube(smooth([(sx * .225, .215, .46), (sx * .225, .225, .33), (sx * .225, .235, .18), (sx * .225, .285, .012)]), (.024, .026, .020, .017), w)
def metal_office_desk():
    b = mat('metal_office_desk', .035); t = mat('metal_office_desk_top', .30); L, D = 1.83, .955
    box((-L / 2 + .004, -D / 2 + .004, .755), (L / 2 - .004, D / 2 - .004, .79), t); box((-L / 2, -D / 2, .735), (L / 2, D / 2, .788), b); x = L / 2 - .03; y = D / 2 - .03
    for s in (-1, 1): box((s * x - (s > 0) * .46, -y, .085), (s * x + (s < 0) * .46, y, .736), b)
    box((-x, y - .03, .25), (x, y, .736), b)
    for s in (-1, 1):
        for q in (-1, 1): box((s * (x - .05) - .025, q * (y - .22 if q < 0 else y - .03) - .025, 0), (s * (x - .05) + .025, q * (y - .22 if q < 0 else y - .03) + .025, .086), b)
        for z0, z1 in ((.10, .36), (.37, .55), (.56, .725)): x0, x1 = sorted((s * x - s * .445, s * x - s * .015)); box((x0, -y - .012, z0), (x1, -y, z1), b); box(((x0 + x1) / 2 - .07, -y - .03, z1 - .05), ((x0 + x1) / 2 + .07, -y - .012, z1 - .035), t)
def drawer_cabinet():      # open shelves above, drawers below, on feet. Its front looks towards -Y
    w = mat('drawer_cabinet', .05); q = mat('drawer_cabinet_drawers', .20); W, D, H = 1.00, .46, 1.92; p = .024; zs = (.10, 1.02, 1.44, 1.87)
    for sx in (-1, 1):
        for sy in (-1, 1): box((sx * (W / 2) - (sx > 0) * p, sy * (D / 2) - (sy > 0) * p, 0), (sx * (W / 2) + (sx < 0) * p, sy * (D / 2) + (sy < 0) * p, H), w)
    for z in zs: box((-W / 2, -D / 2, z), (W / 2, D / 2, z + .022), w)
    for sx in (-1, 1): box((sx * W / 2 - (sx > 0) * .03, -D / 2 + .01, .12), (sx * W / 2 + (sx < 0) * .03, D / 2 - .01, 1.05), w)
    box((-W / 2 + .02, D / 2 - .03, .12), (W / 2 - .02, D / 2 - .01, 1.05), w); n = 4; h = (1.03 - .30) / n
    for i in range(n): z = .30 + i * h; box((-W / 2 + .05, -D / 2 - .012, z + .018), (W / 2 - .05, -D / 2 + .02, z + h - .018), q)
    box((-.014, -D / 2, 1.04), (.014, -D / 2 + .03, 1.88), w)
def desk_lamp_arm_01():      # black, two arms and a cone that shines
    k = mat('desk_lamp_arm_01', .02); g = mat('desk_lamp_arm_01_light', .9, 6.); z = -.09; lathe([(.001, z), (.10, z), (.10, z + .02), (.03, z + .035), (.001, z + .036)], k)
    a, b, c = V((0, 0, z + .03)), V((0, .15, z + .46)), V((0, .045, z + .86))
    for s in (-.014, .014): tube([a + V((s, 0, 0)), b + V((s, 0, 0))], .007, k); tube([b + V((s, 0, 0)), c + V((s, 0, 0))], .007, k)
    for q in (a, b, c): lathe([(.022, -.022), (.022, .022)], k, q, 16, Matrix.Rotation(pi / 2, 3, 'Y'))
    R = Matrix.Rotation(math.radians(-28), 3, 'X'); lathe([(.030, .075), (.040, .04), (.055, 0), (.098, -.10), (.094, -.10), (.05, 0), (.025, .05)], k, c, 28, R); lathe([(.001, -.06), (.072, -.06), (.072, -.066), (.001, -.066)], g, c, 24, R)
def covered_car():      # a car under its dust sheet; only the feet of the wheels show. Its length is along Y
    m = mat('covered_car', .035); wh = mat('covered_car_wheel', .03); L, W = 4.15, 1.82; U, N = 64, 40; P = []
    def top(y): return float(np.interp(y, (-2.1, -2.0, -1.55, -.75, -.35, .75, 1.35, 1.95, 2.1), (.60, .86, 1.00, 1.08, 1.36, 1.42, 1.22, .98, .62)))
    for i in range(U + 1):
        y = -L / 2 + L * i / U; e = (1 - abs(2 * i / U - 1) ** 9) ** .40; h = top(y); q = W / 2 * (.84 + .16 * e); k = .22 + (h - .22) * (.72 + .28 * e); u = min(.86, k - .10); ro = .72 if h > 1.1 else .76
        S = [(1.0, .22), (1.02, u), (.97, u + .05), (ro + .05, k - .04), (ro - .06, k), (0, k + .012)]; S = S + [(-x, z) for x, z in S[-2::-1]]; w_ = np.r_[0, np.cumsum([math.hypot((b[0] - a[0]) * q, b[1] - a[1]) for a, b in zip(S, S[1:])])]
        for j in range(N + 1): s = w_[-1] * j / N; P.append((q * np.interp(s, w_, [a[0] for a in S]), y, np.interp(s, w_, [a[1] for a in S]) + .010 * math.sin(y * 9 + j * .6) * math.sin(pi * j / N)))
    mesh(P, [(i * (N + 1) + j, i * (N + 1) + j + 1, (i + 1) * (N + 1) + j + 1, (i + 1) * (N + 1) + j) for i in range(U) for j in range(N)] + [tuple(range(N + 1)), tuple(U * (N + 1) + j for j in range(N + 1))], m, True)
    box((-.90, -2.0, .17), (.90, 2.0, .27), wh)
    for x in (-.74, .74):
        for y in (-1.30, 1.28): lathe([(.20, -.10), (.31, -.095), (.32, 0), (.31, .095), (.20, .10)], wh, (x, y, .32), 30, Matrix.Rotation(pi / 2, 3, 'Y'))
def fire_hydrant():      # two of them side by side, as in the original
    for x, n, c in ((-.30, 'fire_hydrant', .14), (.30, 'fire_hydrant_aged', .12)):
        m = mat(n, c); d = mat(n + '_dark', .05); lathe([(.001, 0), (.165, 0), (.165, .035), (.115, .04), (.105, .07), (.115, .40), (.120, .52), (.155, .525), (.155, .56), (.135, .575), (.125, .65), (.085, .715), (.045, .735), (.045, .775), (.001, .78)], m, (x, 0, 0))
        for a, r, l in ((0, .058, .19), (pi, .058, .19), (-pi / 2, .078, .20)): R = Matrix.Rotation(a, 3, 'Z') @ Matrix.Rotation(pi / 2, 3, 'Y'); lathe([(r, .08), (r, l - .04), (r + .016, l - .04), (r + .016, l), (.02, l + .005), (.02, l + .03), (.001, l + .03)], m, (x, 0, .45), 20, R); lathe([(r * .6, l + .004), (r * .6, l + .012)], d, (x, 0, .45), 20, R)
def street_lamp_01():
    k = mat('street_lamp_01', .02); g = mat('street_lamp_01_glass', .8); lathe([(.001, 0), (.17, 0), (.17, .08), (.135, .10), (.125, .42), (.145, .45), (.145, .49), (.085, .55), (.070, .80), (.055, .95), (.085, 1.00), (.085, 1.06), (.048, 1.12), (.042, 3.05), (.07, 3.08), (.07, 3.13), (.045, 3.18), (.06, 3.28), (.12, 3.32)], k)
    lathe([(.11, 3.32), (.20, 3.80)], g, n=6); lathe([(.24, 3.80), (.22, 3.84), (.06, 4.02), (.03, 4.10), (.001, 4.13)], k, n=6); [tube([(.11 * math.cos(i * pi / 3), .11 * math.sin(i * pi / 3), 3.32), (.205 * math.cos(i * pi / 3), .205 * math.sin(i * pi / 3), 3.80)], .009, k, 6) for i in range(6)]; tube([(-.30, 0, 3.02), (.30, 0, 3.02)], .016, k)
def metal_trash_can():      # two of them, half a metre to each side
    for x, n in ((.5, 'metal_trash_can'), (-.5, 'metal_trash_can_rust')):
        m = mat(n, .10); lathe([(.001, .03), (.24, .03), (.25, .06), (.25, .09)], m, (x, 0, 0)); r = lambda z: .245 + .05 * (z / .82) ** 2
        for i in range(26): a = 2 * pi * i / 26; tube([(x + r(z) * math.cos(a), r(z) * math.sin(a), z) for z in np.linspace(.06, .82, 8)], .011, m, 6)
        for z in (.10, .46, .80): tube([(x + (r(z) + .012) * math.cos(2 * pi * i / 40), (r(z) + .012) * math.sin(2 * pi * i / 40), z) for i in range(42)], .016, m, 6)
        lathe([(.20, .08), (.235, .78)], m, (x, 0, 0)); lathe([(.31, .82), (.325, .835), (.30, .86), (.20, .87), (.20, .84)], m, (x, 0, 0))
def painted_wooden_bench():      # two end boards with a curly arm, a seat, a back of boards, a rail between the feet
    m = mat('painted_wooden_bench', .42); bk = mat('painted_wooden_bench_back', .013); en = mat('painted_wooden_bench_end', .035); L = 1.50; D = .52
    q = smooth([V((x, 0, z)) for x, z in ((.26, .98), (.22, .96), (.17, .80), (.10, .69), (.02, .655), (-.07, .70), (-.11, .765), (-.165, .79), (-.22, .765), (-.235, .71), (-.210, .675), (-.225, .645), (-.27, .625), (-.33, .615))], 60)
    out = [(p.x * 1.07, p.z) for p in q] + [(-.345, .0), (-.22, .0), (-.10, .13), (.06, .13), (.16, .0), (.27, .0)]
    for s in (-1, 1): slab([(y, z) for y, z in out], s * L / 2 - .02, s * L / 2 + .02, en, lambda y, x, z: (x, y, z))
    box((-L / 2, -.315, .40), (L / 2, .20, .44), m); box((-L / 2, -.30, .35), (L / 2, -.28, .40), m); R = Matrix.Rotation(math.radians(-9), 3, 'X')
    box((-L / 2, -.012, .06), (L / 2, .012, .47), bk, R, (0, .185, .44))
    box((-L / 2, -.02, .15), (L / 2, .02, .185), m); box((-L / 2, .18, .02), (L / 2, .20, .40), bk)
def potted_plant_04():
    t = mat('potted_plant_04', .30); g = mat('potted_plant_04_leaves', .08); lathe([(.001, 0), (.10, 0), (.13, .17), (.14, .17), (.14, .20), (.12, .20), (.11, .17), (.001, .17)], t); r = np.random.default_rng(4)
    for i in range(34):
        a = r.uniform(0, 2 * pi); l = r.uniform(.16, .30); e = r.uniform(.25, 1.25); d = V((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))); s = d.cross(V((0, 0, 1))).normalized(); b = V((0, 0, .17)); W = [0, .025, .032, .02, 0]; P = []
        for j, w in enumerate(W): c = b + d * l * j / 4 + V((0, 0, -.05 * (j / 4) ** 2)); P += [c - s * w, c + s * w]
        mesh(P, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(4)], g, True)
for f in (GreenChair_01, metal_office_desk, drawer_cabinet, desk_lamp_arm_01, covered_car, fire_hydrant, street_lamp_01, metal_trash_can, painted_wooden_bench, potted_plant_04):
    n = f.__name__
    if ONLY and n not in ONLY: continue
    bpy.ops.wm.read_factory_settings(use_empty=True); f(); byname = {}
    for o in bpy.data.objects: byname.setdefault(o.data.materials[0].name, []).append(o)
    for k, L in byname.items():      # one object for each material; the two hydrants and the two bins stay apart
        bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active = L[0]; len(L) > 1 and bpy.ops.object.join(); L[0].name = k
    os.makedirs(f'{O}/{n}', exist_ok=True); bpy.ops.export_scene.gltf(filepath=f'{O}/{n}/{n}.gltf', export_format='GLTF_SEPARATE'); print('made', n)
