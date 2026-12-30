# In-Flight Meal: hand-off

A Sushi Man short, 1:11 with the end card, 26 shots, on the branch `sushi-man-commute`.

**This is the fourth cut, made from Ken's notes of December 30, 2026. He has not approved it yet. The full render is on hold: do not start it until Ken asks for it.** The branch is not merged and has no pull request.

What the notes were and what changed: [SCRIPT.md](SCRIPT.md). The story is Ken's.

## Where everything is

- Watch it: [in-flight-meal-preview.mp4](in-flight-meal-preview.mp4), 640x360. This is the only version there is.
- Every shot and line: [SCRIPT.md](SCRIPT.md). Pictures: [storyboard.jpg](storyboard.jpg). Voices and credits: [README.md](README.md).
- Code: [`film/`](film/), with notes in [film/README.md](film/README.md). Start with `shots.py` (order, lengths, lines) and `scenes.py` (one function per shot).
- Voice recordings: [`vo/`](vo/), one file per line, with word timings in `film/words.json`. `film/voices.py` holds the words and the voice settings.
- A speech recogniser understood every line in the finished mix. Nobody has checked the sound by ear.

## Make the light preview

It needs Python 3.13, ffmpeg and the Inter font (`fonts-inter` on Debian and Ubuntu).

```
python models/tools/setup_film.py in-flight-meal
cd workspace/in-flight-meal
python3.13 -m venv venv
venv/bin/pip install bpy==5.3.1 numpy scipy pillow
bash film/render.sh 1 1 preview 4 $(cd film && python3 -c "from shots import SHOTS; print(*[s['id'] for s in SHOTS])")
venv/bin/python film/mix.py out/mix.wav
SRC=out/preview WH=640x360 BR=900 PRE=medium OUT=out/in-flight-meal-preview.mp4 bash film/join.sh
```

- The `4` is how many shots render at once, one per processor core.
- Rendered pictures are not in the repository, so the first preview draws all 1623. After that, delete `out/preview/S05` to draw only S05 again.
- When a line, a cut or a sound changes, run `mix.py` and `join.sh` again.
- `python film/story.py` makes the storyboard and the shot tables again from the finished pictures.
