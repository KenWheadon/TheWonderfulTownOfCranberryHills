# Now with Ham: how to render it again
Built on the code of Say It Out Loud, with the restaurant of Duck Machine (`resto.py`) and Gold Suit Man from An Arm and a Leg (`man.py`).
- `shots.py`: the shot list (12 shots, 20.5 s). Change one shot, delete its folder in `out/draft/`, render again.
- `place.py`: Chez Bernard in color with the new board, `bernard()`, `gold()` with parts missing, `part('armL')` for one loose arm or leg, `follow()` the follow spot, `Noodle` one noodle that follows any curve, `drape()` noodles over somebody's forearms, `bib()`, `book()` with the real cover of Volume 3.
- `song.py KOKORO_DIR`: Bernard. Needs `pip install kokoro-onnx pyworld scipy "setuptools<81"`. `voices.py`: cuts Shrimp Detective's recording and one line of Business Is Good (`GOOD=` says where that file is).
- `mix.py out/mix.wav`: the band and every sound. From the sliding spotlight to the last NO there is no music at all.
- `songcheck.py b 0-4`, `hearmix.py s0-10`: two speech recognisers listen to the song alone or to the finished sound (`SPEECH=` the folder with the sherpa-onnx models whisper-small.en and parakeet-tdt-0.6b-v2).
- With the right Python first on the path, from the workspace folder: `film/b.sh S03` stills, `film/strip.sh S05` 6 small pictures a second, `film/hd.sh` the real render at 1280x720, whatever is missing (30 seconds a picture on 4 cores with three at a time), `film/join.sh` puts the yellow words on and makes the full film and a phone copy, `story.py` the storyboard page.
What we learned:
- Sung words are understood when a whole line is spoken in one breath and then bent to the tune. Under the verse that was hardest to hear the band steps back by half.
- Very wide mouths break this body's face. For the long NO the mouth is a fixed shape (`lips=0`) and not lip sync.
- A gun has to point away from its owner in every picture, also while it is coming up. `DRAW` in `shots.py` takes it from under the table, so there is no frame where it looks wrong.
- The spotlight has to hold the thing that matters: a loose leg outside it is brown and does not read as ham.
Motion data: mocap.cs.cmu.edu, NSF EIA-0196217.
