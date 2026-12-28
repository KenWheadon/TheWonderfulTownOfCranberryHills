# AL DENTE (Shrimp Detective, part 1)
32 shots, 106 s, 24 pictures a second, 768x432 draft.
- `shots.py` the film as data; `film.py draft --shot S10` renders a shot; `t.sh S10:1.2,3` quick stills; `board.sh S01 ...` + `story.py out.jpg` storyboard; `chunk.sh` whole draft (skips finished pictures); `check.py` finds black or jumping pictures; `mix.py out.wav` sound (THEME=1 for the tune alone); `join.sh` movie under 20 MB.
- `shrimp.py` Shrimp, coat, fedora, revolver; `spag.py` spaghetti; `noir.py` street, offices, props, end card; `film_ns.py` render loop from No Standing.
- Work folder is `~/w` with `film/`, `vo/`, `sfx/`, `mocap/`, `dl/` (Poly Haven, `getph.py`), `.venv` (bpy 5.3.1, numpy, scipy, pillow). `human/`, `mpfb/` and `lib/` come from film-kit.
- Credit owed: motion capture from mocap.cs.cmu.edu, NSF EIA-0196217.
