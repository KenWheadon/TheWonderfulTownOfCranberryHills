# ANGEL HAIR (Detective Shrimp looks for who turned his wife into spaghetti)
42 shots, 2 min 25 s, 24 pictures a second, 768x432 draft. Built on the Al Dente code (`shots_aldente.py`, `film_aldente.py`, `mix_aldente.py`, `noir0.py` are the old versions).
- New: `ew.py` Eye Witness; `home.py` dining room, the noodle wife (`Wife(slump=, pile=)`), hat, burns, `Wisp` smoke, `darken()`; `vo_angel.py` cuts the voice recordings.
- `.venv/bin/python` in the scripts can be a link to any python that has bpy 5.3.1.
- `shots.py` the film as data; `film.py draft --shot S10` renders a shot; `t.sh S10:1.2,3` quick stills; `board.sh S01 ...` + `story.py out.jpg` storyboard; `chunk.sh` whole draft (skips finished pictures); `check.py` finds black or jumping pictures; `mix.py out.wav` sound (THEME=1 for the tune alone); `join.sh` movie under 20 MB.
- `shrimp.py` Shrimp, coat, fedora, revolver; `spag.py` spaghetti; `noir.py` street, offices, props, end card; `film_ns.py` render loop from No Standing.
- Work folder is `~/w` with `film/`, `vo/`, `sfx/`, `mocap/`, `dl/` (Poly Haven, `getph.py`), `.venv` (bpy 5.3.1, numpy, scipy, pillow). `human/`, `mpfb/` and `lib/` come from film-kit.
- Credit owed: motion capture from mocap.cs.cmu.edu, NSF EIA-0196217.
