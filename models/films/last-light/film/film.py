"""film.py PROJECT.json MODE [--shot ID] [--frames A-B]
MODE: board (one or more stills per shot) | animatic (rough video frames) | still | final"""
import bpy, addon_utils, sys, os, json, math, time, argparse
from mathutils import Vector, Matrix
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from character import Human
from motion import Walker, curve

QUALITY = {'board': dict(res=(960, 540), spp=24, sub=1), 'animatic': dict(res=(480, 270), spp=6, sub=0),
           'still': dict(res=(1920, 1080), spp=160, sub=2), 'final': dict(res=(1280, 720), spp=20, sub=2)}


def mat_from(lib, name, scale=1.0, tint=None):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(lib, name + '.glb'))
    new = [o for o in bpy.data.objects if o not in before]
    m = next(o for o in new if o.type == 'MESH').data.materials[0]
    for o in new: bpy.data.objects.remove(o)
    return m


def quad(name, corners, mat, uvscale=1.0):
    """Flat panel with metric UVs. corners counter-clockwise seen from inside the room."""
    c = [Vector(p) for p in corners]; me = bpy.data.meshes.new(name)
    me.from_pydata(c, [], [[0, 1, 2, 3]]); uv = me.uv_layers.new()
    w, h = (c[1] - c[0]).length * uvscale, (c[3] - c[0]).length * uvscale
    for l, p in zip(uv.data, ((0, 0), (w, 0), (w, h), (0, h))): l.uv = p
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); me.materials.append(mat); return o


def box(name, lo, hi, mat):
    lo, hi = Vector(lo), Vector(hi)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(lo + hi) / 2); o = bpy.context.object
    o.name = name; o.scale = hi - lo; o.data.materials.append(mat); return o


