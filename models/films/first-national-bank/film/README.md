# First National Bank, the commercial: how to render it again
Built on the Dennis, Attorney at Law code, with sets from Duck Machine, Loose Change and Shell Company. `setup_film.py first-national-bank` puts everything in place.
- `shots.py`: the shot list (8 shots, 19.8 s). Change one shot, delete its folder in `out/hd/draft/`, render again.
- `ads2.py`: the sets, props and moving things of all three Volume 2 commercials. For this one: `bank()` is the counter, `cloche()` a lid, `platter()` and `garnish()` the dish, `pyramid()` the burgers, `stamp()`, `pickle()`, `ledger()`, `grill()` and `flames()`, `bankextras()` moves them.
- New keys in a shot: `lift` and `lift2` where the two lids are; `pickles=dict(hits=[(t,x,y,angle)])` slices on the camera; `flip(t)` the book in the air; `peekt=(from,to)` feelers under the lid.
- `ads2.late()` hides Shrimp Detective until he is wanted: `seen` and `gone` are the moments he appears and disappears, `draws` the moment the gun is in his hand, `notail=1` takes his tail away (from behind it does not read as a tail).
- `ads2.keeper()`: what lands on the spaghetti, `bowtie`, `sock` or `redspecs`.
- `supers.py`: the yellow words. Styles: `sell`, `credit`.
- `say_ads.py ASSETS`: records the seller's lines from `lines.json` with Kokoro, using `push()` in `shout.py`. ASSETS is the folder with the two Kokoro model files. Needs `pip install kokoro-onnx pyworld`.
- `strip.sh S05`: 6 small pictures a second of a shot, on one sheet. Do this for every shot before the real render.
- `board.sh S03` stills; `t.sh S06:1,2.7` single moments; `story.py .. ../out/storyboard.jpg` storyboard, with its captions in `boardtext.py`; `chunk.sh` the real render at 1280x720, whatever is missing; `check.py OUT.jpg S01 S02` finds black or jumping pictures; `look.py S01` finished pictures with their words on; `mix.py out/mix.wav` sound; `join.sh` puts the words on and makes the full film and a phone copy.
Motion data: mocap.cs.cmu.edu, NSF EIA-0196217.
