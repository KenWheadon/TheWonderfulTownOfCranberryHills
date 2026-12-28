# Nobody in My House (zebra film)
A zebra in 1980s finery keeps thinking people are in his house. 36 shots, about 2 minutes, 24 pictures a second.
- `shots.py` shot list, timing, story. `zebra.py` the zebra (head from `zhead.npz`, coat, aviators, helmet, chain, cane). `house.py` his front room and front yard. `film.py` builds and renders a shot: `film.py board|draft --shot S01`.
- `look.sh S01 S02` quick stills. `story.py` storyboard pages. `chunk.sh` draft render, safe to stop and restart. `mix.py` sound and music. `join.sh` title, time cards, end card and the movie.
- Needs film-kit `human/`, `mpfb/`, `library/`, the CMU mocap clone, and Poly Haven downloads (`getph.py`). The snail and lamp are from "On My Break".
- Credit owed: motion data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217.
