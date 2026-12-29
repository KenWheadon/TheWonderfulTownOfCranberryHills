# Dennis, Attorney at Law, the commercial: how to render it again
Built on the Rug Exchange and No Standing code. `setup_film.py dennis-attorney-at-law` puts everything in place.
- `shots.py`: the shot list (10 shots, 19.9 s). Change one shot, delete its folder in `out/hd/draft/`, render again.
- `law.py`: the courtroom, the exhibits with their stands and cards, the mouthful of trench coat, and `book()` for the end card.
- Eating something: `eat(objects,bites,t0,...)` makes everything inside the bites see-through from `t0`. A bite is `(x,y,z,radius)` in the world, and the objects must stand still. For something that moves, like the coat, use `rest=True` and give the bites in the coat's own rest space (`COATBITE`).
- New keys in a shot's `world`: `mask`, `bar`, `car` (the three exhibits), `coat=dict(t0,pull,tug)` for the bite in the trench coat, and `empty` for the stand whose card jumps onto the pile.
- New keys on Dennis: `wing(t)`, how far his wings are folded and how much they flap, and in `face` `puff` (full cheeks), `chewL`, `belly` (how much he has eaten), `perk` (antennae up) and `gape`.
- `supers.py`: the yellow words. Styles: `title` for BEFORE and AFTER, `sell`, `credit`.
- `dennis_vo.py ASSETS`: records Dennis with Kokoro, with the voice tools from `shout.py`. ASSETS is the folder with the two Kokoro model files. Needs `pip install kokoro-onnx pyworld`.
- `strip.sh S05`: 6 small pictures a second of a shot, on one sheet. Do this for every shot before the real render.
- `board.sh S03` stills; `t.sh S06:1,2.7` single moments; `story.py OUT.png` storyboard; `chunk.sh` the real render at 1280x720, whatever is missing; `check.py OUT.jpg S01 S02` finds black or jumping pictures; `look.py S01` finished pictures with their words on; `mix.py out/mix.wav` sound; `join.sh` puts the words on and makes the full film and a phone copy.
- Roles: `d` Dennis, `hero` Shrimp Detective.
Motion data: mocap.cs.cmu.edu, NSF EIA-0196217.
