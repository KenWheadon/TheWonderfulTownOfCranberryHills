# Root Cause (Shrimp Detective): how to render it again
Built on the Noise Complaint code. `setup_film.py root-cause` puts everything in place.
- `film/shots.py`: the shot list (52 shots, 3:17). Change one shot, delete its folder in `out/draft/`, render again.
- `film/lines.py`: every line. `film/voices.py KOKORO_FOLDER [line ...]` records what is missing or changed, `film/tmg.py` checks that no line is cut off. KOKORO_FOLDER holds `kokoro-v1.0.onnx` and `voices-v1.0.bin`.
- `film/roots.py`: the bullet tree, outdoor sets, cave and tunnel. `film/hunt.py`: burglars, water, the talking face, the city on fire. `film/noise.py`: the police and the one-man band.
- `film/board.sh S13 S19` stills; `film/t.sh S19:1,2.2` moments; `film/story.py OUT.jpg` storyboard; `film/check.py OUT.jpg S03` check a finished shot.
- `film/chunk.sh` renders whatever is missing (safe to stop and restart). `film/mix.py out/mix.wav` sound. `film/join.sh` makes the mp4 (< 20 MB).
- `film/sound.py` plays every instrument and effect in code. No sound files are needed.
- In `noise-complaint`, a moving camera with `jit` stands still. That is mended in this film's `film.py`.
Motion data: mocap.cs.cmu.edu, NSF EIA-0196217.
