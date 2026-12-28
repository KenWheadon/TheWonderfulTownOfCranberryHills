# Short Stack
33 shots, 2:25 plus end card. 24 fps, draft 768x432.
Needs film-kit's `human/`, `mpfb/`, `library/` (linked as `lib`), `mocap/77_02.pkl`, and Poly Haven downloads (`getph.py`, `wide_street_01.hdr`), Python 3.13 with `bpy==5.3.1 numpy pillow scipy`, ffmpeg. Expected at `~/w`: `film/`, `vo/`, `sfx/`, `dl/`, `mocap/`.
- `shots.py` story, timing, cameras, acting. Change one shot, delete `~/w/out/draft/Sxx`, run `film/chunk.sh` again.
- `stack.py` talking pancakes and the waffle (mouth, eyes, lids). `toppings.py` syrup, hot dog, sardines, chilies, toothpaste, sock, raisins.
- `diner.py` diner seen both ways, menu board, plates, cutlery, RAISINS box. `cust.py` the four customers.
- `film.py` builds and renders. `look.sh S07 S09:1.,3.` quick stills. `story.py PREFIX` storyboard from those stills.
- `mix.py OUT.wav` voices, effects, music (all music made in code). `join.sh` title, end card, movie.
Older files belong to the films this grew from. Credit owed: motion from mocap.cs.cmu.edu, NSF EIA-0196217.
