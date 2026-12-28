# The Cut (Detective Shrimp vs the Yakuza Frogs)
Unpack into `~/w` (gives `film/`, `sfx/`, `vo/`). Needs film-kit's `human/`, `mpfb/`, `library/` linked inside `film/` (as human, mpfb, lib), the CMU mocap clone in `~/w/cmu/data/`, the Poly Haven downloads in `~/w/dl/ph` (from the sushi kit), and `shrimp.pkl` from part 1's kit in `~/w/t/` (it rebuilds itself if missing).
- `shots.py` shot list as data; `film.py` renders it; `look.sh S10:1.2` quick stills; `chunk.sh` draft (resumable); `mix.py out/mix.wav` sound; `join.sh` movie under 20 MB; `story.py` storyboard.
- `frogs.py` four talking frogs: `frog('boss'|'deal'|'big'|'small')`. `den.py` gambling den, cards, fans, sword, wallet, tongue. `noodle.py` sword, tongue and wallet turning to pasta. `shrimpy.py` Shrimp's arms, revolver, and who becomes spaghetti.
- Shrimp, revolver and spaghetti piles (`shrimp.py`, `spag.py`) come from part 1.
- Credit owed: motion from mocap.cs.cmu.edu, NSF EIA-0196217.
