# Notes from the build

Built on the general `film.py` and `acting.py` of Say It Out Loud and the police station of Please Hold (kept here as `precinct.py`), with the street of The Shrimp Dance (`busstop.py`). New here: `jugg.py` (Juggernaut) and `place.py` (the street, the station, bars that bend, a birdcage, the sign, the donuts).

- **Order.** `voices.py KOKORO`, `cutvo.py ../vo/master/shrimp-detective.mp3`, `mix.py ../out/mix.wav`, `draft.sh 4 S01 S02 ...` for every shot, `join.py ../out/i-dont-know.mp4`. `tests.sh` and `strips.py` show the movement, small, before the long render.
- **Juggernaut's fur** is a mesh, about 1.5 million points in tufts, and follows her body. `juggernaut(spots=[(degrees, height)])` gives her patches that can turn into spaghetti: `spag=[(from, until)]` on her in `shots.py`, one per patch. The tufts of a patch disappear, the noodles come, and under them there is more fur. `t/jugg_*.pkl` keeps the finished shapes: delete those files after a change to her form.
- **Her eyes** are half shut. When she looks down they look closed, so give her a little `shock` (.25 to .45) in the shot. `gaze_x` and `gaze_n` look to one side and the other.
- **The bars** are ropes of points. `station(bars='new|hole|curtain|bow|gone')`, and `to=` with `u=` bends one into another while you watch. The hole is her outline (`HOLE` in `place.py`), ears too.
- **The sign.** `count=[(second, number)]`, and `unit='HOURS'` or `'MINUTES'` tapes a new word over DAYS.
- **Things that stay.** After shot 25 the plant is spaghetti: `plantgone(-5.)` puts it there from the first picture. The donuts get fewer from scene to scene (`donuts=`).
- **Two sounds matter most** in `mix.py`: `steel()`, a bar bending just out of sight, and `strut()`, Juggernaut's walk, a slow double bass that comes in when she has done it again.
- A picture takes 10 to 15 seconds on one core, because of the fur. Four shots at once need 9 GB.
- **The ending.** The first cut went on for ten more shots: a security tape, the burglar with his hairpin, a last line. The film was funniest before the tape, so it now ends in the birdcage. The first cut is in the history of this folder.
