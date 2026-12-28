# BUSINESS MEH
18 shots, 86 s, 24 pictures a second. Blender 5.3 as a Python module (`bpy`), Cycles on the CPU.
- `shots.py` the film: every shot's action, camera, lines. `film.py MODE --shot S01` renders (board | draft | final).
- `cat.py` Business Meh; `slime.py` everything that comes out of him; `office.py` office, boardroom, food; `diner.py`, `cust.py`, `eel.py`, `uniform.py` from earlier films.
- `look.sh S05:4.8` quick stills; `strips.sh` movement check; `batch.sh SECONDS` renders what is missing, three shots at once; `mix.py OUT.wav` soundtrack; `join.sh` titles, distance lines, end card, movie; `check.py` black, frozen or jumping pictures; `story.py` storyboard.
- Voices in `vo/`, effects in `sfx/`; words and their times in `words.json`.
- Not included: film-kit's `human/`, `mpfb/`, `library/` (link them into this folder), Poly Haven downloads (`getph.py`), CMU motion files 07_01, 77_02 (mocap.cs.cmu.edu).
- `film_nugget.py`, `shots_nugget.py`, `film_stack.py` are the earlier versions this was made from.