def plain(name, col, rough=0.5, metal=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = (*col, 1); p.inputs['Roughness'].default_value = rough; p.inputs['Metallic'].default_value = metal
    return m


def build_room(r, lib):
    x0, x1, y0, y1, h = r['x0'], r['x1'], r['y0'], r['y1'], r['height']
    floor, back, wall, ceil = (mat_from(lib, r[k]) for k in ('floor', 'back_wall', 'side_wall', 'ceiling'))
    quad('Floor', [(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)], floor, r.get('floor_scale', 1))
    quad('Ceiling', [(x0, y1, h), (x1, y1, h), (x1, y0, h), (x0, y0, h)], ceil)
    quad('Back', [(x0, y1, 0), (x1, y1, 0), (x1, y1, h), (x0, y1, h)], back)
    quad('Front', [(x1, y0, 0), (x0, y0, 0), (x0, y0, h), (x1, y0, h)], wall)
    quad('Left', [(x0, y0, 0), (x0, y1, 0), (x0, y1, h), (x0, y0, h)], wall)
    wy0, wy1, wz0, wz1 = r['window']; T = 0.28
    for n, a, b in (('W1', (x1, y0, 0), (x1 + T, wy0, h)), ('W2', (x1, wy1, 0), (x1 + T, y1 + .1, h)),
                    ('W3', (x1, wy0, 0), (x1 + T, wy1, wz0)), ('W4', (x1, wy0, wz1), (x1 + T, wy1, h))):
        o = box(n, a, b, wall)
    steel = plain('Steel', (0.025, 0.027, 0.03), 0.4, 0.6); n = r.get('mullions', 4); s = 0.028
    for i in range(n + 1):
        y = wy0 + (wy1 - wy0) * i / n; box('Mul', (x1 + .1, y - s, wz0), (x1 + .16, y + s, wz1), steel)
    for z in (wz0 + s, wz0 + (wz1 - wz0) * 0.68, wz1 - s): box('Mul', (x1 + .1, wy0, z - s), (x1 + .16, wy1, z + s), steel)
    oak = plain('Sill', (0.32, 0.2, 0.11), 0.45); box('Sill', (x1 - .06, wy0 - .05, wz0 - .04), (x1 + .1, wy1 + .05, wz0), oak)
    base = plain('Skirting', (0.75, 0.73, 0.69), 0.5)
    box('Skirt', (x0, y1 - .018, 0), (x1, y1, .11), base); box('Skirt', (x0, y0, 0), (x0 + .018, y1, .11), base)
    # soft daylight entering through the window
    l = bpy.data.lights.new('WindowSky', 'AREA'); l.shape = 'RECTANGLE'; l.size = wy1 - wy0; l.size_y = wz1 - wz0
    l.energy = r['sky_watts']; l.color = r['sky_colour']; o = bpy.data.objects.new('WindowSky', l)
    bpy.context.scene.collection.objects.link(o); o.location = (x1 + .3, (wy0 + wy1) / 2, (wz0 + wz1) / 2)
    o.rotation_euler = (0, math.radians(90), 0); o.visible_camera = False; o.visible_glossy = False


def print_panel(p):
    """A simple abstract print that hangs inside a picture frame."""
    m = bpy.data.materials.new('Print'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 0.6
    n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = p.get('noise', 2.2); n.inputs['Distortion'].default_value = 1.5; n.inputs['Detail'].default_value = 3
    c = t.nodes.new('ShaderNodeTexCoord'); r = t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'
    cols = p['colours']; el = r.color_ramp.elements
    while len(el) < len(cols): el.new(0.5)
    for i, col in enumerate(cols): el[i].position = 0 if i == 0 else 0.34 + 0.32 * i / len(cols); el[i].color = (*col, 1)
    t.links.new(c.outputs['Object'], n.inputs['Vector']); t.links.new(n.outputs[0], r.inputs[0]); t.links.new(r.outputs[0], b.inputs['Base Color'])
    x, y, z = p['at']; w, h = p['size']
    quad('Print', [(x - w / 2, y, z), (x + w / 2, y, z), (x + w / 2, y, z + h), (x - w / 2, y, z + h)], m)


def place(lib, p):
    if p['asset'] == 'print': return print_panel(p)
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(lib, p['asset'] + '.glb'))
    new = [o for o in bpy.data.objects if o not in before]
    e = bpy.data.objects.new(p['asset'], None); bpy.context.scene.collection.objects.link(e)
    for o in new:
        if o.parent is None: o.parent = e
    e.location = p['at']; e.rotation_euler = (0, 0, math.radians(p.get('turn', 0))); e.scale = [p.get('scale', 1)] * 3


def lights(cfg, lib):
    w = bpy.data.worlds.new('World'); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree
    e = t.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(os.path.join(lib, cfg['hdri'] + '.exr'))
    m = t.nodes.new('ShaderNodeMapping'); c = t.nodes.new('ShaderNodeTexCoord'); m.inputs['Rotation'].default_value[2] = math.radians(cfg.get('hdri_turn', 0))
    t.links.new(c.outputs['Generated'], m.inputs[0]); t.links.new(m.outputs[0], e.inputs[0])
    t.links.new(e.outputs[0], t.nodes['Background'].inputs[0]); t.nodes['Background'].inputs[1].default_value = cfg['hdri_strength']
    s = bpy.data.lights.new('Sun', 'SUN'); s.energy = cfg['sun']; s.color = cfg['sun_colour']; s.angle = math.radians(cfg.get('sun_soft', 0.8))
    o = bpy.data.objects.new('Sun', s); bpy.context.scene.collection.objects.link(o)
    el, az = math.radians(cfg['sun_elevation']), math.radians(cfg['sun_azimuth'])
    d = Vector((math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el))); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()


def camera(shot, fps, human):
    sc = bpy.context.scene; c = bpy.data.cameras.new('Cam'); o = bpy.data.objects.new('Cam', c); sc.collection.objects.link(o); sc.camera = o
    k = shot['camera']; c.sensor_width = 36; c.dof.use_dof = True; c.dof.aperture_fstop = k.get('fstop', 2.8); c.dof.aperture_blades = 9
    N = round(shot['seconds'] * fps); head = human.rig.pose.bones['Head']
    for f in range(0, N + 2):
        t = (f - 1) / fps; sc.frame_set(f)
        hp = human.rig.matrix_world @ (head.head.lerp(head.tail, 0.42))
        pos = Vector(curve(k['move'], t)); look = Vector(curve(k['look'], t))
        if k.get('follow'): pos += Vector((human.rig.location.x, human.rig.location.y, 0)); look += Vector((human.rig.location.x, human.rig.location.y, 0))
        j = k.get('handheld', 0)
        wob = Vector((math.sin(t * 1.7) + .5 * math.sin(t * 3.1 + 1), math.sin(t * 1.3 + 2) + .5 * math.sin(t * 2.7), math.sin(t * 2.1 + 4))) * 0.004 * j
        o.location = pos + wob; o.rotation_euler = (look + wob * 0.4 - o.location).to_track_quat('-Z', 'Y').to_euler()
        c.lens = curve(k['lens'], t) if isinstance(k['lens'], list) else k['lens']
        c.dof.focus_distance = max(0.2, (hp - o.location).length - 0.07) if k.get('focus', 'face') == 'face' else k['focus']
        o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
        c.keyframe_insert('lens', frame=f); c.dof.keyframe_insert('focus_distance', frame=f)


