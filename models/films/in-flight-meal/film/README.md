# In-Flight Meal: how to render it again
`setup_film.py in-flight-meal` puts everything in place. The shell scripts expect a virtual environment called `venv` in the workspace.
- `shots.py`: the shot list. `scenes.py`: one function per shot, which places everything and returns the camera. Change one shot, delete its folder under `out/`, render again.
- `film.py MODE --shot S01`: `board` is stills, `preview` 640x360 with 4 samples, `draft` 1280x720 with 6. `--every 2 --first 1` renders every second picture, so the motion can be checked in half the time; run it again without them to fill in the rest. Pictures on disk are kept.
- `a` in a shot is the number of pictures left out at its start. Times in `vo` and `board`, in `scenes.py` and in `mix.py` are times of the scene, so a shot can be cut tighter without moving anything in it, and `mix.py` drops the sounds of the part that is gone.
- `render.sh 1 1 preview 4 S01 S02`: several shots at once, one per processor core. `strip.sh OUT.jpg 6 8 S05`: a sheet of one shot.
- `fly.py`: `Fly` poses a person in the air: `flap` is how Sushi Man flies, `flail` is falling, `still` and `bob` are for people who do not mind falling.
- `air.py`: `sky`, `cloud`, `town` (`fine=1` close to the ground), `sea`, `airliner`, `cabin`, `trolley`, `boom`, `debris`, `splash`, `poof`. The clouds and the smoke are painted cards and soft balls; real smoke took more than a minute a picture.
- `birds.py`: `Hen`, `Penguin`, `Ostrich` and `Whale`, all made in code. Each keeps what the person was wearing, and the whale wears all three: the napkin, the sleep mask and the little red hat. `Whale.cups` is the mask worn over the eyes.
- `cast_air.py`: who is on the plane. The captain and the flight attendant are new, the rest come from the diner in Business Meh and from the nana.
- `look.py`: one picture of one model.
- **Haze:** a surface that glows a little counts as a lamp in Cycles, and a town is a lot of surface. `film.py` sets `emission_sampling='NONE'` on every material, which made the town shots three times as fast.
- Sound: `mix.py out/mix.wav`, then `join.sh` adds the title and the end card and makes the mp4. The mix is at -14 LUFS and prints how far each line is above everything else.
- `hearmix.py`: a speech recogniser listens to every line in the finished mix, and got all 23 right. "Only fish." and "I only run." were not understood, so they became "We only have fish." and "I just run." Nobody has checked the music and the effects by ear yet.
- Sushi Man as a whale: `smwhale` in `scenes.py`. `riders` puts the three birds on his forehead, half as big again as they are, so that they can be seen on 22 metres of whale; `seated` puts the flock behind them. `cling` holds the three on to him while he is still a man.
- `voices.py rec s14` records single lines, `sheet.sh` puts storyboard stills side by side, `story.py` makes the storyboard page.
