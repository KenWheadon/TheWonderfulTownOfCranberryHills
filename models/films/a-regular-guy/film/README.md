# Notes from the build

- `shots.py` is the whole ad: lengths, lines, big words. `pk_acts.py` stages it, one function per shot. `pk.py` is the kitchen, the jar, the pickles, the dollar, the shopping bag and the manhole. `reg.py` is the man.
- A test picture: `python film.py board --shot S04`. Movement, six small pictures a second on one sheet: `bash strip.sh S04`. Look at the strip before the long render: it showed a man whose arms went through the front of the counter, a mouth below the edge of the picture and a hand that was late for the jar, and no still had shown them.
- The finished pictures: `bash render.sh`, 1280x720, four shots at once, about 7 seconds a picture on one core. Pictures that are there are kept, so it can be stopped and started. Delete a shot's folder in `out/draft` to make it again.
- Sound: `python mix.py ../out/mix.wav`, 10 seconds. The times of the sounds are in `score.py` and belong to the shots, so a shot can get longer without moving them. Then `python hear3.py ../out/lines.json ../out/mix.wav` if you have the recognisers.
- The film: `bash join.sh a-regular-guy`. It stops if a picture is missing.
- If you run the code outside the folder that `setup_film.py` makes, set `FILM_VO` to the `vo` folder, or the mouths stay shut.
- **See-through things without noise.** A jar of real glass is grey noise at three samples a pixel. `pk.clear_mix()` mixes a plain transparent surface with a little shine, which is clean. The sink water uses it too.
- **The fill light is placed from the middle of a shot.** If you change the length of a shot after half of it is rendered, the light jumps. `fillt=` in the camera line pins it, as in S09.
- **Two sentences need a gap when the second is the joke.** "And they're gone" ran straight into "I did it". Half a second more at the end of S09 fixed it.
- The pickle sounds: one loud snap, then ten very short crackles, then something wet. The snap alone sounds like a twig.
- Nobody is on screen for the last second but a plug.

Motion data: mocap.cs.cmu.edu, NSF EIA-0196217.