def face(human, shot, fps):
    N = round(shot['seconds'] * fps); a = shot['action']
    for ob in (human.parts.get(k) for k in ('body', 'eyebrows', 'eyelashes')):
        if not ob or not ob.data.shape_keys: continue
        for f in range(0, N + 2):
            t = (f - 1) / fps
            for name in human.expr:
                kb = ob.data.shape_keys.key_blocks[name]
                if name == 'blink':
                    v = max([0] + [1 - abs(t - b) / 0.10 for b in a.get('blinks', [])]); v = min(1, max(0, v) * 1.4)
                else: v = curve(a['face'][name], t) if name in a.get('face', {}) else 0
                kb.value = v; kb.keyframe_insert('value', frame=f)


def setup(P, shot, mode):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    sc = bpy.context.scene; q = dict(QUALITY[mode]); fps = P['fps']; sc.render.fps = fps
    lib, D = P['paths']['library'], P['paths']
    lights({**P['light'], **shot.get('light', {})}, lib); build_room(P['room'], lib)
    for p in P['props'] + shot.get('props', []): place(lib, p)
    who = P['cast'][shot['action']['who']]; human = Human(who, D['human'], D['mpfb'])
    N = round(shot['seconds'] * fps); Walker(human.rig, shot['action'], human.ground).bake(fps, N); face(human, shot, fps); camera(shot, fps, human)
    for ob in human.parts.values():
        for m in ob.modifiers:
            if m.type == 'SUBSURF': m.render_levels = min(m.render_levels, q['sub'])
    sc.frame_start, sc.frame_end = 1, N
    r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = q['res']; r.use_persistent_data = True
    cy = sc.cycles; cy.device = 'CPU'; cy.samples = q['spp']; cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.03 if mode != 'still' else 0.012
    cy.use_denoising = True; cy.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; cy.max_bounces = 7; cy.diffuse_bounces = 4; cy.glossy_bounces = 3; cy.transparent_max_bounces = 12
    cy.sample_clamp_indirect = 6; cy.caustics_reflective = cy.caustics_refractive = False
    r.use_motion_blur = mode in ('final', 'still'); r.motion_blur_shutter = 0.5
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = P['light'].get('look', 'AgX - Medium High Contrast'); sc.view_settings.exposure = shot.get('exposure', P['light'].get('exposure', 0))
    return sc, N


def main():
    a = argparse.ArgumentParser(); a.add_argument('project'); a.add_argument('mode'); a.add_argument('--shot'); a.add_argument('--frames'); a.add_argument('--out', default='out'); a.add_argument('--save')
    a = a.parse_args(); P = json.load(open(a.project))
    root = os.path.dirname(os.path.abspath(a.project)); P['paths'] = {k: os.path.join(root, v) for k, v in P['paths'].items()}
    for shot in P['shots']:
        if a.shot and shot['id'] not in a.shot.split(','): continue
        t0 = time.time(); sc, N = setup(P, shot, a.mode); print('built', shot['id'], round(time.time() - t0, 1), 's', flush=True)
        if a.save: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a.save))
        out = os.path.join(os.path.abspath(a.out), a.mode, shot['id']); os.makedirs(out, exist_ok=True)
        if a.mode in ('board', 'still'): fr = [max(1, min(N, round(t * P['fps']) + 1)) for t in shot['board_at']]
        elif a.frames: x, y = a.frames.split('-'); fr = range(int(x), min(N, int(y)) + 1)
        else: fr = range(1, N + 1)
        for f in fr:
            path = os.path.join(out, f'{f:04d}.png')
            if a.mode in ('final', 'animatic') and os.path.exists(path): continue
            t = time.time(); sc.frame_set(f); sc.render.filepath = path; bpy.ops.render.render(write_still=True); print(shot['id'], f, round(time.time() - t, 1), 's', flush=True)


main()
