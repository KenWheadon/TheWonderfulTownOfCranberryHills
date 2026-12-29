# Market Price (Shrimp Detective): how to render it again
Built on the Root Cause code. `setup_film.py market-price` puts everything in place.
- `film/shots.py`: the shot list (47 shots, 2:28). Change one shot, delete its folder in `out/draft/`, render again.
- `film/lines.py`: every line. `film/voices.py KOKORO_FOLDER [line ...]` records what is missing or changed, `film/tmg.py` checks that no line is cut off. KOKORO_FOLDER holds `kokoro-v1.0.onnx` and `voices-v1.0.bin`.
- `film/market.py`: flames, price board, chart, the man in the coat, microphone, dial, shock wave, spaghetti rain. `film/noise.py`: the police and the one-man band.
- `film/board.sh S13 S19` stills; `film/t.sh S19:1,2.2` moments; `film/story.py OUT.jpg` storyboard; `film/check.py OUT.jpg S03` check a finished shot.
- `film/chunk.sh` renders whatever is missing (safe to stop and restart). `film/mix.py out/mix.wav` sound. `film/join.sh` makes the mp4 (< 20 MB).
- `film/sound.py` plays every instrument and effect in code. No sound files are needed.
Motion data: mocap.cs.cmu.edu, NSF EIA-0196217.
