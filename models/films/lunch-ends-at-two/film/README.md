# Lunch Ends at Two: how to render it again
Built on the Business Meh code. `setup_film.py lunch-ends-at-two` puts everything in place. The scripts expect a virtual environment called `venv` in the workspace.
- `shots.py`: the shot list. The film follows the order of the list, not the shot numbers. Change one shot, delete its folder in `out/draft/`, render again.
- `noon.py`: `man()` and `Noon` (dial, hands, eyes, moustache, hat with a cuckoo behind a little door, spring), `doreen()` with `hive()` and `Bee`, `Flip` (the wall clock), `signs`, `pie`, `bowl`, `steam`, `glob` (ketchup in mid air).
- `room.py`: `build(view)`. `W` looks at the windows, `K` at the kitchen, `A` has both.
- Time: `warp` in a shot maps film time to action time, so a shot can run backwards or stand still. Whoever is named in `free` ignores it. That is how Doreen walks through stopped time.
- `board.sh S13 S19` stills; `test.sh "S02 .5,1.6"` small quick pictures at given seconds; `chunk.sh` renders whatever is missing (safe to stop and restart); `some.sh S01 S02` only these; `strip.py OUT.jpg 8 S01` every eighth picture; `check.py` missing, black or jumping pictures; `story.py OUT.jpg` storyboard.
- Voices: `takes.py` records every line again to the lengths in `words.json`, so the lips still fit, and makes the cuckoo. `voice.py` is the polish: less mud, clearer consonants, even loudness. It looks for the Kokoro model in `workspace/avatar-assets`.
- Sound: `mix.py out/mix.wav`, then `join.sh` makes the mp4. Music, effects and the ticking get softer while somebody speaks.
- `hear.py out/mix.wav`: two speech recognisers listen to every line alone, in the mix and through a small speaker in a noisy room. Worth running on any film: it finds lines that are hard to follow, and sounds that could be taken for a rude word. Needs `pip install sherpa-onnx`, and `sherpa-onnx-whisper-small.en` and `sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8` from the [sherpa-onnx models](https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models), unpacked in `speech/` in the workspace.
- `mocap.py` smooths clip 77_02, because the man in it trembles, and in a close-up that is a twitch.
Motion data: mocap.cs.cmu.edu, NSF EIA-0196217.
