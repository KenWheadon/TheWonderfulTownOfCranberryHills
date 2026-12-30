# Red-Handed, notes from the build

How to make it, from a working folder made by `setup_film.py red-handed`:

```
python voices.py KOKORO_FOLDER        # the lines, into vo/ (already there)
python film.py board --shot S01       # one picture per board time
./strips.sh S01 S02                   # small moving test; strip.py puts it on a sheet
./render_queue.sh S01 S02 ...         # every picture, four at a time, into out/draft
python mix.py ../out/mix.wav          # the soundtrack
python hearmix.py                     # a speech recogniser listens to every line inside the mix
WH=640x360 ./join.sh                  # pictures, sound, black and title card
python story.py ../storyboard.jpg
```

- **Hands with something on them.** `rh.handcolor` paints any person's hands through a weight on the skin, and the colour can change in time (`paint=[(second, colour, amount), ...]` on a person in `shots.py`). The clown's go from orange to red in S32.
- **Handprints.** `rh.prints` puts them on walls and stones, `rh.onbody` on somebody's clothes, where they stay on when he moves. The officer gets his in S11 and keeps it for the rest of the film. Doormats and rugs carry their own.
- **Pulling a rug.** `rh.carpet(..., pull=, lift=)` for the cloth, `flop` in `shots.py` for whoever was on it, `edgehands` keeps both hands on the edge.
- **The crossing.** `rh.signal(at, keys)` is a black box with a red hand or a white man. The pulse of the soundtrack is its tick: once a second for wait, eight a second for walk.
- **His hand is the light.** In S42 the police walk only while his hand is down (`HOLES` in `shots.py`). The same two windows drive the walk and the music.
- **The light side of the street.** Shots that look back across the road use `near=True` and a soft bounce light (`rh.bounce`), or the officers stand in their own shadow.
- The clown's wig hides his face when he looks straight down. Give him something to look at that is in front of him, not under him.
