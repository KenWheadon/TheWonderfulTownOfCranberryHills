"""Smallest useful example: one character, one motion capture clip, one picture.

    python models/tools/setup_film.py al-dente
    cd workspace/al-dente/film
    python ../../../models/examples/shrimp_portrait.py ../out/shrimp.png
"""
import os, sys
sys.path.insert(0, os.getcwd())                 # run it from the film's code folder
import bpy, base
base.fresh()                                    # empty scene; before the other modules are imported
import actor, gear, shrimp
from mathutils import Vector as V

out = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'shrimp.png')
base.stage((640, 480), 24)                      # picture size and samples
base.box((-4, -4, -.05), (4, 4, 0), base.mat('floor', (.18, .17, .16), .5))
gear.area((-1.6, -2.2, 2.6), (0, 0, 1.3), 1., 160, (1, .88, .72))   # key light: at, aim, size, watts, colour
gear.area((1.8, 1.6, 2.4), (0, 0, 1.4), .8, 120, (.6, .75, 1.))     # rim light

h = shrimp.shrimp()                             # people face -Y, 1 unit is 1 metre, floor is z=0
a = actor.Actor(h, '77_02', at=(0, 0), yaw=0, t0=2., time=.4, plant=True,
                look=lambda t: (V((-.3, -5, 1.6)), 1.))             # always give `look`, or he stares at the floor
a.bake([1])
for part in h.parts.values():                   # face: aa ee oo mm ff gape blink frown shock smile sway
    keys = part.data.shape_keys
    if keys and 'frown' in keys.key_blocks: keys.key_blocks['frown'].value = .3
bpy.context.scene.frame_set(1)
base.camera((-.9, -3.4, 1.4), (0, 0, 1.05), 45)  # at, look, lens in mm
base.shoot(out)
print('wrote', out)
