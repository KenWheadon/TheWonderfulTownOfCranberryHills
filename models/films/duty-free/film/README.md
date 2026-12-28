# DUTY FREE: a day in the life of the Yakuza Frogs
Code, voices and effects. 53 shots, 2 min 27 s, 24 pictures a second.

Setup in `~/w`: this folder as `film/`, voices in `vo/`, effects in `sfx/`, and a Python with `bpy==5.3.1` as `venv/`.
Inside `film/`, link `human/`, `mpfb/` and `library/` (as `lib`) from the project's film-kit, `dl` to the Poly Haven downloads (`getph.py`), and put the CMU mocap clone where `mocap.py` (`CM`) looks for it.

- `shots.py` story, timing, poses, cameras. `film.py` builds and renders a shot (`board`, `draft`, `final`).
- `scam.py` the card trick that runs behind the main action; `tau` in a shot says how far along it is.
- `places.py` border, street (bananas or milk), mall (lamps or gnomes). `goods.py` briefcase and bread, bananas, lamp cousin, pram, cooler and milk, mall cop's scooter, card table.
- `uniform.py` border officer, cop, mall cop, guard, victims. `frogs.py`, `den.py`, `nana.py` come from earlier films.
- `look.sh S05:1.,3.` quick stills. `chunk.sh` draft render, can be stopped and started again. `mix.py OUT.wav` sound. `join.sh` title, times, price tags, end card, movie. `story.py` storyboard.

Credit owed: motion data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217.
