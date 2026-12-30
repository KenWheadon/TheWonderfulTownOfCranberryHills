# In-Flight Meal: hand-off

A Sushi Man short, 1:38 with the end card, 38 shots, on the branch `sushi-man-commute`.

**Needs more work. Ken has seen the second cut and has not approved it. On December 30, 2026 he asked for it to be pushed as it is, and he is carrying on with it somewhere else. He gave no notes on what to change, so ask him first. The full render is on hold: do not start it until Ken asks for it.**

The branch is not merged and has no pull request.

## The film

Sushi Man flies to work and runs into an airliner, because both of them are too polite. He throws sushi into the mouths of the falling passengers, and they turn into birds. Three of them are birds that cannot fly, so he grabs them, turns them into one giant whale, and leads it out to sea with a piece of salmon. The story is Ken's. The lines and the gags are drafts for him to change.

## Where everything is

- Watch it: [in-flight-meal-preview.mp4](in-flight-meal-preview.mp4), 640x360. This is the only version there is.
- Every shot and line: [SCRIPT.md](SCRIPT.md). Pictures: [storyboard.jpg](storyboard.jpg). Voices and credits: [README.md](README.md).
- Code: [`film/`](film/), with notes in [film/README.md](film/README.md). Start with `shots.py` (order, lengths, lines) and `scenes.py` (one function per shot).
- Voice recordings: [`vo/`](vo/), one file per line, with word timings in `film/words.json`. `film/voices.py` holds the words and the voice settings.

## What changed in the second cut

The first cut was 1:55, with 34 shots. Ken liked the premise and most of it, and wanted it snappier and a little funnier.

1. Faster cuts. The crash comes sooner, at about 0:17, and the birds talk less.
2. New close-up when his arms are full (S22B): he looks at one arm, at the other, at us, and drops.
3. Sushi Man asks the whale "Chicken, or fish?" himself (S27).
4. Granny asks "Flying to work?" again, and he answers "Carpool." from the whale (S29, S29B).
5. "Of course not. I'm just a sushi man." is one shot (S34).
6. New last line (S35): the sleep mask slides up, and the trucker asks "Did I miss breakfast?"

Four of Sushi Man's lines (`s2`, `s6`, `s10`, `s11`) were recorded again, a little faster. A speech recogniser understood every line in the finished mix. Nobody has checked the sound by ear.

## Make the light preview

It needs Python 3.13, ffmpeg and the Inter font (`fonts-inter` on Debian and Ubuntu).

```
python models/tools/setup_film.py in-flight-meal
cd workspace/in-flight-meal
python3.13 -m venv venv
venv/bin/pip install bpy==5.3.1 numpy scipy pillow
bash film/render.sh 1 1 preview 4 $(cd film && python3 -c "from shots import SHOTS; print(*[s['id'] for s in SHOTS])")
venv/bin/python film/mix.py out/mix.wav
SRC=out/preview WH=640x360 BR=640 PRE=medium OUT=out/in-flight-meal-preview.mp4 bash film/join.sh
```

- The `4` is how many shots render at once, one per processor core.
- Rendered pictures are not in the repository, so the first preview draws all 2281. After that, delete `out/preview/S05` to draw only S05 again.
- When a line, a cut or a sound changes, run `mix.py` and `join.sh` again.
- On December 30 this was tried from a clean copy of the branch: the pictures that were compared matched the preview, and the sound was identical.
