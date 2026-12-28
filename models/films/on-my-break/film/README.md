# ON MY BREAK: the snail burglar
Code, voices and effects. 55 shots, 2 min 55 s plus end card, 24 pictures a second.

Setup in `~/w`: this folder as `film/`, voices in `vo/`, effects in `sfx/`, `t/art/` (paintings p0..p5.png), a Python with `bpy==5.3.1 scikit-image scipy pillow` as `venv/`, folder `t/log/`.
Inside `film/`, link `human/`, `mpfb/` and `library/` (as `lib`) from the project's film-kit; Poly Haven downloads in `~/w/dl` (`getph.py`); CMU mocap clone in `~/w/cmu`.

- `shots.py` story, timing, poses, cameras. `film.py` builds and renders a shot (`board`, `draft`, `final`).
- `snail.py` the snail: jersey, mask, cigarette, talking mouth, stalks that stretch, crawl waves, slime track.
- `loot.py` vase, lamp (chain and light work), toilet (lever works), cash machine (screens, pays out), shell, smoke.
- `rooms.py` museum (night, late, plinth, dark, morning) and Nana's living room. `places.py`, `uniform.py`, `nana.py`, `goods.py` come from earlier films.
- `look.sh S05:1.,3.` quick stills. `chunk.sh` draft render, can be stopped and started again. `mix.py OUT.wav` sound. `join.sh` title, captions, end card, movie. `story.py` storyboard.

Credit owed: motion data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217.

The film ends at `END_AT` in `shots.py` (S42, the cash machine). Shots S43 to S55 are the cut ending: it went on too long.
