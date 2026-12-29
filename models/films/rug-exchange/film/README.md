# Rug Exchange, the commercial: how to render it again
Built on the Tony's Pizza and I Saw That code. `setup_film.py rug-exchange` puts everything in place.
- `shots.py`: the shot list (8 shots, 19.8 s). Change one shot, delete its folder in `out/hd/draft/`, render again.
- `rugs.py`: the shop front by day, the salesman, his suit and hairpiece (`toupee()`), Granny, the gym guy and Pig Man, the rugs, and `book()` for the end card.
- A rug in a shot: `rugs=[dict(at,W,D,yaw,kind,pull,lift)]`. `pull(t)` is how far it has been yanked, `lift(t)` how high the held end is, and `RG.held(rug,b)` is the point on that end where a hand goes, so the hands stay on it.
- Falling over: `flop()` in `shots.py` moves and turns the body, with `flail()` for the arms and `kick()` for the legs. New key on a person: `legs(t)`, degrees for thigh forward, thigh out and knee (`actor.py`).
- `supers.py`: the yellow words. Styles: `title`, `sell`, `left`, `right`, `credit`. Use `left` or `right` when the thing being sold is at the bottom in the middle.
- `sell.py ASSETS`: records the salesman's lines and the screams with Kokoro. ASSETS is the folder with the two Kokoro model files. Needs `pip install kokoro-onnx pyworld`.
- `strip.sh S05`: 6 small pictures a second of a shot, on one sheet. Do this for every shot before the real render.
- `board.sh S03` stills; `t.sh S06:1,2.7` single moments; `story.py OUT.png` storyboard; `chunk.sh` the real render at 1280x720, whatever is missing; `check.py OUT.jpg S01 S02` finds black or jumping pictures; `mix.py out/mix.wav` sound; `join.sh` puts the words on and makes the full film and a phone copy.
- Roles: `r` the salesman, `p` Pig Man, `g` Granny, `b` the gym guy, `hero` Shrimp Detective.
Motion data: mocap.cs.cmu.edu, NSF EIA-0196217.
