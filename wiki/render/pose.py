"""Portrait of one character on a transparent background, framed to fit.
Used to render the wiki's citizen portraits and cameo sprites; see README.md here.

Run from a film's code folder:
    python pose.py OUT.png "import shrimp; h=shrimp.shrimp()" [--pose 77_02] [--t 0.4] [--yaw 0] [--side 18] [--res 480x600] [--lift 0]
The build code must leave the character in the scene; if it sets `h` and --pose is
given, h is put into that motion capture clip first.
"""
import os, sys, math, argparse
sys.path.insert(0, os.getcwd()); WS = os.environ.get('WS', os.path.expanduser('~/cranberry-ws')); HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(WS + '/second-opinion/film')   # gear.py and other shared helpers
ap = argparse.ArgumentParser()
ap.add_argument('out'); ap.add_argument('code')
ap.add_argument('--pose', default=''); ap.add_argument('--t', type=float, default=.4)
ap.add_argument('--yaw', type=float, default=0); ap.add_argument('--side', type=float, default=22)
ap.add_argument('--res', default='480x600'); ap.add_argument('--spp', type=int, default=32)
ap.add_argument('--rot', default=''); ap.add_argument('--keep', default=''); ap.add_argument('--up', type=float, default=8); ap.add_argument('--pad', type=float, default=1.08)
a = ap.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])
import bpy, base
base.fresh()
from mathutils import Vector as V
import importlib.util as _iu
if os.path.exists('gear.py'): import gear as _wsgear
W, H = map(int, a.res.split('x'))
base.stage((W, H), a.spp)
sc = bpy.context.scene
sc.render.film_transparent = True
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
before = set(bpy.data.objects)
def row(builders, gap=.8):
    out = []
    for i, b in enumerate(builders):
        pre = set(bpy.data.objects); r = b(); out.append(r)
        x = (i - (len(builders) - 1) / 2) * gap
        for o in bpy.data.objects:
            if o not in pre and o.parent is None: o.location.x += x
    return out
def lineup(builders, gap=.75, clip='37_01', t=.5):
    import actor
    for i, b in enumerate(builders):
        h = b(); actor.Actor(h, clip, at=((i - (len(builders) - 1) / 2) * gap, 0), yaw=0, t0=2., time=t, plant=True,
                             look=lambda tt: (V((0, -5, 1.6)), 1.)).bake([1])
g = {'row': row, 'lineup': lineup, 'HERE': HERE}
if a.code.startswith("@"):            # @b/file.py;X=1 runs X=1, then the file
    f, _, pre = a.code[1:].partition(';'); exec(pre, g); exec(open(os.path.join(HERE, f)).read(), g)
else:
    exec(a.code.replace("\\n", "\n"), g)
h = g.get('h')
sc.render.resolution_x, sc.render.resolution_y = W, H; sc.cycles.samples = a.spp
sc.render.film_transparent = True
if a.keep:
    k = [float(x) for x in a.keep.split(',')]
    for o in bpy.data.objects:
        if o.type != 'MESH': continue
        p = o.matrix_world.translation
        bb = [o.matrix_world @ V(c) for c in o.bound_box]; cc = sum(bb, V()) / 8
        if not (k[0] <= cc.x <= k[3] and k[1] <= cc.y <= k[4] and k[2] <= cc.z <= k[5]): o.hide_render = True
for o in bpy.data.objects:
    if o.type == 'LIGHT' and o not in before: o.hide_render = True
if a.pose and h is not None:
    import actor
    ac = actor.Actor(h, a.pose, at=(0, 0), yaw=0, t0=2., time=a.t, plant=True,
                     look=lambda t: (V((0, -5, 1.6)), 1.))
    ac.bake([1])
sc.frame_set(1)
new = [o for o in bpy.data.objects if o not in before]
if a.yaw or a.rot:
    root = bpy.data.objects.new('turn', None); sc.collection.objects.link(root)
    for o in new:
        if o.parent is None: o.parent = root
    root.rotation_mode = 'ZYX'
    root.rotation_euler = tuple(math.radians(float(x)) for x in a.rot.split(',')) if a.rot else (0, 0, math.radians(a.yaw))
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
pts = []
for o in bpy.data.objects:
    if o.type != 'MESH' or o.hide_render: continue
    ev = o.evaluated_get(dg)
    try: me = ev.to_mesh()
    except Exception: continue
    M = ev.matrix_world
    vs = me.vertices
    step = max(1, len(vs) // 4000)
    pts += [M @ vs[i].co for i in range(0, len(vs), step)]
    ev.to_mesh_clear()
if not pts: sys.exit('nothing to frame')
lo = V([min(p[i] for p in pts) for i in range(3)]); hi = V([max(p[i] for p in pts) for i in range(3)])
c = (lo + hi) / 2; size = hi - lo
# camera from the front (-Y), turned a little to the side and looking slightly down
lens = 70
d = V((math.sin(math.radians(a.side)) * -1, -math.cos(math.radians(a.side)), math.sin(math.radians(a.up)))).normalized()
fov_v = 2 * math.atan(36 / 2 / lens) if W >= H else 2 * math.atan(36 / 2 / lens)
# sensor fit auto: the long side uses 36mm
fh = 2 * math.atan(18 / lens) * (1 if W >= H else W / H)
fv = 2 * math.atan(18 / lens) * (H / W if W >= H else 1)
need_v = size.z / 2 * a.pad / math.tan(fv / 2)
need_h = max(size.x, size.y) / 2 * a.pad / math.tan(fh / 2)
dist = max(need_v, need_h) + max(size.x, size.y) / 2
_sp=_iu.spec_from_file_location('glights',WS + '/second-opinion/film/gear.py'); gear=_iu.module_from_spec(_sp); _sp.loader.exec_module(gear)
base.camera(tuple(c + d * dist), tuple(c), lens)
gear.area(tuple(c + V((-1.6, -2.4, 1.6)) * max(1, size.z)), tuple(c), 1.2 * max(1, size.z), 180 * max(1, size.z) ** 2, (1, .9, .78))
gear.area(tuple(c + V((1.9, 1.4, 1.2)) * max(1, size.z)), tuple(c), 1. * max(1, size.z), 140 * max(1, size.z) ** 2, (.65, .78, 1.))
gear.area(tuple(c + V((1.2, -2.6, .2)) * max(1, size.z)), tuple(c), 1.5 * max(1, size.z), 60 * max(1, size.z) ** 2, (1, 1, 1))
base.shoot(os.path.abspath(a.out))
print('framed', tuple(round(x, 2) for x in size))
