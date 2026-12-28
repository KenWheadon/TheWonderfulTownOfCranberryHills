# Film kit

Renders a film in Blender 5.3 from one project file (`last_light.json`): cast, set, light, shots, timing.

    python3.13 -m venv .venv && .venv/bin/pip install bpy==5.3.1 numpy
    .venv/bin/python film.py last_light.json board              # storyboard frames
    .venv/bin/python film.py last_light.json animatic           # rough cut frames, 480x270
    .venv/bin/python film.py last_light.json final --shot S01   # finished frames, 1280x720
    .venv/bin/python film.py last_light.json board --shot S01 --save s01.blend   # open the scene in Blender

Frames land in `out/<mode>/<shot>/`. A re-run of `final` or `animatic` skips frames that exist, so use a new `--out` after a change.
Join frames: `ffmpeg -framerate 24 -i out/final/S01/%04d.png -c:v libx264 -crf 16 -pix_fmt yuv420p s01.mp4`

- `character.py` builds the clothed, rigged person. `motion.py` makes the walk, stop, look and blink. `film.py` builds the set and camera and renders.
- `library/` holds Poly Haven furniture and materials (CC0), `human/` and `mpfb/` MakeHuman people data (CC0). See the licence files in each.
- Furniture faces away from camera at turn 0; use 180 to face the room.
- Keep zip or tar copies when moving `human/` and `mpfb/`: they hold about 2,000 small files.
