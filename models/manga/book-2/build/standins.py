"""standins.py OUT_DIR : plain stand-ins for the Poly Haven things the films load, for when api.polyhaven.com is out of reach.
Flat textures, simple solids and a plain sky, under the names the films ask for. In ink they pass; for a film render use the real ones.
    python standins.py /tmp/standins && cp -rn /tmp/standins/* WORKSPACE/dl/"""
import sys, os, json, math, numpy as np, cv2, bpy
O = sys.argv[1]; os.makedirs(O, exist_ok=True); FILMS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../films/layout.json')
items = sorted({i for f in json.load(open(FILMS)).values() for i in f['polyhaven']}); rng = np.random.default_rng(3)
TEX = dict(red_brick=(146, 78, 62), clean_asphalt=(70, 70, 72), worn_asphalt=(80, 80, 80), asphalt_02=(76, 76, 78), wood_floor=(120, 84, 54), clay_plaster=(190, 180, 165), dark_wooden_planks=(60, 42, 30), hinoki_planks=(205, 170, 120), japanese_cedar_planks=(120, 80, 50), raw_plank_wall=(150, 110, 75), concrete_tiles_02=(170, 168, 160))
def tex(n):
    d = f'{O}/{n}'; os.makedirs(d, exist_ok=True); c = np.array(TEX.get(n, (150, 148, 142))[::-1], np.float32); S = 1024
    im = np.ones((S, S, 3), np.float32) * c * (1 + .05 * cv2.resize(rng.standard_normal((64, 64)).astype(np.float32), (S, S))[..., None]); h = np.full((S, S), 128, np.float32)
    if 'brick' in n:
        for j in range(16):
            y = j * 64; im[y:y + 7] = (165, 170, 175); h[y:y + 7] = 60
            for x in range((j % 2) * 64, S, 128): im[y:y + 64, x:x + 7] = (165, 170, 175); h[y:y + 64, x:x + 7] = 60
    if 'plank' in n or 'floor' in n:
        for x in range(0, S, 128): im[:, x:x + 5] *= .45; h[:, x:x + 5] = 40
    if 'pavement' in n or 'tiles' in n:
        for x in range(0, S, 256): im[:, x:x + 6] *= .6; im[x:x + 6] *= .6; h[:, x:x + 6] = 50; h[x:x + 6] = 50
    nm = np.full((64, 64, 3), (255, 128, 128), np.uint8)
    for k, v in dict(Diffuse=im.clip(0, 255), Rough=np.full((64, 64), 190), Normal=nm, nor_gl=nm, Displacement=h, Disp=h).items(): cv2.imwrite(f'{d}/{k}.jpg', v)
def cyl(r, h, z=0, r2=None, x=0, y=0): bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=r, radius2=r if r2 is None else r2, depth=h, location=(x, y, z + h / 2))
def cube(x, y, z, z0=0, at=(0, 0)): bpy.ops.mesh.primitive_cube_add(size=1, location=(*at, z0 + z / 2)); bpy.context.object.scale = (x, y, z)
def ball(r, z, x=0, y=0): bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=(x, y, z), segments=20, ring_count=12)
SHAPE = dict(metal_trash_can=lambda: (cyl(.27, .78, r2=.31), cyl(.34, .05, .78), cyl(.2, .06, .83)), planter_box_01=lambda: cube(1.1, .42, .42), street_lamp_01=lambda: (cyl(.12, .5), cyl(.05, 3., .5), cyl(.12, .42, 3.5, .2), cyl(.24, .1, 3.92, .02)),
    fire_hydrant=lambda: (cyl(.16, .1), cyl(.12, .5, .1), ball(.13, .62), cyl(.05, .1, .72), cyl(.05, .4, .3)), utility_box_01=lambda: cube(.7, .4, 1.2), trashbag=lambda: ball(.3, .27), metal_office_desk=lambda: (cube(1.5, .75, .05, .72), cube(.42, .7, .72, 0, (-.5, 0)), cube(.42, .7, .72, 0, (.5, 0))),
    GreenChair_01=lambda: (cube(.5, .5, .08, .42), cube(.5, .07, .5, .5, (0, .22)), cyl(.04, .42)), wooden_bookshelf_worn=lambda: cube(.9, .35, 1.9), drawer_cabinet=lambda: cube(.5, .5, 1.1), covered_car=lambda: (cube(1.8, 4.2, .8, .3), cube(1.6, 2.2, .6, 1.1)), wall_clock=lambda: cyl(.15, .04), potted_plant_01=lambda: (cyl(.13, .25, 0, .17), ball(.25, .5)), potted_plant_04=lambda: (cyl(.13, .25, 0, .17), ball(.25, .5)),
    painted_wooden_bench=lambda: (cube(1.4, .4, .06, .42), cube(1.4, .05, .4, .5, (0, .2))), electric_stove=lambda: cube(.6, .6, .9), concrete_road_barrier=lambda: cube(1.8, .5, .8), water_manhole_cover=lambda: cyl(.33, .03), wooden_stool_01=lambda: (cyl(.17, .05, .45), cyl(.04, .45)))
def model(n):
    bpy.ops.wm.read_factory_settings(use_empty=True); d = f'{O}/{n}'; os.makedirs(d, exist_ok=True)
    if n in SHAPE: SHAPE[n]()
    else: bpy.ops.mesh.primitive_plane_add(size=.002)      # as good as nothing
    m = bpy.data.materials.new(n); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.28, .28, .27, 1)
    bpy.ops.object.select_all(action='SELECT'); bpy.context.view_layer.objects.active = bpy.context.selected_objects[0]
    if len(bpy.context.selected_objects) > 1: bpy.ops.object.join()
    o = bpy.context.object; o.name = n
    if 'manhole' in n: bpy.ops.object.duplicate(); q = bpy.context.object; q.name = n + '_frame'; q.scale = (1.12, 1.12, .8); bpy.ops.object.select_all(action='SELECT')      # the films look for a lid and its frame
    o.data.materials.clear(); o.data.materials.append(m); bpy.ops.export_scene.gltf(filepath=f'{d}/{n}.gltf', export_format='GLTF_SEPARATE')
def sky(n):
    h = 512; v = np.linspace(1, -1, h)[:, None]; up = np.clip(v, 0, 1) ** .6; a = np.where(v > 0, 1 - .45 * up, .35)
    im = np.repeat(np.stack([a * 1.0, a * .95, a * (1 - .35 * up)], 2), 2 * h, 1).astype(np.float32) * (.5 if 'dusk' in n else 1.); cv2.imwrite(f'{O}/{n}.hdr', im)
for i in items:
    k, n = i.split(':'); dict(t=tex, m=model, h=sky)[k](n)
print(len(items), 'stand-ins')
