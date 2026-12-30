# Gary's Snacks, the commercial: how to render it again
Built on the Dennis, Attorney at Law code, with sets from Duck Machine, Loose Change and Shell Company. `setup_film.py garys-snacks` puts everything in place.
- `shots.py`: the shot list (8 shots, 18.1 s). Change one shot, delete its folder in `out/hd/draft/`, render again.
- `ads2.py`: the sets, props and moving things of all three Volume 2 commercials. For this one: `snack()` is the break room, `gary()` moves the machine and changes his sign, `ducks()` are the ones that fly, land and walk.
- New keys in a shot: `g`: Gary (`win` the light in his window, `light2` the hot and the cold lamp); `ducks=[dict(kind,scale,t0,fly,qq,m)]` with `qq` the moments a duck quacks.
- `ads2.late()` hides Shrimp Detective until he is wanted: `seen` and `gone` are the moments he appears and disappears, `draws` the moment the gun is in his hand, `notail=1` takes his tail away (from behind it does not read as a tail).
- `ads2.keeper()`: what lands on the spaghetti, `bowtie`, `sock` or `redspecs`.
- `supers.py`: the yellow words. Styles: `sell`, `credit`.
- `say_ads.py ASSETS`: records the seller's lines from `lines.json` with Kokoro, using `push()` in `shout.py`. ASSETS is the folder with the two Kokoro model files. Needs `pip install kokoro-onnx pyworld`.
- `strip.sh S05`: 6 small pictures a second of a shot, on one sheet. Do this for every shot before the real render.
- `board.sh S03` stills; `t.sh S06:1,2.7` single moments; `story.py .. ../out/storyboard.jpg` storyboard, with its captions in `boardtext.py`; `chunk.sh` the real render at 1280x720, whatever is missing; `check.py OUT.jpg S01 S02` finds black or jumping pictures; `look.py S01` finished pictures with their words on; `mix.py out/mix.wav` sound; `join.sh` puts the words on and makes the full film and a phone copy.
Motion data: mocap.cs.cmu.edu, NSF EIA-0196217.
