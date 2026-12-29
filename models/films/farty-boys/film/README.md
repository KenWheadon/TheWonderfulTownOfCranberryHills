# Farty Boys: how to render it again
Built on the Root Cause code. `setup_film.py farty-boys` puts everything in place.
- `film/song.py KOKORO_FOLDER`: the song. Words, notes and lengths are the list `U`; it writes one track per singer to `vo/` for the lips and all nine voices to `out/song.npz` for the mix. **Run it once before `mix.py`.** KOKORO_FOLDER holds `kokoro-v1.0.onnx` and `voices-v1.0.bin`. It needs `pip install kokoro-onnx pyworld`.
- `film/moves.py`: the dance steps (`step`, `sway`, `pump`, `twerk`, `bumps`, `nod`, `tap`) and the arms that go with them. `Actor(dance=...)` in `actor.py` moves the hips and lets the legs keep up, so any character can use them.
- `film/shots.py`: the shot list (29 shots, 1:24). 120 beats a minute: a beat is 12 pictures, a bar is 2 seconds. Keep every shot between the count-in and the last note a whole number of beats long.
- `film/lines.py`: the spoken lines. `film/voices.py KOKORO_FOLDER [line ...]` records what is missing or changed.
- `film/noise.py`: the one-man band, on the beat here. `sign=` and `head=` in a shot change the neon and the drum, `police=dict(hop=...)` makes the car bounce, `wag=` moves Shrimp's tail, `toot=` is what it says.
- `film/board.sh S13 S19` stills; `film/chunk.sh` renders whatever is missing (safe to stop and restart); `film/check.py OUT.jpg S03` checks a finished shot; `film/story.py OUT.jpg` storyboard.
- `film/mix.py out/mix.wav` plays the band, mixes the singers on top and masters to -14 LUFS. `film/join.sh` makes the mp4.
Motion data: mocap.cs.cmu.edu, NSF EIA-0196217.
