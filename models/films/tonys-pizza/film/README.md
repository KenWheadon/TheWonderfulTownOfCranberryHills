# Tony's Pizza, the commercial: how to render it again
Built on the I Saw That code. `setup_film.py tonys-pizza` puts everything in place.
- `shots.py`: the shot list (8 shots, 19.7 s). Change one shot, delete its folder in `out/hd/draft/`, render again.
- `pizza.py`: the shop, the cook, the dough, and new here: his thick eyebrows (`brows()`), the shouting face, `book()` for the end card, `kind='pizzaspit'`, and `splash=(t,point,'sauce')`.
- New keys in a shot: `sup=[(t0,t1,words,style)]` the words on the picture, `glass=t` spit on the lens at that time, `fling` on a person (moves and turns the whole body: the jump up from the counter, the dive), `loud` on a person (a jaw that shouts), and `manic`, `yell` and `shock` in `face`.
- `supers.py`: the yellow words. Styles: none (bottom), `title`, `top`, `side`, `credit`. Use `top` or `side` when the thing being sold is at the bottom.
- `lensspit.py`: spit that lands on the lens and slides down, put on the finished picture.
- `shout.py ASSETS`: records the cook's lines with Kokoro and makes them shout. ASSETS is the folder with the two Kokoro model files. Needs `pip install kokoro-onnx pyworld`.
- `strip.sh S05`: 6 small pictures a second of a shot, on one sheet. Do this for every shot before the real render.
- `board.sh S03` stills; `t.sh S06:1,2.7` single moments; `story.py OUT.png` storyboard; `chunk.sh` the real render at 1280x720, whatever is missing; `check.py OUT.jpg S01 S02` finds black or jumping pictures; `mix.py out/mix.wav` sound; `join.sh` puts the words and the spit on and makes the full film and the phone copy.
- Roles: `c` the cook, `hero` Shrimp Detective.
- 472 pictures took about 50 minutes on a 4-core machine without a graphics card.
Motion data: mocap.cs.cmu.edu, NSF EIA-0196217.
